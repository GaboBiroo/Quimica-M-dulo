/**
 * Aplicação Principal - Visualizador de Estruturas Químicas
 * Centro Universitário Módulo
 */

const state = {
    elements: {},
    selectedElement: null,
    slot1: null,
    slot2: null,
    currentCompound: null
};

let atomVisualizer;
let moleculeVisualizer;

document.addEventListener('DOMContentLoaded', async () => {
    atomVisualizer = new AtomVisualizer('atomCanvas');
    moleculeVisualizer = new MoleculeVisualizer('compoundCanvas');

    await loadElements();
    renderPeriodicTable();
    setupEventListeners();
});

async function loadElements() {
    try {
        const response = await fetch('/api/elements');
        state.elements = await response.json();
    } catch (error) {
        console.error('Erro ao carregar elementos:', error);
    }
}

function renderPeriodicTable() {
    const table = document.getElementById('periodicTable');
    table.innerHTML = '';

    const grid = Array(7).fill(null).map(() => Array(18).fill(null));

    Object.values(state.elements).forEach(element => {
        const row = element.period - 1;
        const col = element.group - 1;
        if (row >= 0 && row < 7 && col >= 0 && col < 18) {
            grid[row][col] = element;
        }
    });

    grid.forEach(row => {
        row.forEach(element => {
            if (element) {
                const elementDiv = createElementDiv(element);
                table.appendChild(elementDiv);
            } else {
                const emptyDiv = document.createElement('div');
                emptyDiv.className = 'element-empty';
                table.appendChild(emptyDiv);
            }
        });
    });
}

function createElementDiv(element) {
    const div = document.createElement('div');
    div.className = `element ${element.category}`;
    div.dataset.symbol = element.symbol;

    div.innerHTML = `
        <span class="element-number">${element.number}</span>
        <span class="element-symbol">${element.symbol}</span>
        <span class="element-name">${element.name}</span>
    `;

    div.addEventListener('click', () => selectElement(element));
    return div;
}

async function selectElement(element) {
    state.selectedElement = element;
    displayElementInfo(element);

    atomVisualizer.stopAnimation();
    atomVisualizer.startAnimation(element);

    addToSlot(element);
    updateElementSelection();
    await displayElementBiomedical(element.symbol);
}

function displayElementInfo(element) {
    const infoDiv = document.getElementById('elementInfo');
    infoDiv.innerHTML = `
        <div class="element-info fade-in">
            <h2>${element.name}</h2>
            <div class="symbol">${element.symbol}</div>
            <div class="element-details">
                <div class="detail-item">
                    <div class="detail-label">Número Atômico</div>
                    <div class="detail-value">${element.number}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Massa Atômica</div>
                    <div class="detail-value">${element.mass.toFixed(3)}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Configuração Eletrônica</div>
                    <div class="detail-value">${element.electrons.join(', ')}</div>
                </div>
            </div>
        </div>
    `;
}

function addToSlot(element) {
    if (!state.slot1) {
        state.slot1 = element;
        updateSlotDisplay('slot1', element);
    } else if (!state.slot2 && element.symbol !== state.slot1.symbol) {
        state.slot2 = element;
        updateSlotDisplay('slot2', element);
    } else if (element.symbol !== state.slot1.symbol && element.symbol !== state.slot2?.symbol) {
        state.slot1 = state.slot2;
        state.slot2 = element;
        updateSlotDisplay('slot1', state.slot1);
        updateSlotDisplay('slot2', element);
    }
    updateCombineButton();
}

function updateSlotDisplay(slotId, element) {
    const slot = document.getElementById(slotId);
    slot.classList.add('filled');
    slot.innerHTML = `
        <div class="symbol">${element.symbol}</div>
        <div class="name">${element.name}</div>
    `;
}

function updateElementSelection() {
    document.querySelectorAll('.element').forEach(el => el.classList.remove('selected'));

    if (state.slot1) {
        const el1 = document.querySelector(`[data-symbol="${state.slot1.symbol}"]`);
        if (el1) el1.classList.add('selected');
    }
    if (state.slot2) {
        const el2 = document.querySelector(`[data-symbol="${state.slot2.symbol}"]`);
        if (el2) el2.classList.add('selected');
    }
}

function updateCombineButton() {
    const btn = document.getElementById('combineBtn');
    btn.disabled = !(state.slot1 && state.slot2);
}

async function combineElements() {
    if (!state.slot1 || !state.slot2) return;

    try {
        const response = await fetch('/api/combine', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                element1: state.slot1.symbol,
                element2: state.slot2.symbol
            })
        });

        const compound = await response.json();

        if (compound.error) {
            displayError(compound.error);
        } else {
            state.currentCompound = compound;
            displayCompound(compound);
            if (compound.formula) {
                await displayCompoundBiomedical(compound.formula);
            }
        }
    } catch (error) {
        console.error('Erro ao combinar elementos:', error);
        displayError('Erro ao processar combinação');
    }
}

function displayCompound(compound) {
    const resultDiv = document.getElementById('compoundResult');
    const bondTypeLabel = {
        'ionic': 'LIGAÇÃO IÔNICA',
        'covalent': 'LIGAÇÃO COVALENTE',
        'covalent-polar': 'LIGAÇÃO COVALENTE POLAR'
    };

    resultDiv.innerHTML = `
        <div class="compound-result fade-in">
            <h2>${compound.name}</h2>
            <div class="formula">${compound.formula}</div>
            <div class="bond-type">${bondTypeLabel[compound.bond_type] || compound.bond_type}</div>
            ${compound.known ? '<div class="known-badge">COMPOSTO CONHECIDO</div>' : ''}
        </div>
    `;

    moleculeVisualizer.drawMolecule(compound);
}

