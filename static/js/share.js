/**
 * Sistema de Compartilhamento
 * Gera links codificados para compartilhar compostos
 */

class ShareManager {
    constructor() {
        this.baseUrl = window.location.origin + window.location.pathname;
    }

    // Codificar composto em URL
    encode(compound) {
        const data = {
            f: compound.formula,
            n: compound.name,
            e: compound.elements.map(el => `${el.symbol}:${el.count}`).join(','),
            b: compound.bond_type
        };

        const encoded = btoa(JSON.stringify(data));
        return `${this.baseUrl}?share=${encoded}`;
    }

    // Decodificar composto da URL
    decode() {
        const params = new URLSearchParams(window.location.search);
        const shareData = params.get('share');

        if (!shareData) return null;

        try {
            const decoded = JSON.parse(atob(shareData));
            return {
                formula: decoded.f,
                name: decoded.n,
                elements: decoded.e.split(',').map(e => {
                    const [symbol, count] = e.split(':');
                    return { symbol, count: parseInt(count) };
                }),
                bond_type: decoded.b
            };
        } catch (e) {
            console.error('Erro ao decodificar compartilhamento:', e);
            return null;
        }
    }

    // Copiar link para clipboard
    async copyToClipboard(url) {
        try {
            await navigator.clipboard.writeText(url);
            return true;
        } catch (e) {
            // Fallback para navegadores antigos
            const input = document.createElement('input');
            input.value = url;
            document.body.appendChild(input);
            input.select();
            document.execCommand('copy');
            document.body.removeChild(input);
            return true;
        }
    }

    // Mostrar modal de compartilhamento
    showShareModal(compound) {
        const url = this.encode(compound);

        const modal = document.createElement('div');
        modal.className = 'share-modal';
        modal.innerHTML = `
            <div class="share-modal-content">
                <h3>Compartilhar Composto</h3>
                <p>${compound.formula} - ${compound.name}</p>
                <div class="share-url-container">
                    <input type="text" value="${url}" readonly id="shareUrl">
                    <button onclick="shareManager.copy()">Copiar</button>
                </div>
                <button class="close-modal" onclick="shareManager.closeModal()">Fechar</button>
            </div>
        `;

        document.body.appendChild(modal);

        // Fechar ao clicar fora
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                this.closeModal();
            }
        });
    }

    // Copiar URL
    async copy() {
        const input = document.getElementById('shareUrl');
        const success = await this.copyToClipboard(input.value);

        if (success) {
            const btn = event.target;
            btn.textContent = '✓ Copiado!';
            btn.style.background = '#10b981';
            setTimeout(() => {
                btn.textContent = 'Copiar';
                btn.style.background = '';
            }, 2000);
        }
    }

    // Fechar modal
    closeModal() {
        const modal = document.querySelector('.share-modal');
        if (modal) {
            modal.remove();
        }
    }
}

// Instância global
const shareManager = new ShareManager();

// Verificar se há composto compartilhado ao carregar
window.addEventListener('DOMContentLoaded', () => {
    const shared = shareManager.decode();
    if (shared && window.loadSharedCompound) {
        window.loadSharedCompound(shared);
    }
});
