/**
 * Visualizador de Estruturas Atômicas - Versão Simples e Leve
 */

const GROUP_COLORS = {
    'alkali': '#FF6B6B',
    'alkaline': '#FFA500',
    'transition': '#4ECDC4',
    'metalloid': '#95E1D3',
    'nonmetal': '#00A859',
    'halogen': '#AA96DA',
    'noble': '#FCBAD3',
    'lanthanide': '#FFD93D',
    'actinide': '#6BCB77',
    'default': '#00A859'
};

class AtomVisualizer {
    constructor(canvasId) {
        this.canvas = document.getElementById(canvasId);
        if (!this.canvas) return;

        this.ctx = this.canvas.getContext('2d');
        this.width = this.canvas.width = this.canvas.offsetWidth;
        this.height = this.canvas.height = this.canvas.offsetHeight;
        this.centerX = this.width / 2;
        this.centerY = this.height / 2;
        this.animationFrame = null;
        this.rotation = 0;
    }

    getElementColor(element) {
        const group = element.category || 'default';
        return GROUP_COLORS[group] || GROUP_COLORS['default'];
    }

    darkenColor(color, percent) {
        const num = parseInt(color.replace("#", ""), 16);
        const amt = Math.round(2.55 * percent);
        const R = (num >> 16) - amt;
        const G = (num >> 8 & 0x00FF) - amt;
        const B = (num & 0x0000FF) - amt;
        return "#" + (0x1000000 + (R > 0 ? R : 0) * 0x10000 + (G > 0 ? G : 0) * 0x100 + (B > 0 ? B : 0)).toString(16).slice(1);
    }

    clear() {
        this.ctx.clearRect(0, 0, this.width, this.height);
    }

    drawAtom(element) {
        this.clear();

        const electrons = element.electrons;
        const symbol = element.symbol;
        const nucleusRadius = 12;  // Núcleo menor
        const shellSpacing = 70;   // Mais espaço (era 60)
        const elementColor = this.getElementColor(element);

        // Núcleo simples
        this.ctx.fillStyle = elementColor;
        this.ctx.beginPath();
        this.ctx.arc(this.centerX, this.centerY, nucleusRadius, 0, Math.PI * 2);
        this.ctx.fill();

        // Borda
        this.ctx.strokeStyle = this.darkenColor(elementColor, 20);
        this.ctx.lineWidth = 2;
        this.ctx.stroke();

        // Símbolo
        this.ctx.fillStyle = '#FFFFFF';
        this.ctx.font = 'bold 11px Google Sans';
        this.ctx.textAlign = 'center';
        this.ctx.textBaseline = 'middle';
        this.ctx.fillText(symbol, this.centerX, this.centerY);

        // Camadas eletrônicas
        electrons.forEach((electronCount, shellIndex) => {
            const shellRadius = nucleusRadius + (shellIndex + 1) * shellSpacing;

            // Órbita
            this.ctx.strokeStyle = '#E5E7EB';
            this.ctx.lineWidth = 1;
            this.ctx.setLineDash([3, 3]);
            this.ctx.beginPath();
            this.ctx.arc(this.centerX, this.centerY, shellRadius, 0, Math.PI * 2);
            this.ctx.stroke();
            this.ctx.setLineDash([]);

            // Elétrons
            for (let i = 0; i < electronCount; i++) {
                const angle = (i / electronCount) * Math.PI * 2 + this.rotation * 0.5;
                const x = this.centerX + Math.cos(angle) * shellRadius;
                const y = this.centerY + Math.sin(angle) * shellRadius;

                this.ctx.fillStyle = '#3B82F6';
                this.ctx.beginPath();
                this.ctx.arc(x, y, 4, 0, Math.PI * 2);
                this.ctx.fill();

                this.ctx.strokeStyle = '#FFFFFF';
                this.ctx.lineWidth = 1;
                this.ctx.stroke();
            }
        });

        // Nome
        this.ctx.fillStyle = '#374151';
        this.ctx.font = '600 16px Google Sans';
        this.ctx.textAlign = 'center';
        this.ctx.fillText(element.name, this.centerX, this.height - 25);

        // Número atômico
        this.ctx.fillStyle = '#9CA3AF';
        this.ctx.font = '500 12px Google Sans';
        this.ctx.fillText(`Z = ${element.number}`, this.centerX, this.height - 10);
    }

    startAnimation(element) {
        const animate = () => {
            this.rotation += 0.01;
            this.drawAtom(element);
            this.animationFrame = requestAnimationFrame(animate);
        };
        animate();
    }

