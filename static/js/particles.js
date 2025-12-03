/**
 * Particle Background System - Tema Branco com Animação de Mouse
 * Estilo Google Antigravity com cores Módulo
 */

class ParticleBackground {
    constructor(canvasId) {
        this.canvas = document.getElementById(canvasId);
        if (!this.canvas) return;

        this.ctx = this.canvas.getContext('2d');
        this.particles = [];
        this.particleCount = 80;
        this.connectionDistance = 120;
        this.mousePosition = { x: null, y: null };
        this.mouseTrail = [];
        this.maxTrailLength = 20;

        this.resize();
        this.init();
        this.animate();

        window.addEventListener('resize', () => this.resize());
        window.addEventListener('mousemove', (e) => this.handleMouseMove(e));
        window.addEventListener('mouseleave', () => this.handleMouseLeave());
    }

    resize() {
        this.canvas.width = window.innerWidth;
        this.canvas.height = window.innerHeight;
    }

    init() {
        this.particles = [];
        for (let i = 0; i < this.particleCount; i++) {
            this.particles.push({
                x: Math.random() * this.canvas.width,
                y: Math.random() * this.canvas.height,
                vx: (Math.random() - 0.5) * 0.3,
                vy: (Math.random() - 0.5) * 0.3,
                radius: Math.random() * 2.5 + 1.5,
                originalRadius: Math.random() * 2.5 + 1.5
            });
        }
    }

    handleMouseMove(e) {
        this.mousePosition.x = e.clientX;
        this.mousePosition.y = e.clientY;

        // Adicionar à trilha do mouse
        this.mouseTrail.push({
            x: e.clientX,
            y: e.clientY,
            timestamp: Date.now()
        });

        // Limitar tamanho da trilha
        if (this.mouseTrail.length > this.maxTrailLength) {
            this.mouseTrail.shift();
        }
    }

    handleMouseLeave() {
        this.mousePosition.x = null;
        this.mousePosition.y = null;
        this.mouseTrail = [];
    }

    update() {
        this.particles.forEach(particle => {
            // Movimento básico
            particle.x += particle.vx;
            particle.y += particle.vy;

            // Interação com mouse (repulsão e atração)
            if (this.mousePosition.x !== null) {
                const dx = this.mousePosition.x - particle.x;
                const dy = this.mousePosition.y - particle.y;
                const distance = Math.sqrt(dx * dx + dy * dy);

                // Zona de repulsão (perto do mouse)
                if (distance < 80) {
                    const force = (80 - distance) / 80;
                    particle.vx -= (dx / distance) * force * 0.3;
                    particle.vy -= (dy / distance) * force * 0.3;
                    particle.radius = particle.originalRadius * (1 + force * 0.5);
                }
                // Zona de atração (média distância)
                else if (distance < 200) {
                    const force = (200 - distance) / 200 * 0.05;
                    particle.vx += (dx / distance) * force;
                    particle.vy += (dy / distance) * force;
                }
                else {
                    // Retornar ao tamanho original
                    particle.radius += (particle.originalRadius - particle.radius) * 0.1;
                }
            } else {
                // Retornar ao tamanho original
                particle.radius += (particle.originalRadius - particle.radius) * 0.1;
            }

            // Limites da tela com bounce
            if (particle.x < 0 || particle.x > this.canvas.width) {
                particle.vx *= -0.8;
                particle.x = Math.max(0, Math.min(this.canvas.width, particle.x));
            }
            if (particle.y < 0 || particle.y > this.canvas.height) {
                particle.vy *= -0.8;
                particle.y = Math.max(0, Math.min(this.canvas.height, particle.y));
            }

            // Fricção
            particle.vx *= 0.98;
            particle.vy *= 0.98;

            // Limitar velocidade máxima
            const maxSpeed = 2;
            const speed = Math.sqrt(particle.vx ** 2 + particle.vy ** 2);
            if (speed > maxSpeed) {
                particle.vx = (particle.vx / speed) * maxSpeed;
                particle.vy = (particle.vy / speed) * maxSpeed;
            }
        });

        // Limpar trilha antiga
        const now = Date.now();
        this.mouseTrail = this.mouseTrail.filter(point => now - point.timestamp < 500);
    }

