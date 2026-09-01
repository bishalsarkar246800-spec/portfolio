/**
 * Robin — Product Designer Portfolio Interactive Engine
 * Comprehensive Click Interactivity for ALL Buttons, Links, Stickers, Badges & Micro-apps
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

  function play8BitSound(type = 'blip', customFreq = null) {
    if (!soundEnabled) return;
    try {
      initAudio();
      if (!audioCtx) return;

      const now = audioCtx.currentTime;
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.connect(gain);
      gain.connect(audioCtx.destination);

      if (customFreq) {
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(customFreq, now);
        osc.frequency.exponentialRampToValueAtTime(customFreq * 1.5, now + 0.15);
        gain.gain.setValueAtTime(0.1, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.2);
        osc.start(now);
        osc.stop(now + 0.2);
        return;
      }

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
      } else if (type === 'laser') {
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(1200, now);
        osc.frequency.exponentialRampToValueAtTime(180, now + 0.18);
        gain.gain.setValueAtTime(0.09, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.18);
        osc.start(now);
        osc.stop(now + 0.18);
      } else if (type === 'bloom') {
        osc.type = 'sine';
        osc.frequency.setValueAtTime(320, now);
        osc.frequency.exponentialRampToValueAtTime(640, now + 0.12);
        osc.frequency.exponentialRampToValueAtTime(960, now + 0.25);
        gain.gain.setValueAtTime(0.1, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.3);
        osc.start(now);
        osc.stop(now + 0.3);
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
      console.warn('Audio FX context initialization', e);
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
        showToast('Sound Effects Enabled 🔊');
      } else {
        soundIcon.textContent = '🔇';
        soundLabel.textContent = 'FX OFF';
        showToast('Sound Effects Muted 🔇');
      }
    });
  }

  // ==========================================
  // 2. CONFETTI CANNON ENGINE
  // ==========================================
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
      p.vy += 0.35;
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

  // Pink Smiley Easter Egg Button
  const smileyBtn = document.getElementById('smileyBtn');
  if (smileyBtn) {
    smileyBtn.addEventListener('click', (e) => {
      const rect = smileyBtn.getBoundingClientRect();
      const x = rect.left + rect.width / 2;
      const y = rect.top + rect.height / 2;
      play8BitSound('fanfare');
      createConfettiBurst(x, y);
      showToast('🎉 You found the smiling Easter Egg! ✨');
    });
  }

  // ==========================================
  // 3. SOCIAL CIRCLES & EXTERNAL LINK BUTTONS
  // ==========================================
  const socialCircles = document.querySelectorAll('.social-circle');
  socialCircles.forEach((circle) => {
    circle.addEventListener('click', (e) => {
      play8BitSound('coin');
      const title = circle.getAttribute('title') || 'Social Profile';
      showToast(`Opening ${title} link ↗`);
    });
  });

  // ==========================================
  // 4. NAVIGATION TABS (Smooth Scroll & Audio)
  // ==========================================
  const navLinks = document.querySelectorAll('.nav-link');
  const sections = document.querySelectorAll('section[id]');

  navLinks.forEach((link) => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      play8BitSound('click');
      const targetId = link.getAttribute('href').substring(1);
      const targetSection = document.getElementById(targetId);
      if (targetSection) {
        targetSection.scrollIntoView({ behavior: 'smooth' });
        navLinks.forEach((l) => l.classList.remove('active'));
        link.classList.add('active');
      }
    });
  });

  function updateActiveNavOnScroll() {
    const scrollY = window.pageYOffset + 140;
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
  window.addEventListener('scroll', updateActiveNavOnScroll);

  // Back to Top Button
  const backToTopBtn = document.getElementById('backToTopBtn');
  if (backToTopBtn) {
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
      play8BitSound('chime');
    });
  }

  // ==========================================
  // 5. DRAGGABLE & CLICKABLE HERO STICKERS
  // ==========================================
  const draggables = document.querySelectorAll('.draggable-item');

  draggables.forEach((item) => {
    let isDragging = false;
    let hasMoved = false;
    let startX = 0;
    let startY = 0;

    item.addEventListener('pointerdown', (e) => {
      isDragging = true;
      hasMoved = false;
      initAudio();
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

      if (Math.abs(dx) > 3 || Math.abs(dy) > 3) {
        hasMoved = true;
      }
      item.style.transform = `translate3d(${dx}px, ${dy}px, 0)`;
    });

    const endDrag = (e) => {
      if (!isDragging) return;
      isDragging = false;
      item.style.cursor = 'pointer';
      item.style.zIndex = '15';

      // If clicked without dragging, trigger button action
      if (!hasMoved) {
        handleStickerClick(item);
      } else {
        play8BitSound('blip');
      }
    };

    item.addEventListener('pointerup', endDrag);
    item.addEventListener('pointercancel', endDrag);
  });

  function handleStickerClick(item) {
    const id = item.id;
    if (id === 'stickerMadeThings') {
      play8BitSound('coin');
      document.getElementById('case-studies')?.scrollIntoView({ behavior: 'smooth' });
      showToast('Jumping to Featured Projects 📂');
    } else if (id === 'stickerSweatDetails') {
      play8BitSound('chime');
      document.getElementById('about')?.scrollIntoView({ behavior: 'smooth' });
      showToast('Exploring the details in About Me ✨');
    } else if (id === 'stickerProductDesigner') {
      play8BitSound('fanfare');
      showToast('📊 Data Scientist & ML Engineer');
    } else if (id === 'stickerChicago') {
      play8BitSound('coin');
      showToast('📍 Based in Chicago, IL (Available Worldwide)');
    }
  }

  // ==========================================
  // 6. ROBIN PIXEL LETTERS (Musical Arpeggio)
  // ==========================================
  const pixelChars = document.querySelectorAll('.pixel-char');
  const chordNotes = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25]; // C4, D4, E4, G4, A4

  pixelChars.forEach((char, index) => {
    char.style.cursor = 'pointer';
    char.addEventListener('click', () => {
      const note = chordNotes[index % chordNotes.length];
      play8BitSound(null, note);
      char.style.transform = 'translateY(-10px) scale(1.2)';
      char.style.color = '#38bdf8';
      setTimeout(() => {
        char.style.transform = '';
        char.style.color = '';
      }, 300);
      showToast(`Note: ${char.textContent} 🎵`);
    });
  });

  // ==========================================
  // 7. FLOATING AVATARS (Interactive Click)
  // ==========================================
  const avatarLeft = document.getElementById('avatarLeft');
  const avatarRight = document.getElementById('avatarRight');

  function setupAvatarClick(avatarEl, name) {
    if (!avatarEl) return;
    avatarEl.style.cursor = 'default';
  }
  setupAvatarClick(avatarLeft, 'Front Avatar');
  setupAvatarClick(avatarRight, 'Profile Avatar');

  // ==========================================
  // 8. EYE & FLOWER HEADLINE BADGES
  // ==========================================
  const greenEyeBadge = document.querySelector('.badge-green-eye');
  const pinkFlowerBadge = document.querySelector('.badge-pink-flower');

  if (greenEyeBadge) {
    greenEyeBadge.style.cursor = 'pointer';
    greenEyeBadge.addEventListener('click', () => {
      play8BitSound('laser');
      greenEyeBadge.style.transform = 'scale(1.3) rotate(360deg)';
      setTimeout(() => { greenEyeBadge.style.transform = ''; }, 500);
      showToast('Laser-sharp focus on seamless interaction 👁️');
    });
  }

  if (pinkFlowerBadge) {
    pinkFlowerBadge.style.cursor = 'pointer';
    pinkFlowerBadge.addEventListener('click', (e) => {
      play8BitSound('bloom');
      pinkFlowerBadge.style.transform = 'scale(1.35) rotate(-180deg)';
      setTimeout(() => { pinkFlowerBadge.style.transform = ''; }, 500);
      const rect = pinkFlowerBadge.getBoundingClientRect();
      createConfettiBurst(rect.left + rect.width / 2, rect.top + rect.height / 2);
      showToast('Blooming with delightful micro-moments 🌸');
    });
  }

  // ==========================================
  // 9. VINYL MUSIC PLAYER WIDGET (Interactive Toggle)
  // ==========================================
  const musicWidget = document.querySelector('.music-player-widget');
  const vinylDisc = document.getElementById('vinylDisc');
  const songTitle = document.querySelector('.song-title');
  let isMusicPlaying = true;

  if (musicWidget) {
    musicWidget.style.cursor = 'pointer';
    musicWidget.addEventListener('click', () => {
      isMusicPlaying = !isMusicPlaying;
      if (isMusicPlaying) {
        vinylDisc?.classList.add('spinning');
        document.querySelectorAll('.bar').forEach((b) => b.style.animationPlayState = 'running');
        play8BitSound('chime');
        if (songTitle) songTitle.textContent = 'Tycho — Epoch (Studio Session)';
        showToast('Music Player: Resumed 🎵');
      } else {
        vinylDisc?.classList.remove('spinning');
        document.querySelectorAll('.bar').forEach((b) => b.style.animationPlayState = 'paused');
        play8BitSound('click');
        if (songTitle) songTitle.textContent = 'Playback Paused ⏸️';
        showToast('Music Player: Paused ⏸️');
      }
    });
  }

  // "What's up" badge click
  const whatsUpPill = document.querySelector('.whats-up-pill');
  if (whatsUpPill) {
    whatsUpPill.style.cursor = 'pointer';
    whatsUpPill.addEventListener('click', () => {
      play8BitSound('coin');
      whatsUpPill.style.transform = 'scale(1.1)';
      setTimeout(() => { whatsUpPill.style.transform = ''; }, 300);
      showToast('Always building and experimenting ✨');
    });
  }

  // ==========================================
  // 10. SKILL PILLS (Clickable Powerups)
  // ==========================================
  const skillPills = document.querySelectorAll('.skill-pill');
  skillPills.forEach((pill) => {
    pill.addEventListener('click', () => {
      pill.classList.toggle('selected');
      play8BitSound('coin');
      const skillName = pill.textContent.trim();
      showToast(`Skill: ${skillName} 🚀`);
    });
  });

  // ==========================================
  // 11. CASE STUDY FILTER BUTTONS & CARDS
  // ==========================================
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
          card.style.animation = 'fadeIn 0.3s ease';
        } else {
          card.style.display = 'none';
        }
      });
      showToast(`Filtered: ${pill.textContent.trim()}`);
    });
  });

  // Project Card Whole Click
  projectCards.forEach((card) => {
    card.style.cursor = 'pointer';
    card.addEventListener('click', (e) => {
      // Avoid double trigger if clicking button directly
      if (e.target.closest('.view-project-btn')) return;
      const btn = card.querySelector('.view-project-btn');
      if (btn) btn.click();
    });
  });

  // ==========================================
  // 12. CASE STUDY QUICK-VIEW MODAL
  // ==========================================
  const caseStudyModal = document.getElementById('caseStudyModal');
  const closeCaseModalBtn = document.getElementById('closeCaseModalBtn');
  const modalProjectTag = document.getElementById('modalProjectTag');
  const modalProjectTitle = document.getElementById('modalProjectTitle');
  const modalProjectBody = document.getElementById('modalProjectBody');
  const viewProjectBtns = document.querySelectorAll('.view-project-btn');

  const caseStudyData = {
        spam_classifier: {
      tag: 'MACHINE LEARNING & NLP • 2026',
      title: 'Email / Spam Classifier — Real-Time ML Security Pipeline',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          An advanced machine learning and NLP-powered spam classification system designed to analyze incoming email streams, detect phishing attempts, and filter malicious payloads with sub-millisecond latency.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: var(--accent-cyan-pill); margin-bottom: 8px;">TECHNICAL HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Trained on 500k+ real-world email corpuses utilizing TF-IDF vectorization and Multinomial Naive Bayes / Transformer encoders.</li>
            <li>Achieved 99.2% classification accuracy with an extremely low false-positive rate (<0.08%).</li>
            <li>Real-time REST API endpoint built with FastAPI & Python for instant mobile inbox integration.</li>
          </ul>
        </div>
        <div style="display: flex; gap: 10px; font-family: var(--font-mono); font-size: 11px; flex-wrap: wrap;">
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Stack: Python, Scikit-Learn, FastAPI</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Role: ML Engineer & Developer</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Accuracy: 99.2%</span>
        </div>
      `
    },
    software_forge: {
      tag: 'DEVELOPER PLATFORM • 2026',
      title: 'SoftwareForge — Intelligent Collaborative Dev Platform',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          SoftwareForge is a comprehensive developer productivity suite unifying automated repository scaffolding, test matrix orchestrations, and live team contribution insights.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: #34d399; margin-bottom: 8px;">TECHNICAL HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Automated project scaffolding with modern microservices, Docker compose, and CI/CD pipelines.</li>
            <li>Real-time collaboration engine tracking active team sprints, commit graphs, and deploy status.</li>
            <li>Clean responsive dashboard built with modern full-stack frameworks and high-performance caching.</li>
          </ul>
        </div>
        <div style="display: flex; gap: 10px; font-family: var(--font-mono); font-size: 11px; flex-wrap: wrap;">
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Stack: React, Node.js, Docker, WebSockets</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Role: Full-Stack Architect</span>
        </div>
      `
    },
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
        <div style="display: flex; gap: 10px; font-family: var(--font-mono); font-size: 11px; flex-wrap: wrap;">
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
    btn.addEventListener('click', (e) => {
      e.stopPropagation();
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

  // ==========================================
  // 13. INTERACTIVE 8-BIT PIXEL CANVAS (Playground)
  // ==========================================
  const pixelGrid = document.getElementById('pixelGrid');
  const paletteSwatches = document.querySelectorAll('.palette-swatch');
  const clearPixelGridBtn = document.getElementById('clearPixelGrid');
  const stampSmileyBtn = document.getElementById('stampSmiley');

  let activeColor = '#f472b6';
  let isDrawingPixel = false;

  if (pixelGrid) {
    for (let i = 0; i < 256; i++) {
      const cell = document.createElement('div');
      cell.classList.add('pixel-cell');
      cell.dataset.index = i;

      cell.addEventListener('mousedown', () => {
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

  paletteSwatches.forEach((swatch) => {
    swatch.addEventListener('click', () => {
      paletteSwatches.forEach((s) => s.classList.remove('active'));
      swatch.classList.add('active');
      activeColor = swatch.dataset.color;
      play8BitSound('click');
      showToast(`Selected Color: ${swatch.title || activeColor}`);
    });
  });

  if (clearPixelGridBtn) {
    clearPixelGridBtn.addEventListener('click', () => {
      document.querySelectorAll('.pixel-cell').forEach((cell) => {
        cell.style.backgroundColor = '#161510';
      });
      play8BitSound('blip');
      showToast('Canvas cleared 🧹');
    });
  }

  if (stampSmileyBtn) {
    stampSmileyBtn.addEventListener('click', () => {
      const cells = document.querySelectorAll('.pixel-cell');
      cells.forEach((c) => (c.style.backgroundColor = '#161510'));

      const pinkIndices = [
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
        86, 89,
        133, 138,
        150, 151, 152, 153
      ];

      pinkIndices.forEach((idx) => {
        if (cells[idx]) cells[idx].style.backgroundColor = '#f472b6';
      });

      darkEyesAndSmile.forEach((idx) => {
        if (cells[idx]) cells[idx].style.backgroundColor = '#14130e';
      });

      play8BitSound('coin');
      showToast('Stamped Bishal Smiley! 🌸');
    });
  }

  // ==========================================
  // 14. CONTACT MODAL & FORM SUBMISSION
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

  if (contactModal) {
    contactModal.addEventListener('click', (e) => {
      if (e.target === contactModal) {
        closeContactModal();
      }
    });
  }

  if (copyEmailBtn) {
    copyEmailBtn.addEventListener('click', () => {
      const email = 'krishsarkar246800@gmail.com';
      navigator.clipboard.writeText(email).then(() => {
        copyBtnText.textContent = 'Copied!';
        play8BitSound('coin');
        showToast('📋 Copied krishsarkar246800@gmail.com to clipboard!');
        setTimeout(() => {
          copyBtnText.textContent = 'Copy Email';
        }, 2500);
      });
    });
  }

  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      contactForm.style.display = 'none';
      if (formSuccessMessage) formSuccessMessage.style.display = 'block';
      play8BitSound('fanfare');
      createConfettiBurst(window.innerWidth / 2, window.innerHeight / 2);
      showToast('🎉 Message sent successfully!');
    });
  }

  // ==========================================
  // 15. TOAST NOTIFICATION ENGINE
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

  // Global escape key
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (contactModal) contactModal.classList.remove('open');
      if (caseStudyModal) caseStudyModal.classList.remove('open');
    }
  });

  console.log('All buttons and interactive nodes initialized with sound & action.');
});

// ==========================================
const robinContainer = document.querySelector('.robin-master-canvas-container');
const heroHeadline = document.querySelector('.hero-headline');

function handleHeroHoverEnter() {
  if (!robinContainer) return;
  robinContainer.classList.add('hovered');
  play8BitSound('blip');
}

function handleHeroHoverLeave() {
  if (!robinContainer) return;
  robinContainer.classList.remove('hovered');
}

if (robinContainer) {
  robinContainer.addEventListener('mouseenter', handleHeroHoverEnter);
  robinContainer.addEventListener('mouseleave', handleHeroHoverLeave);

  // Mobile / touch toggle
  robinContainer.addEventListener('click', (e) => {
    // If not dragging sticker
    if (!e.target.closest('.draggable-item')) {
      robinContainer.classList.toggle('hovered');
      play8BitSound('click');
    }
  });

  // Subtle interactive parallax tilt on mousemove
  robinContainer.addEventListener('mousemove', (e) => {
    if (!robinContainer.classList.contains('hovered')) return;
    const rect = robinContainer.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width - 0.5;
    const y = (e.clientY - rect.top) / rect.height - 0.5;
    const cropBox = document.getElementById('cropBox');
    if (cropBox) {
      cropBox.style.transform = `translate(${145 + x * 20}px, ${20 + y * 20}px) scale(1.05)`;
    }
  });

  robinContainer.addEventListener('mouseleave', () => {
    const cropBox = document.getElementById('cropBox');
    if (cropBox) {
      cropBox.style.transform = '';
    }
  });
}

if (heroHeadline) {
  heroHeadline.addEventListener('mouseenter', handleHeroHoverEnter);
  heroHeadline.addEventListener('mouseleave', handleHeroHoverLeave);
}

// ==========================================
// 17. TORN STAMP BADGES & ABOUT POLAROID INTERACTIONS
// ==========================================
const tornStampBtns = document.querySelectorAll('.torn-stamp-btn');
const stampIconChips = document.querySelectorAll('.stamp-icon-chip');
const whatsUpBox = document.getElementById('whatsUpBox');

tornStampBtns.forEach((btn) => {
  btn.addEventListener('click', () => {
    play8BitSound('coin');
    const skill = btn.dataset.skill || btn.textContent.trim();
    showToast(`Craft Skill: ${skill} ⚡`);
  });
});

stampIconChips.forEach((chip) => {
  chip.addEventListener('click', () => {
    play8BitSound('fanfare');
    const emoji = chip.querySelector('.chip-emoji')?.textContent || '✨';
    createConfettiBurst(window.innerWidth / 2, window.innerHeight * 0.7);
    showToast(`Superpower: ${emoji}`);
  });
});

if (whatsUpBox) {
  whatsUpBox.addEventListener('click', () => {
    play8BitSound('chime');
    whatsUpBox.style.transform = 'scale(1.15) rotate(-2deg)';
    setTimeout(() => { whatsUpBox.style.transform = ''; }, 400);
    showToast("Currently 2nd Year B.Tech CSE (DS & ML) @ LPU 🎓");
  });
}

// ==========================================
// 18. PLAYGROUND MOODBOARD INTERACTION (Drag, Zoom & Modal Preview)
// ==========================================
const pgCards = document.querySelectorAll('.draggable-pg-card');
const playgroundModal = document.getElementById('playgroundModal');
const closePgModalBtn = document.getElementById('closePgModalBtn');
const pgModalTitle = document.getElementById('pgModalTitle');
const pgModalImg = document.getElementById('pgModalImg');
const pgModalTag = document.getElementById('pgModalTag');
const pgModalDesc = document.getElementById('pgModalDesc');
const moodboardStage = document.getElementById('moodboardStage');
const zoomInBtn = document.getElementById('zoomInBtn');
const zoomOutBtn = document.getElementById('zoomOutBtn');

let currentZoom = 1.0;

if (zoomInBtn && moodboardStage) {
  zoomInBtn.addEventListener('click', () => {
    if (currentZoom < 1.4) {
      currentZoom += 0.15;
      moodboardStage.style.transform = `scale(${currentZoom})`;
      play8BitSound('coin');
      showToast(`Zoom: ${Math.round(currentZoom * 100)}% 🔍`);
    }
  });
}

if (zoomOutBtn && moodboardStage) {
  zoomOutBtn.addEventListener('click', () => {
    if (currentZoom > 0.75) {
      currentZoom -= 0.15;
      moodboardStage.style.transform = `scale(${currentZoom})`;
      play8BitSound('click');
      showToast(`Zoom: ${Math.round(currentZoom * 100)}% 🔍`);
    }
  });
}

pgCards.forEach((card) => {
  let isDragging = false;
  let hasMoved = false;
  let startX = 0;
  let startY = 0;

  card.addEventListener('pointerdown', (e) => {
    isDragging = true;
    hasMoved = false;
    initAudio();
    startX = e.clientX;
    startY = e.clientY;
    card.setPointerCapture(e.pointerId);
    card.style.zIndex = '100';
  });

  card.addEventListener('pointermove', (e) => {
    if (!isDragging) return;
    const dx = e.clientX - startX;
    const dy = e.clientY - startY;

    if (Math.abs(dx) > 4 || Math.abs(dy) > 4) {
      hasMoved = true;
    }
    card.style.transform = `translate3d(${dx}px, ${dy}px, 0)`;
  });

  const endCardDrag = () => {
    if (!isDragging) return;
    isDragging = false;
    card.style.zIndex = '10';

    if (!hasMoved) {
      // Clicked -> Open Preview Modal
      openPlaygroundPreview(card);
    } else {
      play8BitSound('blip');
    }
  };

  card.addEventListener('pointerup', endCardDrag);
  card.addEventListener('pointercancel', endCardDrag);
});

function openPlaygroundPreview(card) {
  if (!playgroundModal) return;
  const title = card.dataset.title || 'Creative Experiment';
  const tag = card.dataset.tape || 'PLAYGROUND';
  const img = card.dataset.img || card.querySelector('img')?.src;
  const desc = card.dataset.desc || 'An interactive exploration in visual design and digital craft.';

  if (pgModalTitle) pgModalTitle.textContent = title;
  if (pgModalTag) pgModalTag.textContent = tag.toUpperCase();
  if (pgModalImg) pgModalImg.src = img;
  if (pgModalDesc) pgModalDesc.textContent = desc;

  playgroundModal.classList.add('open');
  playgroundModal.setAttribute('aria-hidden', 'false');
  play8BitSound('chime');
}

if (closePgModalBtn) {
  closePgModalBtn.addEventListener('click', () => {
    playgroundModal.classList.remove('open');
    playgroundModal.setAttribute('aria-hidden', 'true');
    play8BitSound('click');
  });
}

if (playgroundModal) {
  playgroundModal.addEventListener('click', (e) => {
    if (e.target === playgroundModal) {
      playgroundModal.classList.remove('open');
      playgroundModal.setAttribute('aria-hidden', 'true');
    }
  });
}

// ==========================================
// 19. 2-PAGE INTERACTIVE CONTACT FLOW
// Matches media_1788203389601.png & media_1788203443632.png
// ==========================================
const contactPage1 = document.getElementById('contactPage1');
const contactPage2 = document.getElementById('contactPage2');
const triggerContactPage2Btn = document.getElementById('triggerContactPage2Btn');
const backToPage1Btn = document.getElementById('backToPage1Btn');
const formStep1 = document.getElementById('formStep1');
const formStep2 = document.getElementById('formStep2');
const toStep2Btn = document.getElementById('toStep2Btn');
const backToStep1Btn = document.getElementById('backToStep1Btn');
const mustardContactForm = document.getElementById('mustardContactForm');
const mustardFormSuccess = document.getElementById('mustardFormSuccess');
const copyContactEmailBtn = document.getElementById('copyContactEmailBtn');
const authorReactionBtn = document.getElementById('authorReactionBtn');
const reactionCount = document.getElementById('reactionCount');
const navContactBtn = document.getElementById('navContactBtn');
const heroCtaBtn = document.getElementById('heroCtaBtn');

function showContactPage2() {
  if (contactPage1 && contactPage2) {
    contactPage1.classList.remove('active');
    contactPage2.classList.add('active');
    play8BitSound('bloom');
    const contactSection = document.getElementById('contact');
    if (contactSection) {
      contactSection.scrollIntoView({ behavior: 'smooth' });
    }
  }
}

function showContactPage1() {
  if (contactPage1 && contactPage2) {
    contactPage2.classList.remove('active');
    contactPage1.classList.add('active');
    play8BitSound('click');
  }
}

if (triggerContactPage2Btn) {
  triggerContactPage2Btn.addEventListener('click', showContactPage2);
}

if (navContactBtn) {
  navContactBtn.addEventListener('click', showContactPage2);
}

if (heroCtaBtn) {
  heroCtaBtn.addEventListener('click', showContactPage2);
}

if (backToPage1Btn) {
  backToPage1Btn.addEventListener('click', showContactPage1);
}

// Step 1 -> Step 2
if (toStep2Btn) {
  toStep2Btn.addEventListener('click', () => {
    const msgInput = document.getElementById('mustardMessageInput');
    if (msgInput && msgInput.value.trim() === '') {
      showToast('✍️ Please write a quick message first!');
      play8BitSound('laser');
      msgInput.focus();
      return;
    }
    if (formStep1 && formStep2) {
      formStep1.classList.remove('active-step');
      formStep2.classList.add('active-step');
      play8BitSound('coin');
    }
  });
}

// Step 2 -> Step 1
if (backToStep1Btn) {
  backToStep1Btn.addEventListener('click', () => {
    if (formStep1 && formStep2) {
      formStep2.classList.remove('active-step');
      formStep1.classList.add('active-step');
      play8BitSound('click');
    }
  });
}

// Form Submit
if (mustardContactForm) {
  mustardContactForm.addEventListener('submit', (e) => {
    e.preventDefault();
    play8BitSound('fanfare');
    if (mustardFormSuccess) {
      mustardContactForm.style.display = 'none';
      mustardFormSuccess.style.display = 'block';
    }
    showToast('🚀 Message sent successfully to Bishal!');
    createConfettiBurst(window.innerWidth / 2, window.innerHeight / 2);
  });
}

// Copy Email Button
if (copyContactEmailBtn) {
  copyContactEmailBtn.addEventListener('click', () => {
    navigator.clipboard.writeText('krishsarkar246800@gmail.com').then(() => {
      play8BitSound('coin');
      showToast('📋 Copied krishsarkar246800@gmail.com to clipboard!');
    }).catch(() => {
      showToast('Email: krishsarkar246800@gmail.com');
    });
  });
}

// Reaction Button
if (authorReactionBtn && reactionCount) {
  let count = 1;
  authorReactionBtn.addEventListener('click', () => {
    count++;
    reactionCount.textContent = count;
    play8BitSound('coin');
    authorReactionBtn.style.transform = 'scale(1.25)';
    setTimeout(() => {
      authorReactionBtn.style.transform = 'none';
    }, 200);
    showToast(`⚡ Bishal received +1 energy! (Total: ${count})`);
  });
}
