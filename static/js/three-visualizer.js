/**
 * Visualizador 3D com Three.js
 * Renderização tridimensional de átomos e moléculas
 */

class ThreeVisualizer {
    constructor(canvasId) {
        this.canvasId = canvasId;
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.controls = null;
        this.animationId = null;
        this.initialized = false;
    }

    // Inicializar Three.js
    init() {
        if (this.initialized) {
            console.log('ThreeVisualizer já inicializado');
            return true;
        }

        if (typeof THREE === 'undefined') {
            console.error('THREE.js não carregado!');
            return false;
        }

        const container = document.getElementById(this.canvasId);
        if (!container) {
            console.error(`Canvas ${this.canvasId} não encontrado!`);
            return false;
        }

        try {
            // Cena
            this.scene = new THREE.Scene();
            this.scene.background = new THREE.Color(0xF8F9FA);

            // Câmera
            const width = container.clientWidth || 400;
            const height = container.clientHeight || 280;

            this.camera = new THREE.PerspectiveCamera(75, width / height, 0.1, 1000);
            this.camera.position.z = 5;

            // Renderer
            this.renderer = new THREE.WebGLRenderer({
                antialias: true,
                alpha: true
            });
            this.renderer.setSize(width, height);
            this.renderer.setPixelRatio(window.devicePixelRatio);

            // Limpar container antes de adicionar
            container.innerHTML = '';
            container.appendChild(this.renderer.domElement);

            // Controles (OrbitControls se disponível)
            if (typeof THREE.OrbitControls !== 'undefined') {
                this.controls = new THREE.OrbitControls(this.camera, this.renderer.domElement);
                this.controls.enableDamping = true;
                this.controls.dampingFactor = 0.05;
            }

            // Iluminação
            const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
            this.scene.add(ambientLight);

            const pointLight = new THREE.PointLight(0xffffff, 0.8);
            pointLight.position.set(5, 5, 5);
            this.scene.add(pointLight);

            this.initialized = true;
            console.log('ThreeVisualizer inicializado com sucesso!');
            this.animate();
            return true;
        } catch (error) {
            console.error('Erro ao inicializar ThreeVisualizer:', error);
            return false;
        }
    }

    // Limpar cena
    clear() {
        if (!this.scene) return;

        while (this.scene.children.length > 0) {
            const object = this.scene.children[0];
            if (object.geometry) object.geometry.dispose();
            if (object.material) object.material.dispose();
            this.scene.remove(object);
        }

        // Re-adicionar luzes
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
        this.scene.add(ambientLight);

        const pointLight = new THREE.PointLight(0xffffff, 0.8);
        pointLight.position.set(5, 5, 5);
        this.scene.add(pointLight);
    }

    // Desenhar átomo 3D
    drawAtom(element) {
        if (!this.init()) return;

        this.clear();

        // Núcleo
        const nucleusGeometry = new THREE.SphereGeometry(0.3, 32, 32);
        const nucleusMaterial = new THREE.MeshPhongMaterial({
            color: 0xfbbf24,
            emissive: 0xf59e0b,
            shininess: 100
        });
        const nucleus = new THREE.Mesh(nucleusGeometry, nucleusMaterial);
        this.scene.add(nucleus);

        // Camadas eletrônicas
        const electrons = element.electrons;
        const shellSpacing = 0.5;

        electrons.forEach((electronCount, shellIndex) => {
            const shellRadius = 0.5 + (shellIndex + 1) * shellSpacing;

            // Órbita
            const orbitGeometry = new THREE.TorusGeometry(shellRadius, 0.01, 16, 100);
            const orbitMaterial = new THREE.MeshBasicMaterial({
                color: 0x6366f1,
                transparent: true,
                opacity: 0.3
            });
            const orbit = new THREE.Mesh(orbitGeometry, orbitMaterial);
            orbit.rotation.x = Math.PI / 2;
            this.scene.add(orbit);

            // Elétrons
            for (let i = 0; i < electronCount; i++) {
                const angle = (i / electronCount) * Math.PI * 2;
                const x = Math.cos(angle) * shellRadius;
                const z = Math.sin(angle) * shellRadius;

                const electronGeometry = new THREE.SphereGeometry(0.08, 16, 16);
                const electronMaterial = new THREE.MeshPhongMaterial({
                    color: 0x60a5fa,
                    emissive: 0x3b82f6
                });
                const electron = new THREE.Mesh(electronGeometry, electronMaterial);
                electron.position.set(x, 0, z);
                this.scene.add(electron);
            }
        });
    }

