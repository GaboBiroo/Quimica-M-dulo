/**
 * Sistema de Histórico de Combinações
 * Usa localStorage para persistência local
 */

class HistoryManager {
    constructor() {
        this.storageKey = 'chemistry_history';
        this.maxItems = 50;
    }

    // Salvar combinação no histórico
    save(compound) {
        const history = this.getAll();

        const entry = {
            id: Date.now(),
            timestamp: new Date().toISOString(),
            formula: compound.formula,
            name: compound.name,
            elements: compound.elements,
            bondType: compound.bond_type
        };

        // Adicionar no início
        history.unshift(entry);

        // Limitar a 50 itens
        if (history.length > this.maxItems) {
            history.pop();
        }

        localStorage.setItem(this.storageKey, JSON.stringify(history));
        return entry;
    }

    // Obter todo o histórico
    getAll() {
        try {
            const data = localStorage.getItem(this.storageKey);
            return data ? JSON.parse(data) : [];
        } catch (e) {
            console.error('Erro ao carregar histórico:', e);
            return [];
        }
    }

    // Limpar histórico
    clear() {
        localStorage.removeItem(this.storageKey);
    }

    // Remover item específico
    remove(id) {
        const history = this.getAll();
        const filtered = history.filter(item => item.id !== id);
        localStorage.setItem(this.storageKey, JSON.stringify(filtered));
    }

    // Renderizar histórico na interface
    render(containerId) {
        const container = document.getElementById(containerId);
        if (!container) return;

        const history = this.getAll();

        if (history.length === 0) {
            container.innerHTML = '<p class="placeholder-message">Nenhuma combinação no histórico</p>';
            return;
        }

        container.innerHTML = history.map(item => `
            <div class="history-item" data-id="${item.id}">
                <div class="history-formula">${item.formula}</div>
                <div class="history-name">${item.name}</div>
                <div class="history-time">${this.formatTime(item.timestamp)}</div>
                <button class="history-load-btn" onclick="historyManager.load(${item.id})">
                    Carregar
                </button>
            </div>
        `).join('');
    }

    // Carregar combinação do histórico
    load(id) {
        const history = this.getAll();
        const item = history.find(h => h.id === id);

        if (item && window.loadHistoryItem) {
            window.loadHistoryItem(item);
        }
    }

    // Formatar tempo relativo
    formatTime(timestamp) {
        const now = new Date();
        const then = new Date(timestamp);
        const diff = Math.floor((now - then) / 1000); // segundos

        if (diff < 60) return 'Agora';
        if (diff < 3600) return `${Math.floor(diff / 60)}min atrás`;
        if (diff < 86400) return `${Math.floor(diff / 3600)}h atrás`;
        return `${Math.floor(diff / 86400)}d atrás`;
    }
}

// Instância global
const historyManager = new HistoryManager();
