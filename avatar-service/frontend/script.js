class AvatarAnimator {
    constructor(containerId) {
        this.container = document.getElementById(containerId);
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.avatar = null;
        this.animationData = null;
        this.isPlaying = false;
        this.isPaused = false;
        this.startTime = null;
        this.pauseTime = 0;
        this.animationFrameId = null;
        
        this.initScene();
        this.createAvatar();
        this.animate();
        this.setupResize();
    }
    
    initScene() {
        this.scene = new THREE.Scene();
        this.scene.background = new THREE.Color(0xf0f0f0);
        
        const width = this.container.clientWidth;
        const height = this.container.clientHeight;
        
        this.camera = new THREE.PerspectiveCamera(50, width / height, 0.1, 1000);
        this.camera.position.z = 5;
        
        this.renderer = new THREE.WebGLRenderer({ antialias: true });
        this.renderer.setSize(width, height);
        this.renderer.setPixelRatio(window.devicePixelRatio);
        this.container.appendChild(this.renderer.domElement);
        
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
        this.scene.add(ambientLight);
        
        const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
        directionalLight.position.set(5, 5, 5);
        this.scene.add(directionalLight);
    }
    
    createAvatar() {
        const headGeometry = new THREE.IcosahedronGeometry(1.5, 3);
        
        const positionAttribute = headGeometry.attributes.position;
        const vertex = new THREE.Vector3();
        
        const mouthOpenPositions = [];
        const mouthRoundPositions = [];
        const mouthWidePositions = [];
        
        for (let i = 0; i < positionAttribute.count; i++) {
            vertex.fromBufferAttribute(positionAttribute, i);
            
            const originalX = vertex.x;
            const originalY = vertex.y;
            const originalZ = vertex.z;
            
            if (vertex.y < -0.3 && vertex.z > 0) {
                mouthOpenPositions.push(
                    originalX,
                    originalY - 0.3,
                    originalZ
                );
            } else {
                mouthOpenPositions.push(originalX, originalY, originalZ);
            }
            
            if (vertex.y < -0.2 && vertex.z > 0) {
                mouthRoundPositions.push(
                    originalX * 0.7,
                    originalY,
                    originalZ + 0.3
                );
            } else {
                mouthRoundPositions.push(originalX, originalY, originalZ);
            }
            
            if (vertex.y < -0.2 && vertex.z > 0) {
                mouthWidePositions.push(
                    originalX * 1.4,
                    originalY,
                    originalZ
                );
            } else {
                mouthWidePositions.push(originalX, originalY, originalZ);
            }
        }
        
        headGeometry.morphAttributes.position = [
            new THREE.Float32BufferAttribute(mouthOpenPositions, 3),
            new THREE.Float32BufferAttribute(mouthRoundPositions, 3),
            new THREE.Float32BufferAttribute(mouthWidePositions, 3)
        ];
        
        const headMaterial = new THREE.MeshPhongMaterial({
            color: 0xffdbac,
            flatShading: false,
            morphTargets: true
        });
        
        this.avatar = new THREE.Mesh(headGeometry, headMaterial);
        this.scene.add(this.avatar);
        
        const eyeGeometry = new THREE.SphereGeometry(0.15, 16, 16);
        const eyeMaterial = new THREE.MeshPhongMaterial({ color: 0x000000 });
        
        const leftEye = new THREE.Mesh(eyeGeometry, eyeMaterial);
        leftEye.position.set(-0.4, 0.3, 1.3);
        this.avatar.add(leftEye);
        
        const rightEye = new THREE.Mesh(eyeGeometry, eyeMaterial);
        rightEye.position.set(0.4, 0.3, 1.3);
        this.avatar.add(rightEye);
    }
    
    loadAnimation(base64Data) {
        try {
            const jsonString = atob(base64Data);
            this.animationData = JSON.parse(jsonString);
            return true;
        } catch (error) {
            console.error('Failed to load animation:', error);
            return false;
        }
    }
    
    playAnimation() {
        if (!this.animationData) return;
        
        if (this.isPaused) {
            this.isPaused = false;
            this.isPlaying = true;
            return;
        }
        
        this.isPlaying = true;
        this.isPaused = false;
        this.startTime = Date.now();
        this.pauseTime = 0;
    }
    
    pauseAnimation() {
        if (this.isPlaying && !this.isPaused) {
            this.isPaused = true;
            this.pauseTime = Date.now() - this.startTime;
        }
    }
    
    resetAnimation() {
        this.isPlaying = false;
        this.isPaused = false;
        this.startTime = null;
        this.pauseTime = 0;
        
        if (this.avatar) {
            this.avatar.morphTargetInfluences[0] = 0;
            this.avatar.morphTargetInfluences[1] = 0;
            this.avatar.morphTargetInfluences[2] = 0;
        }
    }
    
    updateAnimation() {
        if (!this.isPlaying || this.isPaused || !this.animationData) return;
        
        const currentTime = this.isPaused ? 
            this.pauseTime / 1000 : 
            (Date.now() - this.startTime) / 1000;
        
        if (currentTime > this.animationData.duration) {
            this.resetAnimation();
            return;
        }
        
        const keyframes = this.animationData.keyframes;
        let prevKeyframe = keyframes[0];
        let nextKeyframe = keyframes[keyframes.length - 1];
        
        for (let i = 0; i < keyframes.length - 1; i++) {
            if (currentTime >= keyframes[i].time && currentTime <= keyframes[i + 1].time) {
                prevKeyframe = keyframes[i];
                nextKeyframe = keyframes[i + 1];
                break;
            }
        }
        
        const timeDelta = nextKeyframe.time - prevKeyframe.time;
        const t = timeDelta > 0 ? 
            (currentTime - prevKeyframe.time) / timeDelta : 
            0;
        
        const interpolate = (a, b, t) => a + (b - a) * t;
        
        const mouthOpen = interpolate(
            prevKeyframe.blendShapes.mouthOpen,
            nextKeyframe.blendShapes.mouthOpen,
            t
        );
        const mouthRound = interpolate(
            prevKeyframe.blendShapes.mouthRound,
            nextKeyframe.blendShapes.mouthRound,
            t
        );
        const mouthWide = interpolate(
            prevKeyframe.blendShapes.mouthWide,
            nextKeyframe.blendShapes.mouthWide,
            t
        );
        
        this.avatar.morphTargetInfluences[0] = mouthOpen;
        this.avatar.morphTargetInfluences[1] = mouthRound;
        this.avatar.morphTargetInfluences[2] = mouthWide;
    }
    
    animate() {
        this.animationFrameId = requestAnimationFrame(() => this.animate());
        
        this.updateAnimation();
        
        if (this.avatar) {
            this.avatar.rotation.y += 0.003;
        }
        
        this.renderer.render(this.scene, this.camera);
    }
    
    setupResize() {
        window.addEventListener('resize', () => {
            const width = this.container.clientWidth;
            const height = this.container.clientHeight;
            
            this.camera.aspect = width / height;
            this.camera.updateProjectionMatrix();
            
            this.renderer.setSize(width, height);
        });
    }
    
    destroy() {
        if (this.animationFrameId) {
            cancelAnimationFrame(this.animationFrameId);
        }
        if (this.renderer) {
            this.renderer.dispose();
        }
    }
}