    // Desenhar molécula 3D
    drawMolecule(compound) {
        if (!this.init()) return;

        this.clear();

        const atomRadius = 0.3;
        const bondLength = 1.2;
        let currentX = 0;

        const atoms = [];

        // Criar átomos
        compound.elements.forEach(element => {
            for (let i = 0; i < element.count; i++) {
                // Geometria do átomo
                const geometry = new THREE.SphereGeometry(atomRadius, 32, 32);
                const material = new THREE.MeshPhongMaterial({
                    color: this.getElementColor(element.symbol),
                    shininess: 100
                });
                const atom = new THREE.Mesh(geometry, material);
                atom.position.x = currentX;

                this.scene.add(atom);
                atoms.push({ mesh: atom, symbol: element.symbol });

                currentX += bondLength;
            }
        });

        // Criar ligações
        for (let i = 0; i < atoms.length - 1; i++) {
            const start = atoms[i].mesh.position;
            const end = atoms[i + 1].mesh.position;

            const direction = new THREE.Vector3().subVectors(end, start);
            const length = direction.length();

            const bondGeometry = new THREE.CylinderGeometry(0.05, 0.05, length, 8);
            const bondMaterial = new THREE.MeshPhongMaterial({
                color: compound.bond_type === 'ionic' ? 0xec4899 : 0x14b8a6
            });
            const bond = new THREE.Mesh(bondGeometry, bondMaterial);

            bond.position.copy(start).add(direction.multiplyScalar(0.5));
            bond.lookAt(end);
            bond.rotateX(Math.PI / 2);

            this.scene.add(bond);
        }

        // Centralizar câmera
        this.camera.position.set(currentX / 2, 2, 5);
        if (this.controls) {
            this.controls.target.set(currentX / 2, 0, 0);
        }
    }

    // Cores por elemento
    getElementColor(symbol) {
        const colors = {
            'H': 0xffffff, 'C': 0x404040, 'N': 0x3050f8, 'O': 0xff0d0d,
            'F': 0x90e050, 'Cl': 0x1ff01f, 'Br': 0xa62929, 'I': 0x940094,
            'S': 0xffff30, 'P': 0xff8000, 'Na': 0xab5cf2, 'K': 0x8f40d4,
            'Ca': 0x3dff00, 'Fe': 0xe06633, 'Cu': 0xc88033, 'Zn': 0x7d80b0,
            'Ag': 0xc0c0c0, 'Au': 0xffd123
        };
        return colors[symbol] || 0x6366f1;
    }

    // Loop de animação
    animate() {
        this.animationId = requestAnimationFrame(() => this.animate());

        if (this.controls) {
            this.controls.update();
        }

        // Rotação suave
        if (this.scene.children.length > 2) {
            this.scene.rotation.y += 0.005;
        }

        this.renderer.render(this.scene, this.camera);
    }

    // Parar animação
    stop() {
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
    }

    // Destruir visualizador
    destroy() {
        this.stop();
        if (this.renderer) {
            this.renderer.dispose();
        }
        this.initialized = false;
    }
}

// Instância global (será criada quando necessário)


// Toggle entre 2D e 3D
function toggle3DMode(enabled) {
    const canvas2D = document.getElementById('atomCanvas');
    const canvas3D = document.getElementById('atom3DCanvas');

    if (enabled) {
        canvas2D.style.display = 'none';
        canvas3D.style.display = 'block';

        if (!threeVisualizer) {
            threeVisualizer = new ThreeVisualizer('atom3DCanvas');
        }
    } else {
        canvas2D.style.display = 'block';
        canvas3D.style.display = 'none';

        if (threeVisualizer) {
            threeVisualizer.stop();
        }
    }
}