    stopAnimation() {
        if (this.animationFrame) {
            cancelAnimationFrame(this.animationFrame);
        }
    }
}

class MoleculeVisualizer {
    constructor(canvasId) {
        this.canvas = document.getElementById(canvasId);
        if (!this.canvas) return;

        this.ctx = this.canvas.getContext('2d');
        this.width = this.canvas.width = this.canvas.offsetWidth;
        this.height = this.canvas.height = this.canvas.offsetHeight;
    }

    clear() {
        this.ctx.clearRect(0, 0, this.width, this.height);
    }

    drawMolecule(compound) {
        this.drawCompound(compound);
    }

    drawCompound(compound) {
        this.clear();

        const atomRadius = 35;
        const bondLength = 90;
        const centerY = this.height / 2;

        const totalAtoms = compound.elements.reduce((sum, el) => sum + el.count, 0);
        const spacing = Math.min(bondLength, (this.width - 120) / totalAtoms);

        let currentX = (this.width - (totalAtoms - 1) * spacing) / 2;
        const atoms = [];

        compound.elements.forEach(element => {
            for (let i = 0; i < element.count; i++) {
                atoms.push({
                    symbol: element.symbol,
                    name: element.name,
                    x: currentX,
                    y: centerY
                });
                currentX += spacing;
            }
        });

        // Ligações
        for (let i = 0; i < atoms.length - 1; i++) {
            const atom1 = atoms[i];
            const atom2 = atoms[i + 1];

            const bondColor = compound.bond_type === 'ionic' ? '#EC4899' : '#00A859';
            const bondGlowColor = compound.bond_type === 'ionic' ? 'rgba(236, 72, 153, 0.3)' : 'rgba(0, 168, 89, 0.3)';

            this.ctx.strokeStyle = bondGlowColor;
            this.ctx.lineWidth = 12;
            this.ctx.lineCap = 'round';
            this.ctx.beginPath();
            this.ctx.moveTo(atom1.x + atomRadius, atom1.y);
            this.ctx.lineTo(atom2.x - atomRadius, atom2.y);
            this.ctx.stroke();

            this.ctx.strokeStyle = bondColor;
            this.ctx.lineWidth = 5;
            this.ctx.beginPath();
            this.ctx.moveTo(atom1.x + atomRadius, atom1.y);
            this.ctx.lineTo(atom2.x - atomRadius, atom2.y);
            this.ctx.stroke();
        }

        // Átomos
        atoms.forEach(atom => {
            const atomColors = {
                'H': { light: '#FFE5E5', dark: '#FF6B6B' },
                'C': { light: '#E5E5E5', dark: '#6C757D' },
                'N': { light: '#E5F4FF', dark: '#3B82F6' },
                'O': { light: '#FFE5E5', dark: '#EF4444' },
                'Cl': { light: '#E5FFE5', dark: '#10B981' },
                'Na': { light: '#FFF4E5', dark: '#F59E0B' },
                'default': { light: '#E8F5F0', dark: '#00A859' }
            };

            const colors = atomColors[atom.symbol] || atomColors['default'];

            const gradient = this.ctx.createRadialGradient(
                atom.x - 8, atom.y - 8, 0,
                atom.x, atom.y, atomRadius
            );
            gradient.addColorStop(0, colors.light);
            gradient.addColorStop(0.7, colors.dark);
            gradient.addColorStop(1, colors.dark);

            this.ctx.fillStyle = gradient;
            this.ctx.beginPath();
            this.ctx.arc(atom.x, atom.y, atomRadius, 0, Math.PI * 2);
            this.ctx.fill();

            this.ctx.strokeStyle = colors.dark;
            this.ctx.lineWidth = 3;
            this.ctx.stroke();

            this.ctx.fillStyle = '#FFFFFF';
            this.ctx.font = 'bold 22px Google Sans';
            this.ctx.textAlign = 'center';
            this.ctx.textBaseline = 'middle';
            this.ctx.shadowColor = 'rgba(0, 0, 0, 0.3)';
            this.ctx.shadowBlur = 3;
            this.ctx.fillText(atom.symbol, atom.x, atom.y);
            this.ctx.shadowBlur = 0;
        });

        const bondTypeText = compound.bond_type === 'ionic' ? 'Ligação Iônica' : 'Ligação Covalente';
        this.ctx.fillStyle = '#6C757D';
        this.ctx.font = '600 14px Google Sans';
        this.ctx.textAlign = 'center';
        this.ctx.fillText(bondTypeText, this.width / 2, 25);
    }
}