function displayError(message) {
    const resultDiv = document.getElementById('compoundResult');
    resultDiv.innerHTML = `
        <div class="error-message fade-in">
            <h3>Erro</h3>
            <p>${message}</p>
        </div>
    `;
}

function clearSelection() {
    state.slot1 = null;
    state.slot2 = null;
    state.currentCompound = null;

    document.getElementById('slot1').classList.remove('filled');
    document.getElementById('slot2').classList.remove('filled');
    document.getElementById('slot1').innerHTML = '<span class="placeholder">[ VAZIO ]</span>';
    document.getElementById('slot2').innerHTML = '<span class="placeholder">[ VAZIO ]</span>';
    document.getElementById('compoundResult').innerHTML = '<p class="placeholder-message">Selecione dois elementos e combine-os</p>';

    updateElementSelection();
    updateCombineButton();
    moleculeVisualizer.clear();
}

async function fetchElementBiomedical(symbol) {
    try {
        const response = await fetch(`/api/element/${symbol}/biomedical`);
        if (response.ok) return await response.json();
    } catch (error) {
        console.error('Erro ao buscar dados biomédicos:', error);
    }
    return null;
}

async function fetchCompoundBiomedical(formula) {
    try {
        const response = await fetch(`/api/compound/${formula}/biomedical`);
        if (response.ok) return await response.json();
    } catch (error) {
        console.error('Erro ao buscar dados biomédicos:', error);
    }
    return null;
}

async function displayElementBiomedical(symbol) {
    const bioData = await fetchElementBiomedical(symbol);
    if (!bioData) return;

    const infoDiv = document.getElementById('elementInfo');
    if (!infoDiv) return;

    const bioSection = `
        <div class="biomedical-info" style="margin-top: 20px; padding: 15px; background: rgba(0,168,89,0.05); border-radius: 8px; border-left: 4px solid #00A859;">
            <h4 style="color: #00A859; margin: 0 0 10px 0;">📊 Informações Biomédicas</h4>
            <div style="font-size: 14px; line-height: 1.6;">
                <p><strong>Uso Farmacêutico:</strong> ${bioData.pharma_use || 'N/A'}</p>
                <p><strong>Uso Biomédico:</strong> ${bioData.bio_use || 'N/A'}</p>
                ${bioData.examples && bioData.examples.length > 0 ? `
                    <p><strong>Exemplos:</strong></p>
                    <ul style="margin: 5px 0; padding-left: 20px;">
                        ${bioData.examples.map(ex => `<li>${ex}</li>`).join('')}
                    </ul>
                ` : ''}
            </div>
        </div>
    `;

    const existingBio = infoDiv.querySelector('.biomedical-info');
    if (existingBio) existingBio.remove();
    infoDiv.insertAdjacentHTML('beforeend', bioSection);
}

async function displayCompoundBiomedical(formula) {
    const bioData = await fetchCompoundBiomedical(formula);
    if (!bioData) return;

    const resultDiv = document.getElementById('compoundResult');
    if (!resultDiv) return;

    let bioSection = '';

    if (bioData.detailed) {
        const badgeColor = bioData.priority === 'pharma' ? '#FF6B6B' : '#4ECDC4';
        const badgeText = bioData.priority === 'pharma' ? '💊 Farmacêutico' : '🧬 Biomédico';

        bioSection = `
            <div class="biomedical-detailed" style="margin-top: 20px; padding: 20px; background: white; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
                    <span style="background: ${badgeColor}; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;">${badgeText}</span>
                    <h3 style="margin: 0; color: #003D5B;">${bioData.name}</h3>
                </div>
            </div>
        `;
    } else {
        bioSection = `
            <div class="biomedical-basic" style="margin-top: 20px; padding: 15px; background: rgba(0,168,89,0.05); border-radius: 8px; border-left: 4px solid #00A859;">
                <h4 style="color: #00A859; margin: 0 0 10px 0;">📊 Informações Biomédicas</h4>
                <div style="font-size: 14px; line-height: 1.6;">
                    ${bioData.uses && bioData.uses.length > 0 ? `
                        <p><strong>Usos:</strong></p>
                        <ul style="margin: 5px 0; padding-left: 20px;">
                            ${bioData.uses.map(use => `<li>${use}</li>`).join('')}
                        </ul>
                    ` : ''}
                </div>
            </div>
        `;
    }

    const existingBio = resultDiv.querySelector('.biomedical-detailed, .biomedical-basic');
    if (existingBio) existingBio.remove();
    resultDiv.insertAdjacentHTML('beforeend', bioSection);
}

function setupEventListeners() {
    document.getElementById('combineBtn').addEventListener('click', combineElements);
    document.getElementById('clearBtn').addEventListener('click', clearSelection);

    document.getElementById('shareBtn').addEventListener('click', () => {
        if (state.currentCompound && typeof shareManager !== 'undefined') {
            shareManager.showShareModal(state.currentCompound);
        }
    });
}

window.loadHistoryItem = function (item) {
    const compound = {
        formula: item.formula,
        name: item.name,
        elements: item.elements,
        bond_type: item.bondType,
        known: true
    };
    state.currentCompound = compound;
    displayCompound(compound);
};

window.loadSharedCompound = function (compound) {
    state.currentCompound = compound;
    displayCompound(compound);
};