    draw() {
        // Limpar canvas
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);

        // Desenhar trilha do mouse
        if (this.mouseTrail.length > 1) {
            this.ctx.strokeStyle = 'rgba(0, 168, 89, 0.15)';
            this.ctx.lineWidth = 3;
            this.ctx.lineCap = 'round';
            this.ctx.lineJoin = 'round';

            this.ctx.beginPath();
            this.ctx.moveTo(this.mouseTrail[0].x, this.mouseTrail[0].y);

            for (let i = 1; i < this.mouseTrail.length; i++) {
                const opacity = i / this.mouseTrail.length;
                this.ctx.globalAlpha = opacity * 0.5;
                this.ctx.lineTo(this.mouseTrail[i].x, this.mouseTrail[i].y);
            }

            this.ctx.stroke();
            this.ctx.globalAlpha = 1;
        }

        // Desenhar conexões entre partículas
        for (let i = 0; i < this.particles.length; i++) {
            for (let j = i + 1; j < this.particles.length; j++) {
                const dx = this.particles[i].x - this.particles[j].x;
                const dy = this.particles[i].y - this.particles[j].y;
                const distance = Math.sqrt(dx * dx + dy * dy);

                if (distance < this.connectionDistance) {
                    const opacity = (1 - distance / this.connectionDistance) * 0.25;
                    this.ctx.strokeStyle = `rgba(0, 168, 89, ${opacity})`;
                    this.ctx.lineWidth = 1.5;
                    this.ctx.beginPath();
                    this.ctx.moveTo(this.particles[i].x, this.particles[i].y);
                    this.ctx.lineTo(this.particles[j].x, this.particles[j].y);
                    this.ctx.stroke();
                }
            }
        }

        // Desenhar partículas
        this.particles.forEach(particle => {
            // Partícula principal
            this.ctx.fillStyle = 'rgba(0, 168, 89, 0.7)';
            this.ctx.beginPath();
            this.ctx.arc(particle.x, particle.y, particle.radius, 0, Math.PI * 2);
            this.ctx.fill();

            // Glow effect
            const gradient = this.ctx.createRadialGradient(
                particle.x, particle.y, 0,
                particle.x, particle.y, particle.radius * 4
            );
            gradient.addColorStop(0, 'rgba(0, 168, 89, 0.4)');
            gradient.addColorStop(0.5, 'rgba(0, 168, 89, 0.1)');
            gradient.addColorStop(1, 'rgba(0, 168, 89, 0)');

            this.ctx.fillStyle = gradient;
            this.ctx.beginPath();
            this.ctx.arc(particle.x, particle.y, particle.radius * 4, 0, Math.PI * 2);
            this.ctx.fill();
        });

        // Desenhar área de influência do mouse
        if (this.mousePosition.x !== null) {
            const gradient = this.ctx.createRadialGradient(
                this.mousePosition.x, this.mousePosition.y, 0,
                this.mousePosition.x, this.mousePosition.y, 100
            );
            gradient.addColorStop(0, 'rgba(0, 168, 89, 0.08)');
            gradient.addColorStop(1, 'rgba(0, 168, 89, 0)');

            this.ctx.fillStyle = gradient;
            this.ctx.beginPath();
            this.ctx.arc(this.mousePosition.x, this.mousePosition.y, 100, 0, Math.PI * 2);
            this.ctx.fill();
        }
    }

    animate() {
        this.update();
        this.draw();
        requestAnimationFrame(() => this.animate());
    }
}

// Inicializar quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', () => {
    new ParticleBackground('particleCanvas');
});
