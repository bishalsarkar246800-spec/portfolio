css_content = """/* ==========================================================================
   Robin — Product Designer Portfolio Stylesheet
   Retro-Modern Pixel & Sketch Craft Aesthetic
   ========================================================================== */

/* --- CSS Variables & Design Tokens --- */
:root {
  --bg-dark: #13120d;
  --bg-stage: #14130e;
  --bg-card: #1a1913;
  --bg-card-hover: #222119;
  
  --text-pure: #ffffff;
  --text-cream: #f4f4ec;
  --text-muted: #9c9b91;
  --text-dark: #14130e;

  /* Accents matching screenshot */
  --accent-gold-nav: #786018;
  --accent-gold-border: #68531a;
  --accent-pink: #f472b6;
  --accent-flower-center: #fbbf24;
  --accent-green-eye: #10b981;
  --accent-green-pupil: #34d399;
  --accent-blue-cta: #2563eb;
  --accent-terracotta: #c2410c;
  --accent-cyan-pill: #38bdf8;
  --accent-sage-bg: #223832;
  --accent-slate-pill: #383b42;
  --accent-mustard-tape: #7e6718;
  --accent-emerald-tape: #1c5d46;

  /* Social Badge Colors */
  --social-linkedin: #947324;
  --social-dribbble: #941e4d;
  --social-instagram: #1d7052;

  /* Typography Stacks */
  --font-pixel: 'Silkscreen', 'Press Start 2P', monospace;
  --font-hand: 'Caveat', cursive;
  --font-sans: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono: 'JetBrains Mono', monospace;

  --transition-smooth: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  --transition-bounce: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

/* --- Global Reset & Base Setup --- */
*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  scroll-behavior: smooth;
  font-size: 16px;
  background-color: var(--bg-dark);
  color: var(--text-cream);
  font-family: var(--font-sans);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

body.site-body {
  background-color: var(--bg-dark);
  min-height: 100vh;
  overflow-x: hidden;
  position: relative;
}

/* Subtle background noise texture */
.bg-noise-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  pointer-events: none;
  z-index: 0;
  opacity: 0.025;
  background-image: radial-gradient(#fff 1px, transparent 1px);
  background-size: 24px 24px;
}

.bg-ambient-glow {
  position: fixed;
  top: 15%;
  left: 50%;
  transform: translateX(-50%);
  width: 700px;
  height: 450px;
  background: radial-gradient(circle, rgba(120, 96, 24, 0.08) 0%, rgba(20, 19, 14, 0) 70%);
  pointer-events: none;
  z-index: 0;
}

/* Sound Toggle Floating Button */
.sound-toggle-btn {
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: 90;
  background: rgba(26, 25, 19, 0.9);
  border: 1px solid var(--accent-gold-border);
  border-radius: 24px;
  padding: 8px 14px;
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--text-cream);
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.05em;
  cursor: pointer;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(8px);
  transition: var(--transition-smooth);
}

.sound-toggle-btn:hover {
  transform: scale(1.05);
  border-color: var(--text-cream);
}

/* --- Header & Top Navigation --- */
.site-header {
  position: sticky;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 100;
  background: rgba(19, 18, 13, 0.88);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.04);
}

.header-container {
  max-width: 1380px;
  margin: 0 auto;
  padding: 14px 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 16px;
}

/* Pink Smiley Badge */
.pink-smiley-badge {
  background: none;
  border: none;
  cursor: pointer;
  padding: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: var(--transition-bounce);
}

.smiley-svg {
  width: 32px;
  height: 32px;
  display: block;
  filter: drop-shadow(0 2px 6px rgba(244, 114, 182, 0.3));
  transition: var(--transition-bounce);
}

.pink-smiley-badge:hover .smiley-svg {
  transform: scale(1.15) rotate(12deg);
}

/* Navigation Links */
.nav-links {
  display: flex;
  align-items: center;
  gap: 6px;
}

.nav-link {
  text-decoration: none;
  color: var(--text-muted);
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 600;
  letter-spacing: 0.08em;
  padding: 7px 14px;
  border-radius: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: var(--transition-smooth);
}

.nav-link:hover {
  color: var(--text-pure);
  background: rgba(255, 255, 255, 0.06);
}

/* Active HOME tab matching reference */
.nav-link.active {
  background-color: var(--accent-gold-nav);
  color: #fff9db;
  border: 1px solid rgba(250, 204, 21, 0.25);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.15), 0 2px 6px rgba(0, 0, 0, 0.3);
}

.nav-star {
  color: #fef08a;
  font-size: 13px;
  line-height: 1;
}

.nav-icon {
  font-size: 12px;
  opacity: 0.85;
}

/* Header Right */
.header-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

.social-circles {
  display: flex;
  align-items: center;
  gap: 8px;
}

.social-circle {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  text-decoration: none;
  color: #ffffff;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.3);
  transition: var(--transition-bounce);
}

.circle-linkedin { background-color: var(--social-linkedin); }
.circle-dribbble { background-color: var(--social-dribbble); }
.circle-instagram { background-color: var(--social-instagram); }

.social-circle:hover {
  transform: translateY(-2px) scale(1.1);
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.5);
}

.social-text {
  margin-top: -1px;
}

/* Outlined Heart Contact Pill */
.nav-contact-btn {
  background: transparent;
  border: 1.2px solid rgba(255, 255, 255, 0.28);
  border-radius: 4px;
  padding: 6px 14px;
  display: flex;
  align-items: center;
  gap: 6px;
  color: var(--text-cream);
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 600;
  letter-spacing: 0.08em;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.nav-contact-btn:hover {
  border-color: var(--text-pure);
  background: rgba(255, 255, 255, 0.08);
  transform: translateY(-1px);
}

.nav-heart {
  font-size: 13px;
  color: var(--accent-pink);
}

/* --- Main Layout --- */
.site-main {
  position: relative;
  z-index: 1;
}

/* --- HERO SECTION --- */
.hero-section {
  min-height: 88vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px 24px 60px 24px;
  position: relative;
}

.hero-stage {
  max-width: 900px;
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
}

/* Top Row: "my name is" & Stickers */
.hero-top-elements {
  width: 100%;
  max-width: 640px;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  margin-bottom: 8px;
  position: relative;
}

.name-intro-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  transform: translateY(4px);
}

.handwritten-intro {
  font-family: var(--font-hand);
  font-size: 24px;
  font-weight: 600;
  color: #dedecf;
  letter-spacing: 0.02em;
}

.squiggle-underline {
  margin-top: -3px;
}

/* Stickers Generic Setup */
.draggable-item {
  cursor: grab;
  user-select: none;
  touch-action: none;
  z-index: 15;
}

.draggable-item:active {
  cursor: grabbing;
  z-index: 50;
}

/* Sticker: MADE THINGS */
.sticker-made-things {
  background-color: var(--accent-sage-bg);
  border: 1.5px solid var(--accent-cyan-pill);
  border-radius: 20px;
  padding: 5px 14px;
  transform: rotate(-6deg);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
  transition: box-shadow 0.2s ease, transform 0.2s ease;
}

.sticker-made-things:hover {
  transform: rotate(-3deg) scale(1.05);
  box-shadow: 0 6px 18px rgba(56, 189, 248, 0.25);
}

.sticker-made-things .sticker-text {
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #a7f3d0;
}

/* Sticker: SWEAT THE DETAILS */
.sticker-sweat-details {
  background-color: var(--accent-slate-pill);
  border: 1.2px solid #52525b;
  border-radius: 20px;
  padding: 5px 14px;
  transform: rotate(5deg);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
  transition: box-shadow 0.2s ease, transform 0.2s ease;
}

.sticker-sweat-details:hover {
  transform: rotate(2deg) scale(1.05);
  box-shadow: 0 6px 18px rgba(255, 255, 255, 0.15);
}

.sticker-sweat-details .sticker-text {
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #d6d3d1;
}

/* Center Master Canvas: ROBIN Box */
.robin-master-canvas-container {
  position: relative;
  width: 100%;
  max-width: 660px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 10px 0 16px 0;
}

/* Sticker 3: Product Designer Tape */
.tape-product-designer {
  position: absolute;
  left: -20px;
  bottom: 0px;
  display: flex;
  align-items: flex-end;
  gap: 2px;
  transform: rotate(-3deg);
  transition: transform 0.2s ease;
}

.tape-product-designer:hover {
  transform: rotate(0deg) scale(1.06);
}

.tape-product-designer-inner {
  background-color: var(--accent-mustard-tape);
  padding: 4px 12px;
  border-radius: 2px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.45);
}

.tape-text-handwritten {
  font-family: var(--font-hand);
  font-size: 21px;
  font-weight: 700;
  color: #ffffff;
  white-space: nowrap;
}

.hand-arrow {
  filter: drop-shadow(0 2px 4px rgba(0,0,0,0.4));
}

.arrow-to-box {
  margin-bottom: 12px;
  margin-left: -4px;
}

/* The ROBIN Frame Box */
.robin-frame-wrapper {
  position: relative;
  width: 380px;
  height: 126px;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Red Hand-Drawn Sketch Box */
.sketch-rect-red {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 1;
}

/* Blue Hand-Drawn Sketch Box */
.sketch-rect-blue {
  position: absolute;
  top: 0;
  right: 0;
  width: 53%;
  height: 100%;
  pointer-events: none;
  z-index: 3;
}

/* Crop Tool Selection Overlay */
.crop-selection-overlay {
  position: absolute;
  top: -12px;
  right: -14px;
  width: 58%;
  height: 150px;
  background-color: rgba(235, 233, 245, 0.94);
  z-index: 2;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
  border-radius: 1px;
  transition: transform 0.2s ease;
}

/* 4 L-Corner Crop Handles */
.crop-corner {
  position: absolute;
  width: 10px;
  height: 10px;
  border-color: #14130e;
  border-style: solid;
}

.corner-top-left {
  top: -2px;
  left: -2px;
  border-width: 3.5px 0 0 3.5px;
}

.corner-top-right {
  top: -2px;
  right: -2px;
  border-width: 3.5px 3.5px 0 0;
}

.corner-bottom-left {
  bottom: -2px;
  left: -2px;
  border-width: 0 0 3.5px 3.5px;
}

.corner-bottom-right {
  bottom: -2px;
  right: -2px;
  border-width: 0 3.5px 3.5px 0;
}

/* Big 8-Bit Pixel Typography */
.pixel-robin-letters {
  position: relative;
  z-index: 4;
  font-family: var(--font-pixel);
  font-size: 78px;
  font-weight: 700;
  letter-spacing: 0.12em;
  color: #e5e5dc;
  display: flex;
  align-items: center;
  justify-content: center;
  text-shadow: 3px 3px 0px #12110c;
  transform: translateY(-2px);
  user-select: none;
}

.pixel-char {
  display: inline-block;
  transition: transform 0.15s ease, color 0.15s ease;
}

.pixel-char:hover {
  transform: translateY(-4px) scale(1.08);
  color: #ffffff;
}

/* Sticker 4: Chicago, IL Tape */
.tape-chicago {
  position: absolute;
  right: -10px;
  bottom: -4px;
  display: flex;
  align-items: flex-start;
  gap: 2px;
  transform: rotate(2deg);
  transition: transform 0.2s ease;
}

.tape-chicago:hover {
  transform: rotate(-1deg) scale(1.06);
}

.tape-chicago-inner {
  background-color: var(--accent-emerald-tape);
  padding: 4px 12px;
  border-radius: 2px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.45);
}

.arrow-to-crop {
  margin-top: -14px;
  margin-right: -4px;
}

/* Status Indicator Row */
.status-indicator-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 14px;
  margin-bottom: 40px;
}

.status-blue-dot {
  width: 8px;
  height: 8px;
  background-color: #3b82f6;
  border-radius: 50%;
  box-shadow: 0 0 8px #3b82f6, 0 0 16px rgba(59, 130, 246, 0.6);
  animation: pulseDot 2s infinite ease-in-out;
}

@keyframes pulseDot {
  0%, 100% { transform: scale(1); opacity: 0.9; }
  50% { transform: scale(1.25); opacity: 1; box-shadow: 0 0 12px #60a5fa, 0 0 20px rgba(96, 165, 250, 0.8); }
}

.status-text-uppercase {
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.16em;
  color: #d1d0c5;
}

/* Floating Avatars (Orbiting Left and Right) */
.floating-avatar {
  position: absolute;
  z-index: 10;
  transition: transform 0.3s ease;
}

.avatar-orbit-left {
  left: 20px;
  top: 54%;
  animation: floatOrbLeft 6s ease-in-out infinite;
}

.avatar-orbit-right {
  right: 20px;
  top: 58%;
  animation: floatOrbRight 7s ease-in-out infinite 0.5s;
}

@keyframes floatOrbLeft {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-12px) rotate(-3deg); }
}

@keyframes floatOrbRight {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-14px) rotate(3deg); }
}

.avatar-border-ring {
  width: 66px;
  height: 66px;
  border-radius: 50%;
  border: 4px solid var(--accent-terracotta);
  overflow: hidden;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.6);
  background-color: var(--bg-card);
  transition: var(--transition-bounce);
}

.floating-avatar:hover .avatar-border-ring {
  transform: scale(1.15);
  border-color: #ea580c;
  box-shadow: 0 10px 30px rgba(234, 88, 12, 0.4);
}

.avatar-photo {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

/* Main Headline */
.main-headline-container {
  text-align: center;
  margin-bottom: 28px;
  max-width: 780px;
}

.hero-headline {
  font-size: 46px;
  font-weight: 800;
  line-height: 1.25;
  color: var(--text-pure);
  letter-spacing: -0.025em;
}

.headline-line-1, .headline-line-2 {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  flex-wrap: wrap;
}

.badge-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  vertical-align: middle;
  transform: translateY(-2px);
  transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.badge-icon:hover {
  transform: translateY(-4px) scale(1.2) rotate(15deg);
}

/* Primary Hero CTA Button */
.hero-cta-wrapper {
  margin-top: 8px;
}

.hero-contact-button {
  background-color: #171611;
  border: 1.4px solid var(--accent-gold-border);
  border-radius: 4px;
  padding: 5px 18px 5px 5px;
  display: inline-flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.5);
  transition: var(--transition-bounce);
}

.hero-contact-button:hover {
  transform: translateY(-2px);
  border-color: #facc15;
  box-shadow: 0 8px 24px rgba(250, 204, 21, 0.15);
  background-color: #1e1d17;
}

.blue-arrow-badge {
  width: 28px;
  height: 28px;
  background-color: var(--accent-blue-cta);
  border-radius: 3px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.3);
}

.cta-label-text {
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--text-cream);
}

/* Wavy Section Dividers */
.sketch-section-divider {
  width: 100%;
  max-width: 960px;
  margin: 30px auto;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.divider-arch-svg {
  width: 100%;
  height: 20px;
}

/* --- Generic Content Sections --- */
.content-section {
  padding: 60px 24px;
  position: relative;
}

.section-container {
  max-width: 1100px;
  margin: 0 auto;
}

.section-badge-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  margin-bottom: 40px;
  text-align: center;
}

.badge-tag-handwritten {
  font-family: var(--font-hand);
  font-size: 32px;
  font-weight: 700;
  color: #fef08a;
  letter-spacing: 0.02em;
}

.badge-sub-quote {
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--text-muted);
  letter-spacing: 0.05em;
}

/* --- ABOUT SECTION --- */
.about-grid {
  display: grid;
  grid-template-columns: 240px 1fr 240px;
  gap: 32px;
  align-items: center;
}

/* Polaroid Cards */
.polaroid-card {
  background-color: #fafaf9;
  padding: 12px 12px 20px 12px;
  border-radius: 2px;
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.6);
  position: relative;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.polaroid-tilt-left {
  transform: rotate(-4deg);
}

.polaroid-tilt-right {
  transform: rotate(4deg);
}

.polaroid-card:hover {
  transform: rotate(0deg) scale(1.05);
  box-shadow: 0 18px 45px rgba(0, 0, 0, 0.8);
  z-index: 10;
}

.polaroid-photo-frame {
  width: 100%;
  height: 200px;
  overflow: hidden;
  background-color: #27272a;
}

.polaroid-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.polaroid-caption {
  margin-top: 10px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 4px;
}

.caption-handwritten {
  font-family: var(--font-hand);
  font-size: 18px;
  font-weight: 700;
  color: #1c1917;
}

.caption-pin {
  font-size: 11px;
  font-family: var(--font-mono);
  color: #71717a;
}

/* Washi Tapes on Polaroids */
.washi-tape {
  position: absolute;
  width: 60px;
  height: 18px;
  background-color: rgba(251, 191, 36, 0.6);
  backdrop-filter: blur(2px);
  z-index: 5;
  box-shadow: 0 2px 6px rgba(0,0,0,0.15);
}

.tape-top-left { top: -8px; left: -10px; transform: rotate(-25deg); }
.tape-bottom-right { bottom: -8px; right: -10px; transform: rotate(15deg); }
.tape-top-right { top: -8px; right: -10px; transform: rotate(25deg); background-color: rgba(56, 189, 248, 0.5); }
.tape-bottom-left { bottom: -8px; left: -10px; transform: rotate(-15deg); background-color: rgba(244, 114, 182, 0.5); }

/* About Center Story */
.about-center-story {
  display: flex;
  flex-direction: column;
  gap: 20px;
  background: var(--bg-card);
  border: 1px solid rgba(255, 255, 255, 0.06);
  border-radius: 12px;
  padding: 28px;
}

.whats-up-pill {
  align-self: flex-start;
  background: rgba(244, 114, 182, 0.15);
  border: 1px solid var(--accent-pink);
  border-radius: 20px;
  padding: 4px 12px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.whats-up-tag {
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  color: var(--accent-pink);
  letter-spacing: 0.05em;
}

.about-bio-text {
  font-size: 15.5px;
  line-height: 1.65;
  color: #e4e4dc;
}

.skills-heading {
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--text-muted);
  margin-bottom: 10px;
}

.skill-tags-cloud {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.skill-pill {
  background: #24231b;
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: var(--text-cream);
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 600;
  padding: 6px 14px;
  border-radius: 20px;
  cursor: pointer;
  transition: var(--transition-bounce);
}

.skill-pill:hover {
  transform: translateY(-2px) scale(1.05);
  border-color: #ffffff;
}

.skill-pill.pill-gold:hover { background: #786018; color: #fff; }
.skill-pill.pill-cyan:hover { background: #0284c7; color: #fff; }
.skill-pill.pill-pink:hover { background: #db2777; color: #fff; }
.skill-pill.pill-emerald:hover { background: #059669; color: #fff; }
.skill-pill.pill-purple:hover { background: #7c3aed; color: #fff; }
.skill-pill.pill-orange:hover { background: #ea580c; color: #fff; }

/* Mini Audio Player Widget */
.music-player-widget {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #15140f;
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 8px;
  padding: 10px 16px;
  margin-top: 4px;
}

.player-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.vinyl-disc {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: radial-gradient(circle, #222 30%, #111 70%);
  border: 2px solid #333;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

.vinyl-disc.spinning {
  animation: spinVinyl 4s linear infinite;
}

@keyframes spinVinyl {
  100% { transform: rotate(360deg); }
}

.vinyl-center {
  width: 8px;
  height: 8px;
  background: var(--accent-pink);
  border-radius: 50%;
}

.player-info {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.now-playing-label {
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 700;
  color: var(--accent-green-pupil);
  letter-spacing: 0.08em;
}

.song-title {
  font-size: 12.5px;
  font-weight: 600;
  color: var(--text-cream);
}

.sound-wave-bars {
  display: flex;
  align-items: flex-end;
  gap: 3px;
  height: 18px;
}

.bar {
  width: 3px;
  background-color: var(--accent-green-eye);
  border-radius: 2px;
  animation: equalize 1.2s ease-in-out infinite alternate;
}

.bar-1 { height: 60%; animation-delay: 0.1s; }
.bar-2 { height: 100%; animation-delay: 0.3s; }
.bar-3 { height: 40%; animation-delay: 0.2s; }
.bar-4 { height: 85%; animation-delay: 0.4s; }
.bar-5 { height: 50%; animation-delay: 0.15s; }

@keyframes equalize {
  0% { transform: scaleY(0.3); }
  100% { transform: scaleY(1); }
}

/* --- CASE STUDIES SECTION --- */
.case-study-filters {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-bottom: 32px;
  flex-wrap: wrap;
}

.filter-pill {
  background: var(--bg-card);
  border: 1px solid rgba(255, 255, 255, 0.08);
  color: var(--text-muted);
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 600;
  padding: 8px 16px;
  border-radius: 20px;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.filter-pill:hover {
  color: var(--text-pure);
  border-color: rgba(255, 255, 255, 0.25);
}

.filter-pill.active {
  background: var(--accent-gold-nav);
  color: #fff;
  border-color: rgba(250, 204, 21, 0.3);
}

.projects-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 28px;
}

.project-card {
  background: var(--bg-card);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: var(--transition-bounce);
}

.project-card:hover {
  transform: translateY(-6px);
  border-color: rgba(255, 255, 255, 0.2);
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.6);
}

.project-card-banner {
  height: 180px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}

.banner-gradient-cyan { background: radial-gradient(circle at center, #0e374e, #091a24); }
.banner-gradient-gold { background: radial-gradient(circle at center, #423511, #1a1507); }
.banner-gradient-purple { background: radial-gradient(circle at center, #38194d, #190a24); }
.banner-gradient-emerald { background: radial-gradient(circle at center, #103b29, #081d14); }

.project-tag-sticker {
  position: absolute;
  top: 12px;
  left: 12px;
  background: rgba(0, 0, 0, 0.6);
  border: 1px solid rgba(255, 255, 255, 0.15);
  backdrop-filter: blur(6px);
  padding: 4px 10px;
  border-radius: 12px;
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: var(--text-cream);
}

/* Mockup UI Previews */
.project-mockup-preview {
  width: 80%;
  height: 75%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.mock-canvas {
  width: 100%;
  height: 100%;
  background: rgba(255, 255, 255, 0.05);
  border: 1px dashed rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  position: relative;
}

.mock-cursor {
  position: absolute;
  background: var(--accent-pink);
  color: #14130e;
  font-size: 9px;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 4px;
}

.cursor-1 { top: 20%; left: 25%; }
.cursor-2 { bottom: 25%; right: 30%; background: var(--accent-cyan-pill); }

.mock-node {
  position: absolute;
  background: #1e1d17;
  border: 1px solid rgba(255,255,255,0.2);
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 10px;
  color: #fff;
}

.node-a { top: 35%; left: 45%; }
.node-b { bottom: 20%; left: 20%; }

.mock-phone {
  width: 120px;
  height: 120px;
  background: #1e1d17;
  border: 2px solid #3f3f46;
  border-radius: 12px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.phone-balance {
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  color: #34d399;
}

.phone-chart {
  display: flex;
  align-items: flex-end;
  gap: 6px;
  height: 40px;
}

.chart-bar {
  flex: 1;
  background: #3f3f46;
  border-radius: 2px;
}

.chart-bar.h-40 { height: 40%; }
.chart-bar.h-65 { height: 65%; }
.chart-bar.h-85 { height: 85%; }
.chart-bar.h-60 { height: 60%; }
.chart-bar.active { background: #fbbf24; }

.mock-tokens-grid {
  display: grid;
  grid-template-columns: repeat(4, 28px);
  gap: 8px;
}

.token-swatch {
  height: 28px;
  border-radius: 6px;
}

.bg-p-1 { background: #a855f7; }
.bg-p-2 { background: #ec4899; }
.bg-p-3 { background: #3b82f6; }
.bg-p-4 { background: #10b981; }

.mock-copilot-box {
  background: #1e1d17;
  border: 1px solid #10b981;
  padding: 10px 14px;
  border-radius: 8px;
  font-size: 11px;
  color: #a7f3d0;
  display: flex;
  align-items: center;
  gap: 8px;
}

.copilot-pulse-dot {
  width: 8px;
  height: 8px;
  background: #10b981;
  border-radius: 50%;
  animation: pulseDot 1.5s infinite;
}

/* Project Info */
.project-info-body {
  padding: 24px;
  display: flex;
  flex-direction: column;
  flex: 1;
}

.project-meta-row {
  display: flex;
  justify-content: space-between;
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--text-muted);
  margin-bottom: 8px;
}

.project-title {
  font-size: 22px;
  font-weight: 700;
  color: var(--text-pure);
  margin-bottom: 10px;
}

.project-summary {
  font-size: 14px;
  line-height: 1.6;
  color: #c7c6bd;
  margin-bottom: 18px;
  flex: 1;
}

.project-tags-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 20px;
}

.tag-chip {
  background: #24231b;
  border: 1px solid rgba(255, 255, 255, 0.08);
  font-family: var(--font-mono);
  font-size: 10.5px;
  padding: 3px 8px;
  border-radius: 4px;
  color: #d1d0c5;
}

.view-project-btn {
  background: transparent;
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: var(--text-cream);
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 600;
  padding: 10px 16px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.view-project-btn:hover {
  background: #ffffff;
  color: #14130e;
  border-color: #ffffff;
}

.arrow-icon {
  font-size: 14px;
  transition: transform 0.2s ease;
}

.view-project-btn:hover .arrow-icon {
  transform: translateX(4px);
}

/* --- PLAYGROUND SECTION (Pixel Canvas) --- */
.playground-interactive-card {
  background: var(--bg-card);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 28px;
  max-width: 600px;
  margin: 0 auto;
}

.pixel-editor-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
  flex-wrap: wrap;
  gap: 12px;
}

.editor-title-wrap {
  display: flex;
  align-items: center;
  gap: 8px;
}

.pixel-icon { font-size: 20px; }

.pixel-title {
  font-family: var(--font-pixel);
  font-size: 12px;
  font-weight: 700;
  color: #e5e5dc;
  letter-spacing: 0.08em;
}

.color-palette-bar {
  display: flex;
  align-items: center;
  gap: 6px;
  background: #14130e;
  padding: 6px 10px;
  border-radius: 20px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.palette-swatch {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  border: 2px solid transparent;
  cursor: pointer;
  transition: transform 0.15s ease;
}

.palette-swatch:hover {
  transform: scale(1.2);
}

.palette-swatch.active {
  border-color: #ffffff;
  transform: scale(1.15);
  box-shadow: 0 0 8px rgba(255, 255, 255, 0.6);
}

.eraser-swatch {
  background: #2a2922 !important;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
}

.pixel-actions {
  display: flex;
  gap: 8px;
}

.pixel-btn {
  background: #27261e;
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: var(--text-cream);
  font-family: var(--font-mono);
  font-size: 11px;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.pixel-btn:hover {
  background: #38362b;
  border-color: #ffffff;
}

.pixel-btn-accent {
  background: var(--accent-pink);
  color: #14130e;
  font-weight: 700;
  border-color: var(--accent-pink);
}

.pixel-btn-accent:hover {
  background: #f472b6;
  filter: brightness(1.1);
}

.pixel-grid-wrapper {
  display: flex;
  justify-content: center;
  background: #12110c;
  border: 2px solid #2a2920;
  border-radius: 6px;
  padding: 16px;
  box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.8);
}

.pixel-grid {
  display: grid;
  grid-template-columns: repeat(16, 20px);
  grid-template-rows: repeat(16, 20px);
  gap: 1px;
  background-color: #1e1d17;
  user-select: none;
}

.pixel-cell {
  background-color: #161510;
  cursor: crosshair;
  transition: background-color 0.05s ease;
}

.pixel-cell:hover {
  filter: brightness(1.2);
}

.playground-footer-tips {
  margin-top: 16px;
  text-align: center;
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--text-muted);
}

/* --- FOOTER --- */
.site-footer {
  border-top: 1px solid rgba(255, 255, 255, 0.06);
  padding: 36px 24px;
  margin-top: 60px;
  background: #11100b;
}

.footer-container {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
}

.footer-left {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.footer-brand {
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 700;
  color: var(--text-cream);
  letter-spacing: 0.08em;
}

.footer-city {
  font-size: 13px;
  color: var(--text-muted);
}

.back-to-top-btn {
  background: transparent;
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: var(--text-muted);
  font-family: var(--font-mono);
  font-size: 11.5px;
  padding: 8px 16px;
  border-radius: 20px;
  display: flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.back-to-top-btn:hover {
  color: var(--text-pure);
  border-color: #ffffff;
  transform: translateY(-2px);
}

/* --- MODALS --- */
.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(10, 9, 6, 0.82);
  backdrop-filter: blur(10px);
  z-index: 200;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

.modal-backdrop.open {
  opacity: 1;
  pointer-events: auto;
}

.modal-card {
  background: #1a1913;
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 14px;
  width: 100%;
  max-width: 540px;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.8);
  transform: translateY(20px) scale(0.96);
  transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
  overflow: hidden;
}

.modal-backdrop.open .modal-card {
  transform: translateY(0) scale(1);
}

.modal-header {
  padding: 20px 24px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.modal-title-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
}

.modal-badge-dot {
  width: 10px;
  height: 10px;
  background: var(--accent-pink);
  border-radius: 50%;
}

.modal-title {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-pure);
}

.modal-close-btn {
  background: transparent;
  border: none;
  color: var(--text-muted);
  font-size: 18px;
  cursor: pointer;
  padding: 4px 8px;
  border-radius: 4px;
  transition: var(--transition-smooth);
}

.modal-close-btn:hover {
  color: var(--text-pure);
  background: rgba(255, 255, 255, 0.1);
}

.modal-body {
  padding: 24px;
}

.modal-desc {
  font-size: 14px;
  line-height: 1.6;
  color: #c7c6bd;
  margin-bottom: 20px;
}

/* Email Fast Copy Box */
.email-copy-box {
  background: #14130e;
  border: 1px solid var(--accent-gold-border);
  border-radius: 8px;
  padding: 12px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.email-details {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.email-label {
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 700;
  color: #facc15;
  letter-spacing: 0.1em;
}

.email-address {
  font-family: var(--font-mono);
  font-size: 13.5px;
  font-weight: 600;
  color: var(--text-pure);
}

.copy-email-btn {
  background: #25241c;
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: var(--text-cream);
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 600;
  padding: 6px 12px;
  border-radius: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.copy-email-btn:hover {
  background: #ffffff;
  color: #14130e;
}

/* Contact Form */
.contact-form {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-group label {
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 600;
  color: var(--text-muted);
}

.form-group input, .form-group textarea {
  background: #14130e;
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 6px;
  padding: 10px 14px;
  color: var(--text-pure);
  font-family: var(--font-sans);
  font-size: 13.5px;
  outline: none;
  transition: border-color 0.2s ease;
}

.form-group input:focus, .form-group textarea:focus {
  border-color: var(--accent-cyan-pill);
}

.submit-message-btn {
  background: var(--accent-blue-cta);
  border: none;
  border-radius: 6px;
  padding: 12px 20px;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.05em;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  cursor: pointer;
  margin-top: 6px;
  transition: var(--transition-smooth);
}

.submit-message-btn:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}

.form-success-message {
  display: none;
  background: rgba(16, 185, 129, 0.15);
  border: 1px solid var(--accent-green-eye);
  border-radius: 6px;
  padding: 14px;
  margin-top: 14px;
  color: #a7f3d0;
  font-family: var(--font-mono);
  font-size: 12px;
  text-align: center;
}

/* Case Study Modal */
.case-study-modal-card {
  max-width: 720px;
}

.case-study-badge {
  background: var(--accent-gold-nav);
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 4px;
}

/* Toast */
.toast-notification {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%) translateY(100px);
  background: #1f1e18;
  border: 1px solid var(--accent-green-eye);
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.7);
  padding: 12px 22px;
  border-radius: 30px;
  display: flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 12.5px;
  font-weight: 600;
  color: #a7f3d0;
  z-index: 300;
  transition: transform 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  pointer-events: none;
}

.toast-notification.show {
  transform: translateX(-50%) translateY(0);
}

/* Confetti Canvas */
.confetti-canvas {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  pointer-events: none;
  z-index: 250;
}

/* --- Responsive Breakpoints --- */
@media (max-width: 1024px) {
  .hero-headline { font-size: 38px; }
  .about-grid { grid-template-columns: 1fr; max-width: 580px; margin: 0 auto; }
  .polaroid-card { max-width: 320px; margin: 0 auto; }
  .floating-avatar { display: none; }
}

@media (max-width: 768px) {
  .header-container { padding: 12px 16px; }
  .nav-links { display: none; }
  .pixel-robin-letters { font-size: 54px; }
  .robin-frame-wrapper { width: 300px; height: 100px; }
  .hero-headline { font-size: 30px; }
  .projects-grid { grid-template-columns: 1fr; }
  .form-row { grid-template-columns: 1fr; }
}

@media (max-width: 480px) {
  .pixel-robin-letters { font-size: 42px; }
  .hero-headline { font-size: 24px; }
  .tape-product-designer, .tape-chicago { display: none; }
  .pixel-grid { grid-template-columns: repeat(16, 16px); grid-template-rows: repeat(16, 16px); }
}
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css_content)

print("Wrote style.css successfully")
