js_content = """/**
 * Robin — Product Designer Portfolio Interactive Engine
 * Draggable Stickers, 8-Bit Sound FX Synth, Pixel Drawing Canvas, Confetti & Modals
 */

document.addEventListener('DOMContentLoaded', () => {
  // ==========================================
  // 1. RETRO 8-BIT AUDIO SYNTHESIZER (Web Audio API)
  // ==========================================
  let soundEnabled = true;
  let audioCtx = null;

  function initAudio() {
    if (!audioCtx) {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      audioCtx = new AudioContext();
    }
    if (audioCtx.state === 'suspended') {
      audioCtx.resume();
    }
  }

  function play8BitSound(type = 'blip') {
    if (!soundEnabled) return;
    try {
      initAudio();
      if (!audioCtx) return;

      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.connect(gain);
      gain.connect(audioCtx.destination);

      const now = audioCtx.currentTime;

      if (type === 'blip') {
        osc.type = 'square';
        osc.frequency.setValueAtTime(440, now);
        osc.frequency.exponentialRampToValueAtTime(880, now + 0.08);
        gain.gain.setValueAtTime(0.08, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.08);
        osc.start(now);
        osc.stop(now + 0.08);
      } else if (type === 'coin') {
        osc.type = 'square';
        osc.frequency.setValueAtTime(987.77, now); // B5
        osc.frequency.setValueAtTime(1318.51, now + 0.08); // E6
        gain.gain.setValueAtTime(0.08, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.28);
        osc.start(now);
        osc.stop(now + 0.28);
      } else if (type === 'chime') {
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(523.25, now);
        osc.frequency.exponentialRampToValueAtTime(1046.50, now + 0.15);
        gain.gain.setValueAtTime(0.12, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
        osc.start(now);
        osc.stop(now + 0.25);
      } else if (type === 'click') {
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(220, now);
        gain.gain.setValueAtTime(0.05, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.03);
        osc.start(now);
        osc.stop(now + 0.03);
      } else if (type === 'fanfare') {
        const notes = [523.25, 659.25, 783.99, 1046.50];
        notes.forEach((freq, i) => {
          const noteOsc = audioCtx.createOscillator();
          const noteGain = audioCtx.createGain();
          noteOsc.type = 'square';
          noteOsc.frequency.setValueAtTime(freq, now + i * 0.07);
          noteGain.gain.setValueAtTime(0.07, now + i * 0.07);
          noteGain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.07 + 0.12);
          noteOsc.connect(noteGain);
          noteGain.connect(audioCtx.destination);
          noteOsc.start(now + i * 0.07);
          noteOsc.stop(now + i * 0.07 + 0.12);
        });
      }
    } catch (e) {
      console.warn('Audio FX not permitted yet', e);
    }
  }

  // Sound Toggle Button
  const soundToggleBtn = document.getElementById('soundToggle');
  const soundIcon = document.getElementById('soundIcon');
  const soundLabel = document.getElementById('soundLabel');

  if (soundToggleBtn) {
    soundToggleBtn.addEventListener('click', () => {
      initAudio();
      soundEnabled = !soundEnabled;
      if (soundEnabled) {
        soundIcon.textContent = '🔊';
        soundLabel.textContent = 'FX ON';
        play8BitSound('coin');
      } else {
        soundIcon.textContent = '🔇';
        soundLabel.textContent = 'FX OFF';
      }
    });
  }

  // ==========================================
  // 2. DRAGGABLE STICKERS SYSTEM
  // ==========================================
  const draggables = document.querySelectorAll('.draggable-item');

  draggables.forEach((item) => {
    let isDragging = false;
    let startX = 0;
    let startY = 0;
    let initialLeft = 0;
    let initialTop = 0;

    item.addEventListener('pointerdown', (e) => {
      isDragging = true;
      initAudio();
      play8BitSound('click');

      // Get current computed style
      const rect = item.getBoundingClientRect();
      const parentRect = item.offsetParent ? item.offsetParent.getBoundingClientRect() : { left: 0, top: 0 };

      startX = e.clientX;
      startY = e.clientY;

      item.setPointerCapture(e.pointerId);
      item.style.cursor = 'grabbing';
      item.style.zIndex = '100';
    });

    item.addEventListener('pointermove', (e) => {
      if (!isDragging) return;
      const dx = e.clientX - startX;
      const dy = e.clientY - startY;

      // Extract existing rotation if any
      const transform = window.getComputedStyle(item).transform;
      item.style.transform = `translate3d(${dx}px, ${dy}px, 0)`;
    });

    const endDrag = (e) => {
      if (!isDragging) return;
      isDragging = false;
      item.style.cursor = 'grab';
      item.style.zIndex = '15';
      play8BitSound('blip');
    };

    item.addEventListener('pointerup', endDrag);
    item.addEventListener('pointercancel', endDrag);
  });

  // ==========================================
  // 3. CONFETTI CELEBRATION (Pink Smiley Easter Egg)
  // ==========================================
  const smileyBtn = document.getElementById('smileyBtn');
  const confettiCanvas = document.getElementById('confettiCanvas');
  let confettiCtx = confettiCanvas ? confettiCanvas.getContext('2d') : null;
  let confettiParticles = [];
  let confettiAnimationId = null;

  function resizeConfettiCanvas() {
    if (!confettiCanvas) return;
    confettiCanvas.width = window.innerWidth;
    confettiCanvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resizeConfettiCanvas);
  resizeConfettiCanvas();

  function createConfettiBurst(originX, originY) {
    const colors = ['#f472b6', '#38bdf8', '#10b981', '#fbbf24', '#ef4444', '#a855f7', '#ffffff'];
    for (let i = 0; i < 70; i++) {
      confettiParticles.push({
        x: originX,
        y: originY,
        vx: (Math.random() - 0.5) * 14,
        vy: (Math.random() - 0.8) * 16,
        size: Math.random() * 8 + 4,
        color: colors[Math.floor(Math.random() * colors.length)],
        rotation: Math.random() * 360,
        rotationSpeed: (Math.random() - 0.5) * 10,
        opacity: 1,
        life: 0,
        maxLife: Math.random() * 80 + 60
      });
    }

    if (!confettiAnimationId) {
      renderConfetti();
    }
  }

  function renderConfetti() {
    if (!confettiCtx || !confettiCanvas) return;
    confettiCtx.clearRect(0, 0, confettiCanvas.width, confettiCanvas.height);

    for (let i = confettiParticles.length - 1; i >= 0; i--) {
      const p = confettiParticles[i];
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.35; // gravity
      p.vx *= 0.98;
      p.rotation += p.rotationSpeed;
      p.life++;
      p.opacity = 1 - p.life / p.maxLife;

      if (p.life >= p.maxLife || p.y > confettiCanvas.height) {
        confettiParticles.splice(i, 1);
        continue;
      }

      confettiCtx.save();
      confettiCtx.translate(p.x, p.y);
      confettiCtx.rotate((p.rotation * Math.PI) / 180);
      confettiCtx.fillStyle = p.color;
      confettiCtx.globalAlpha = Math.max(0, p.opacity);
      confettiCtx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size);
      confettiCtx.restore();
    }

    if (confettiParticles.length > 0) {
      confettiAnimationId = requestAnimationFrame(renderConfetti);
    } else {
      confettiAnimationId = null;
      confettiCtx.clearRect(0, 0, confettiCanvas.width, confettiCanvas.height);
    }
  }

  if (smileyBtn) {
    smileyBtn.addEventListener('click', (e) => {
      const rect = smileyBtn.getBoundingClientRect();
      const x = rect.left + rect.width / 2;
      const y = rect.top + rect.height / 2;
      play8BitSound('fanfare');
      createConfettiBurst(x, y);
      showToast('You found the smiling Easter Egg! ✨');
    });
  }

  // ==========================================
  // 4. INTERACTIVE 8-BIT PIXEL DRAWING CANVAS
  // ==========================================
  const pixelGrid = document.getElementById('pixelGrid');
  const paletteSwatches = document.querySelectorAll('.palette-swatch');
  const clearPixelGridBtn = document.getElementById('clearPixelGrid');
  const stampSmileyBtn = document.getElementById('stampSmiley');

  let activeColor = '#f472b6';
  let isDrawingPixel = false;

  // Initialize 16x16 Grid
  if (pixelGrid) {
    for (let i = 0; i < 256; i++) {
      const cell = document.createElement('div');
      cell.classList.add('pixel-cell');
      cell.dataset.index = i;

      cell.addEventListener('mousedown', (e) => {
        isDrawingPixel = true;
        paintPixel(cell);
      });

      cell.addEventListener('mouseenter', () => {
        if (isDrawingPixel) {
          paintPixel(cell);
        }
      });

      pixelGrid.appendChild(cell);
    }

    document.addEventListener('mouseup', () => {
      isDrawingPixel = false;
    });
  }

  function paintPixel(cell) {
    cell.style.backgroundColor = activeColor === 'transparent' ? '#161510' : activeColor;
    play8BitSound('blip');
  }

  // Palette Selection
  paletteSwatches.forEach((swatch) => {
    swatch.addEventListener('click', () => {
      paletteSwatches.forEach((s) => s.classList.remove('active'));
      swatch.classList.add('active');
      activeColor = swatch.dataset.color;
      play8BitSound('click');
    });
  });

  // Clear Grid
  if (clearPixelGridBtn) {
    clearPixelGridBtn.addEventListener('click', () => {
      document.querySelectorAll('.pixel-cell').forEach((cell) => {
        cell.style.backgroundColor = '#161510';
      });
      play8BitSound('blip');
    });
  }

  // Stamp Smiley Preset
  if (stampSmileyBtn) {
    stampSmileyBtn.addEventListener('click', () => {
      // Clear first
      const cells = document.querySelectorAll('.pixel-cell');
      cells.forEach((c) => (c.style.backgroundColor = '#161510'));

      // 16x16 smiley coordinate map
      const yellowIndices = [
        38, 39, 40, 41,
        53, 54, 55, 56, 57, 58,
        68, 69, 70, 71, 72, 73, 74, 75,
        84, 85, 86, 87, 88, 89, 90, 91,
        100, 101, 102, 103, 104, 105, 106, 107,
        116, 117, 118, 119, 120, 121, 122, 123,
        132, 133, 134, 135, 136, 137, 138, 139,
        148, 149, 150, 151, 152, 153, 154, 155,
        165, 166, 167, 168, 169, 170,
        182, 183, 184, 185
      ];
      
      const darkEyesAndSmile = [
        86, 89, // eyes
        133, 138, // mouth corners
        150, 151, 152, 153 // smile bottom
      ];

      yellowIndices.forEach((idx) => {
        if (cells[idx]) cells[idx].style.backgroundColor = '#f472b6';
      });

      darkEyesAndSmile.forEach((idx) => {
        if (cells[idx]) cells[idx].style.backgroundColor = '#14130e';
      });

      play8BitSound('coin');
      showToast('Stamped Robin Smiley! 🌸');
    });
  }

  // ==========================================
  // 5. NAVIGATION & SCROLL-SPY
  // ==========================================
  const navLinks = document.querySelectorAll('.nav-link');
  const sections = document.querySelectorAll('section[id]');

  function updateActiveNav() {
    const scrollY = window.pageYOffset + 120;
    sections.forEach((current) => {
      const sectionHeight = current.offsetHeight;
      const sectionTop = current.offsetTop;
      const sectionId = current.getAttribute('id');

      if (scrollY > sectionTop && scrollY <= sectionTop + sectionHeight) {
        navLinks.forEach((link) => {
          link.classList.remove('active');
          if (link.getAttribute('href') === `#${sectionId}`) {
            link.classList.add('active');
          }
        });
      }
    });
  }

  window.addEventListener('scroll', updateActiveNav);

  navLinks.forEach((link) => {
    link.addEventListener('click', (e) => {
      play8BitSound('click');
    });
  });

  // Back to Top Button
  const backToTopBtn = document.getElementById('backToTopBtn');
  if (backToTopBtn) {
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
      play8BitSound('chime');
    });
  }

  // ==========================================
  // 6. CONTACT MODAL & COPY TO CLIPBOARD
  // ==========================================
  const contactModal = document.getElementById('contactModal');
  const navContactBtn = document.getElementById('navContactBtn');
  const heroCtaBtn = document.getElementById('heroCtaBtn');
  const closeModalBtn = document.getElementById('closeModalBtn');
  const copyEmailBtn = document.getElementById('copyEmailBtn');
  const copyBtnText = document.getElementById('copyBtnText');
  const contactForm = document.getElementById('contactForm');
  const formSuccessMessage = document.getElementById('formSuccessMessage');

  function openContactModal() {
    contactModal.classList.add('open');
    contactModal.setAttribute('aria-hidden', 'false');
    play8BitSound('chime');
  }

  function closeContactModal() {
    contactModal.classList.remove('open');
    contactModal.setAttribute('aria-hidden', 'true');
    play8BitSound('click');
  }

  if (navContactBtn) navContactBtn.addEventListener('click', openContactModal);
  if (heroCtaBtn) heroCtaBtn.addEventListener('click', openContactModal);
  if (closeModalBtn) closeModalBtn.addEventListener('click', closeContactModal);

  // Close modal on click outside card
  if (contactModal) {
    contactModal.addEventListener('click', (e) => {
      if (e.target === contactModal) {
        closeContactModal();
      }
    });
  }

  // Copy Email Button
  if (copyEmailBtn) {
    copyEmailBtn.addEventListener('click', () => {
      const email = 'robin.craft.design@gmail.com';
      navigator.clipboard.writeText(email).then(() => {
        copyBtnText.textContent = 'Copied!';
        play8BitSound('coin');
        showToast('📋 Copied robin.craft.design@gmail.com to clipboard!');
        setTimeout(() => {
          copyBtnText.textContent = 'Copy Email';
        }, 2500);
      });
    });
  }

  // Form submission
  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      contactForm.style.display = 'none';
      if (formSuccessMessage) formSuccessMessage.style.display = 'block';
      play8BitSound('fanfare');
      createConfettiBurst(window.innerWidth / 2, window.innerHeight / 2);
    });
  }

  // ==========================================
  // 7. CASE STUDY QUICK-VIEW MODAL
  // ==========================================
  const caseStudyModal = document.getElementById('caseStudyModal');
  const closeCaseModalBtn = document.getElementById('closeCaseModalBtn');
  const modalProjectTag = document.getElementById('modalProjectTag');
  const modalProjectTitle = document.getElementById('modalProjectTitle');
  const modalProjectBody = document.getElementById('modalProjectBody');
  const viewProjectBtns = document.querySelectorAll('.view-project-btn');

  const caseStudyData = {
    loomflow: {
      tag: 'CANVAS COLLABORATION • 2024',
      title: 'LoomFlow Studio — Infinite Multiplayer Canvas',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          LoomFlow is a real-time infinite collaborative canvas built to rethink how product teams map user journeys, run rapid synthesis, and bridge design tokens directly to engineering codebases.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: var(--accent-cyan-pill); margin-bottom: 8px;">KEY DESIGN HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Zero-latency spatial multiplayer cursor rendering via binary WebSockets.</li>
            <li>Adaptive zoom hierarchy that switches from high-level mind-maps to pixel-level Figma components.</li>
            <li>Custom spatial keyboard shortcuts enabling 3x faster diagram creation without touching the mouse.</li>
          </ul>
        </div>
        <div style="display: flex; gap: 10px; font-family: var(--font-mono); font-size: 11px;">
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Role: Lead Product Designer</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Duration: 6 Months</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Outcome: 80k+ Active Teams</span>
        </div>
      `
    },
    zenith: {
      tag: 'FINTECH & PAYMENTS • 2024',
      title: 'Zenith Financial — Frictionless Global Payouts',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          Redesigning mobile payments and treasury management for independent creators, converting dense banking jargon into clean visual cashflow maps.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: #facc15; margin-bottom: 8px;">KEY DESIGN HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Reduced transaction checkout flow from 7 tedious screens to a single 2-tap gesture.</li>
            <li>Built an interactive split-payout calculator with real-time currency conversion graphs.</li>
            <li>Achieved 99.4% user task completion score in unmoderated usability tests.</li>
          </ul>
        </div>
      `
    },
    hyperion: {
      tag: 'DESIGN SYSTEMS • 2023',
      title: 'Hyperion Token Engine — Scalable Multi-Brand Pipeline',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          An automated token infrastructure syncing Figma design variables with React, iOS Swift, and Android Jetpack Compose token definitions.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: var(--accent-pink); margin-bottom: 8px;">KEY DESIGN HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Unified 1,200+ raw color hex codes into 48 semantic, accessibility-validated tokens.</li>
            <li>Automated CI pull requests for engineering repositories whenever designers publish Figma library updates.</li>
          </ul>
        </div>
      `
    },
    pulse: {
      tag: 'AI WORKFLOWS • 2024',
      title: 'Pulse AI Copilot — Ambient Interface for High Velocity',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          An ambient assistant that provides context-aware interaction states, keyboard micro-automations, and UI diffing right inside modern dev workspaces.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: #34d399; margin-bottom: 8px;">KEY DESIGN HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Zero-intrusive floating HUD with subtle glowing intent states.</li>
            <li>Visual diffing tool comparing mockups against live CSS properties in one click.</li>
          </ul>
        </div>
      `
    }
  };

  viewProjectBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const id = btn.dataset.projectId;
      const data = caseStudyData[id] || caseStudyData.loomflow;
      modalProjectTag.textContent = data.tag;
      modalProjectTitle.textContent = data.title;
      modalProjectBody.innerHTML = data.body;

      caseStudyModal.classList.add('open');
      caseStudyModal.setAttribute('aria-hidden', 'false');
      play8BitSound('chime');
    });
  });

  if (closeCaseModalBtn) {
    closeCaseModalBtn.addEventListener('click', () => {
      caseStudyModal.classList.remove('open');
      caseStudyModal.setAttribute('aria-hidden', 'true');
      play8BitSound('click');
    });
  }

  if (caseStudyModal) {
    caseStudyModal.addEventListener('click', (e) => {
      if (e.target === caseStudyModal) {
        caseStudyModal.classList.remove('open');
        caseStudyModal.setAttribute('aria-hidden', 'true');
      }
    });
  }

  // Filter Buttons
  const filterPills = document.querySelectorAll('.filter-pill');
  const projectCards = document.querySelectorAll('.project-card');

  filterPills.forEach((pill) => {
    pill.addEventListener('click', () => {
      filterPills.forEach((p) => p.classList.remove('active'));
      pill.classList.add('active');
      play8BitSound('blip');

      const filter = pill.dataset.filter;
      projectCards.forEach((card) => {
        if (filter === 'all' || card.dataset.category === filter) {
          card.style.display = 'flex';
        } else {
          card.style.display = 'none';
        }
      });
    });
  });

  // Skill Pills Sound
  const skillPills = document.querySelectorAll('.skill-pill');
  skillPills.forEach((pill) => {
    pill.addEventListener('click', () => {
      play8BitSound('coin');
      showToast(`Skill: ${pill.textContent.trim()} 🚀`);
    });
  });

  // ==========================================
  // 8. TOAST NOTIFICATION ENGINE
  // ==========================================
  const toast = document.getElementById('toast');
  const toastMessage = document.getElementById('toastMessage');
  let toastTimer = null;

  function showToast(message) {
    if (!toast || !toastMessage) return;
    toastMessage.textContent = message;
    toast.classList.add('show');

    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toast.classList.remove('show');
    }, 3000);
  }

  // Keyboard escape closes modals
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (contactModal) contactModal.classList.remove('open');
      if (caseStudyModal) caseStudyModal.classList.remove('open');
    }
  });

  console.log('Robin Portfolio Engine initialized successfully.');
});
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js_content)

print("Wrote app.js successfully")