let avatarAnimator;
const API_URL = 'http://localhost:8000';

function init() {
    avatarAnimator = new AvatarAnimator('canvasContainer');
    
    const animateBtn = document.getElementById('animateBtn');
    const playBtn = document.getElementById('playBtn');
    const pauseBtn = document.getElementById('pauseBtn');
    const resetBtn = document.getElementById('resetBtn');
    const textInput = document.getElementById('textInput');
    
    animateBtn.addEventListener('click', handleAnimate);
    playBtn.addEventListener('click', () => {
        avatarAnimator.playAnimation();
        updateStatus('Playing');
    });
    pauseBtn.addEventListener('click', () => {
        avatarAnimator.pauseAnimation();
        updateStatus('Paused');
    });
    resetBtn.addEventListener('click', () => {
        avatarAnimator.resetAnimation();
        updateStatus('Ready');
    });
    
    textInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && e.ctrlKey) {
            handleAnimate();
        }
    });
}

async function handleAnimate() {
    const textInput = document.getElementById('textInput');
    const text = textInput.value.trim();
    
    if (!text) {
        showError('Please enter some text to animate');
        return;
    }
    
    hideError();
    showLoading(true);
    updateStatus('Generating animation...');
    
    try {
        const response = await fetch(`${API_URL}/animate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Animation generation failed');
        }
        
        const data = await response.json();
        
        const success = avatarAnimator.loadAnimation(data.animation);
        if (!success) {
            throw new Error('Failed to load animation data');
        }
        
        document.getElementById('controls').classList.remove('hidden');
        document.getElementById('animationInfo').classList.remove('hidden');
        document.getElementById('durationText').textContent = data.duration.toFixed(2);
        
        avatarAnimator.playAnimation();
        updateStatus('Playing');
        
    } catch (error) {
        showError(`Error: ${error.message}`);
        updateStatus('Error');
    } finally {
        showLoading(false);
    }
}

function showError(message) {
    const errorEl = document.getElementById('errorMessage');
    errorEl.textContent = message;
    errorEl.classList.add('show');
}

function hideError() {
    const errorEl = document.getElementById('errorMessage');
    errorEl.classList.remove('show');
}

function showLoading(show) {
    const spinner = document.getElementById('loadingSpinner');
    const animateBtn = document.getElementById('animateBtn');
    
    if (show) {
        spinner.classList.add('show');
        animateBtn.disabled = true;
        animateBtn.style.opacity = '0.6';
    } else {
        spinner.classList.remove('show');
        animateBtn.disabled = false;
        animateBtn.style.opacity = '1';
    }
}

function updateStatus(status) {
    document.getElementById('statusText').textContent = status;
}

document.addEventListener('DOMContentLoaded', init);
