import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Robin — Product Designer</title>
  <meta name="description" content="I design software that gets out of your way. Product designer based in Chicago, IL." />
  <link rel="stylesheet" href="style.css" />

  <!-- Google Fonts: Silkscreen (Pixel), Caveat (Handwritten), Plus Jakarta Sans (Headings), JetBrains Mono (Code/Tags) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;600;700&family=JetBrains+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,700&family=Silkscreen:wght@400;700&display=swap" rel="stylesheet">
</head>
<body class="site-body">

  <!-- Background subtle grain / dark mat texture -->
  <div class="bg-noise-overlay"></div>
  <div class="bg-ambient-glow"></div>

  <!-- Audio FX Toggle Button -->
  <button class="sound-toggle-btn" id="soundToggle" title="Toggle 8-bit Sound FX" aria-label="Toggle Sound">
    <span class="sound-icon" id="soundIcon">🔊</span>
    <span class="sound-label" id="soundLabel">FX ON</span>
  </button>

  <!-- Sticky / Fixed Top Navigation Bar -->
  <header class="site-header">
    <div class="header-container">
      
      <!-- Left: Pink Smiley & Navigation Tabs -->
      <div class="header-left">
        <!-- Pink Smiley Avatar Button (Interactive Confetti Easter Egg) -->
        <button class="pink-smiley-badge" id="smileyBtn" title="Click for happy confetti!" aria-label="Robin Logo">
          <svg class="smiley-svg" viewBox="0 0 36 36" fill="none">
            <circle cx="18" cy="18" r="18" fill="#f472b6"/>
            <!-- Eyes & smile -->
            <ellipse cx="12.5" cy="14" rx="2" ry="2.6" fill="#14130e"/>
            <ellipse cx="23.5" cy="14" rx="2" ry="2.6" fill="#14130e"/>
            <path d="M 11.5 21.5 C 13.5 26.5, 22.5 26.5, 24.5 21.5" stroke="#14130e" stroke-width="2.4" stroke-linecap="round" fill="none"/>
          </svg>
        </button>

        <!-- Navigation Tabs -->
        <nav class="nav-links" id="mainNav">
          <a href="#hero" class="nav-link active" data-section="hero">
            <span class="nav-star">★</span>
            <span class="nav-text">HOME</span>
          </a>
          <a href="#about" class="nav-link" data-section="about">
            <span class="nav-icon">👤</span>
            <span class="nav-text">ABOUT</span>
          </a>
          <a href="#case-studies" class="nav-link" data-section="case-studies">
            <span class="nav-icon">⊞</span>
            <span class="nav-text">CASE STUDY</span>
          </a>
          <a href="#playground" class="nav-link" data-section="playground">
            <span class="nav-icon">◆</span>
            <span class="nav-text">PLAYGROUND</span>
          </a>
        </nav>
      </div>

      <!-- Right: Social Circles & Contact Pill -->
      <div class="header-right">
        <div class="social-circles">
          <!-- LinkedIn -->
          <a href="https://linkedin.com" target="_blank" rel="noreferrer" class="social-circle circle-linkedin" title="LinkedIn" aria-label="LinkedIn">
            <span class="social-text">in</span>
          </a>
          
          <!-- Dribbble / Globe -->
          <a href="https://dribbble.com" target="_blank" rel="noreferrer" class="social-circle circle-dribbble" title="Dribbble" aria-label="Dribbble">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10"/>
              <path d="M19.13 5.09C15.22 9.14 10 10.44 2.25 10.94"/>
              <path d="M21.75 12.84c-6.62-1.41-12.14 1-16.38 6.32"/>
              <path d="M8.5 2.5c3.27 4.14 5.3 9.4 6 15.5"/>
            </svg>
          </a>

          <!-- Instagram -->
          <a href="https://instagram.com" target="_blank" rel="noreferrer" class="social-circle circle-instagram" title="Instagram" aria-label="Instagram">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="2" y="2" width="20" height="20" rx="5" ry="5"/>
              <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/>
              <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/>
            </svg>
          </a>
        </div>

        <!-- Contact Pill Button -->
        <button class="nav-contact-btn" id="navContactBtn" aria-label="Open Contact Modal">
          <span class="nav-heart">♡</span>
          <span class="nav-contact-text">CONTACT</span>
        </button>
      </div>

    </div>
  </header>

  <!-- Main Content Container -->
  <main class="site-main">

    <!-- ============================================== -->
    <!-- HERO SECTION (Exact Match with Reference Image) -->
    <!-- ============================================== -->
    <section class="hero-section" id="hero">
      <div class="hero-stage">

        <!-- Top Row: "my name is" + Wavy Underline & Upper Stickers -->
        <div class="hero-top-elements">
          
          <!-- Sticker 1: MADE THINGS (Draggable) -->
          <div class="sticker-pill sticker-made-things draggable-item" id="stickerMadeThings" title="Drag me!">
            <span class="sticker-text">MADE THINGS</span>
          </div>

          <!-- "my name is" handwritten script -->
          <div class="name-intro-wrap">
            <span class="handwritten-intro">my name is</span>
            <div class="squiggle-underline">
              <svg width="72" height="10" viewBox="0 0 72 10" fill="none">
                <path d="M2 3.5 Q 36 7.5 70 2.5" stroke="#e8e8df" stroke-width="2" stroke-linecap="round"/>
                <path d="M6 7.5 Q 36 10 66 6.5" stroke="#e8e8df" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
            </div>
          </div>

          <!-- Sticker 2: SWEAT THE DETAILS (Draggable) -->
          <div class="sticker-pill sticker-sweat-details draggable-item" id="stickerSweatDetails" title="Drag me!">
            <span class="sticker-text">SWEAT THE DETAILS</span>
          </div>

        </div>

        <!-- Center Master Pixel Artwork: ROBIN with Organic Hand-Drawn Sketches & Crop Box -->
        <div class="robin-master-canvas-container">
          
          <!-- Sticker 3: Product Designer with Curved Hand-Drawn Arrow (Draggable) -->
          <div class="sticker-tape-wrap tape-product-designer draggable-item" id="stickerProductDesigner" title="Drag me!">
            <div class="tape-product-designer-inner">
              <span class="tape-text-handwritten">Product Designer</span>
            </div>
            <!-- Organic Hand-Drawn Curved Arrow pointing up and right -->
            <svg class="hand-arrow arrow-to-box" width="40" height="32" viewBox="0 0 40 32" fill="none">
              <path d="M 4 28 C 12 18, 24 10, 34 5" stroke="#dedecf" stroke-width="1.8" stroke-linecap="round"/>
              <path d="M 24 4 L 35 4.5 L 34 15" stroke="#dedecf" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>

          <!-- The ROBIN Pixel & Crop Composition -->
          <div class="robin-frame-wrapper" id="robinFrame">
            
            <!-- Red Sketched Organic Bounding Box around ROBIN -->
            <svg class="sketch-rect-red" viewBox="0 0 380 130" preserveAspectRatio="none">
              <path d="M 12 8 Q 190 2 368 7 Q 374 65 368 122 Q 190 127 10 123 Q 4 65 12 8 Z" fill="none" stroke="#ef4444" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>

            <!-- Light Cyan/Blue Sketched Organic Bounding Box around BIN -->
            <svg class="sketch-rect-blue" viewBox="0 0 200 130" preserveAspectRatio="none">
              <path d="M 8 7 Q 100 3 192 8 Q 196 65 192 122 Q 100 126 8 123 Q 4 65 8 7 Z" fill="none" stroke="#38bdf8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>

            <!-- Translucent Crop Selection Box with 4 Dark L-Corner Handles -->
            <div class="crop-selection-overlay" id="cropBox">
              <div class="crop-corner corner-top-left"></div>
              <div class="crop-corner corner-top-right"></div>
              <div class="crop-corner corner-bottom-left"></div>
              <div class="crop-corner corner-bottom-right"></div>
            </div>

            <!-- Big 8-Bit Pixel Typography "ROBIN" -->
            <div class="pixel-robin-letters" aria-label="ROBIN">
              <span class="pixel-char">R</span>
              <span class="pixel-char">O</span>
              <span class="pixel-char">B</span>
              <span class="pixel-char">I</span>
              <span class="pixel-char">N</span>
            </div>

          </div>

          <!-- Sticker 4: Chicago, IL with Curved Hand-Drawn Arrow (Draggable) -->
          <div class="sticker-tape-wrap tape-chicago draggable-item" id="stickerChicago" title="Drag me!">
            <svg class="hand-arrow arrow-to-crop" width="38" height="30" viewBox="0 0 38 30" fill="none">
              <path d="M 34 26 C 26 16, 16 10, 6 4" stroke="#dedecf" stroke-width="1.8" stroke-linecap="round"/>
              <path d="M 16 3 L 5 4 L 8 15" stroke="#dedecf" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <div class="tape-chicago-inner">
              <span class="tape-text-handwritten">Chicago, IL</span>
            </div>
          </div>

        </div>

        <!-- Live Status Row -->
        <div class="status-indicator-row">
          <span class="status-blue-dot"></span>
          <span class="status-text-uppercase">OPEN TO NEW WORK AND GOOD PROBLEMS</span>
        </div>

        <!-- Left & Right Floating Circular Avatars with Terracotta Borders -->
        <div class="floating-avatar avatar-orbit-left" id="avatarLeft" title="Robin — smiling outdoors">
          <div class="avatar-border-ring">
            <img src="assets/avatar_smiling.jpg" alt="Robin smiling outdoors" class="avatar-photo" />
          </div>
        </div>

        <div class="floating-avatar avatar-orbit-right" id="avatarRight" title="Robin — yellow cap profile">
          <div class="avatar-border-ring">
            <img src="assets/avatar_profile.jpg" alt="Robin wearing yellow cap" class="avatar-photo" />
          </div>
        </div>

        <!-- Main Headline -->
        <div class="main-headline-container">
          <h1 class="hero-headline">
            <span class="headline-line-1">
              I design software that 
              <span class="badge-icon badge-green-eye" title="Sharp focus">
                <svg width="34" height="34" viewBox="0 0 36 36" fill="none">
                  <circle cx="18" cy="18" r="17" fill="#10b981"/>
                  <circle cx="18" cy="18" r="11" fill="#14130e"/>
                  <circle cx="18" cy="18" r="5.5" fill="#34d399"/>
                  <circle cx="16.5" cy="16" r="1.8" fill="#ffffff"/>
                </svg>
              </span>
            </span>
            <br />
            <span class="headline-line-2">
              gets out of your way. 
              <span class="badge-icon badge-pink-flower" title="Delightful blooming details">
                <svg width="34" height="34" viewBox="0 0 36 36" fill="none">
                  <g fill="#f472b6">
                    <circle cx="18" cy="8" r="5.5"/>
                    <circle cx="25.5" cy="11.5" r="5.5"/>
                    <circle cx="28" cy="18" r="5.5"/>
                    <circle cx="25.5" cy="24.5" r="5.5"/>
                    <circle cx="18" cy="28" r="5.5"/>
                    <circle cx="10.5" cy="24.5" r="5.5"/>
                    <circle cx="8" cy="18" r="5.5"/>
                    <circle cx="10.5" cy="11.5" r="5.5"/>
                    <circle cx="18" cy="18" r="5.8" fill="#fbbf24"/>
                  </g>
                </svg>
              </span>
            </span>
          </h1>
        </div>

        <!-- Primary Hero CTA Button -->
        <div class="hero-cta-wrapper">
          <button class="hero-contact-button" id="heroCtaBtn">
            <span class="blue-arrow-badge">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                <line x1="7" y1="17" x2="17" y2="7"/>
                <polyline points="7 7 17 7 17 17"/>
              </svg>
            </span>
            <span class="cta-label-text">CONTACT ME</span>
          </button>
        </div>

      </div>
    </section>

    <!-- Hand-Drawn Wavy Section Divider -->
    <div class="sketch-section-divider">
      <svg class="divider-arch-svg" viewBox="0 0 1000 30" fill="none">
        <path d="M 20 22 Q 500 4 980 22" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.8" stroke-linecap="round"/>
      </svg>
    </div>

    <!-- ============================================== -->
    <!-- ABOUT SECTION (Interactive Scrapbook & Polaroids) -->
    <!-- ============================================== -->
    <section class="content-section about-section" id="about">
      <div class="section-container">
        
        <div class="section-badge-header">
          <span class="badge-tag-handwritten">about me!</span>
          <span class="badge-sub-quote">"Sweating details so you don't have to"</span>
        </div>

        <div class="about-grid">
          
          <!-- Left Polaroid Card (Robin) -->
          <div class="polaroid-card polaroid-tilt-left" id="polaroidRobin">
            <div class="washi-tape tape-top-left"></div>
            <div class="washi-tape tape-bottom-right"></div>
            <div class="polaroid-photo-frame">
              <img src="assets/avatar_smiling.jpg" alt="Robin portrait" class="polaroid-img" />
            </div>
            <div class="polaroid-caption">
              <span class="caption-handwritten">Robin • 2024</span>
              <span class="caption-pin">📍 Chi-Town</span>
            </div>
          </div>

          <!-- Center Story & Skills -->
          <div class="about-center-story">
            <div class="whats-up-pill">
              <span class="whats-up-tag">what's up</span>
              <span class="whats-up-sparkle">✨</span>
            </div>

            <p class="about-bio-text">
              I'm a <strong>Product Designer</strong> & design technologist who gets a little too excited about making complicated workflows feel radically simple. 
              I obsess over the edge cases others skip, craft tight micro-interactions, and bridge the gap between Figma precision and production code.
            </p>

            <div class="skills-showcase">
              <h3 class="skills-heading">MY TOOLBOX & SUPERPOWERS</h3>
              <div class="skill-tags-cloud">
                <button class="skill-pill pill-gold" data-sound="blip">
                  <span>Product Design</span>
                </button>
                <button class="skill-pill pill-cyan" data-sound="blip">
                  <span>Interaction Design</span>
                </button>
                <button class="skill-pill pill-pink" data-sound="blip">
                  <span>Design Systems</span>
                </button>
                <button class="skill-pill pill-emerald" data-sound="blip">
                  <span>Rapid Prototyping</span>
                </button>
                <button class="skill-pill pill-purple" data-sound="blip">
                  <span>Figma Tokens & UI Code</span>
                </button>
                <button class="skill-pill pill-orange" data-sound="blip">
                  <span>Micro-Animations</span>
                </button>
              </div>
            </div>

            <!-- Mini Interactive Audio Player Widget -->
            <div class="music-player-widget">
              <div class="player-left">
                <div class="vinyl-disc spinning" id="vinylDisc">
                  <div class="vinyl-center"></div>
                </div>
                <div class="player-info">
                  <span class="now-playing-label">CURRENTLY ON REPEAT</span>
                  <span class="song-title">Tycho — Epoch (Studio Session)</span>
                </div>
              </div>
              <div class="sound-wave-bars">
                <span class="bar bar-1"></span>
                <span class="bar bar-2"></span>
                <span class="bar bar-3"></span>
                <span class="bar bar-4"></span>
                <span class="bar bar-5"></span>
              </div>
            </div>

          </div>

          <!-- Right Polaroid Card (Workspace) -->
          <div class="polaroid-card polaroid-tilt-right" id="polaroidStudio">
            <div class="washi-tape tape-top-right"></div>
            <div class="washi-tape tape-bottom-left"></div>
            <div class="polaroid-photo-frame">
              <img src="assets/avatar_profile.jpg" alt="Robin in studio workspace" class="polaroid-img" />
            </div>
            <div class="polaroid-caption">
              <span class="caption-handwritten">Field notes & ideas</span>
              <span class="caption-pin">☕ × 💡</span>
            </div>
          </div>

        </div>

      </div>
    </section>

    <!-- Hand-Drawn Wavy Section Divider -->
    <div class="sketch-section-divider">
      <svg class="divider-arch-svg" viewBox="0 0 1000 30" fill="none">
        <path d="M 20 22 Q 500 4 980 22" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.8" stroke-linecap="round"/>
      </svg>
    </div>

    <!-- ============================================== -->
    <!-- CASE STUDIES SECTION -->
    <!-- ============================================== -->
    <section class="content-section case-studies-section" id="case-studies">
      <div class="section-container">
        
        <div class="section-badge-header">
          <span class="badge-tag-handwritten">featured work!</span>
          <span class="badge-sub-quote">"Crafted with care, engineered for impact"</span>
        </div>

        <!-- Case Study Filter Tabs -->
        <div class="case-study-filters">
          <button class="filter-pill active" data-filter="all">All Projects</button>
          <button class="filter-pill" data-filter="product">Product Design</button>
          <button class="filter-pill" data-filter="systems">Design Systems</button>
          <button class="filter-pill" data-filter="mobile">Mobile & AI</button>
        </div>

        <!-- Projects Grid -->
        <div class="projects-grid">
          
          <!-- Card 1: LoomFlow -->
          <div class="project-card" data-category="product" data-project="loomflow">
            <div class="project-card-banner banner-gradient-cyan">
              <span class="project-tag-sticker">FEATURED • 2024</span>
              <div class="project-mockup-preview">
                <div class="mock-canvas">
                  <div class="mock-cursor cursor-1"><span>Robin</span></div>
                  <div class="mock-cursor cursor-2"><span>Sarah</span></div>
                  <div class="mock-node node-a">Canvas Layer</div>
                  <div class="mock-node node-b">State Sync</div>
                </div>
              </div>
            </div>
            <div class="project-info-body">
              <div class="project-meta-row">
                <span class="project-category">CANVAS COLLABORATION</span>
                <span class="project-year">2024</span>
              </div>
              <h3 class="project-title">LoomFlow Studio</h3>
              <p class="project-summary">
                An infinite canvas interface designed for real-time multiplayer diagramming, spatial note-taking, and frictionless engineering handoffs.
              </p>
              <div class="project-tags-list">
                <span class="tag-chip">Spatial UI</span>
                <span class="tag-chip">Multiplayer WebSockets</span>
                <span class="tag-chip">Design System</span>
              </div>
              <button class="view-project-btn" data-project-id="loomflow">
                <span>View Case Study</span>
                <span class="arrow-icon">→</span>
              </button>
            </div>
          </div>

          <!-- Card 2: Zenith Pay -->
          <div class="project-card" data-category="mobile" data-project="zenith">
            <div class="project-card-banner banner-gradient-gold">
              <span class="project-tag-sticker">FINTECH • MOBILE</span>
              <div class="project-mockup-preview">
                <div class="mock-phone">
                  <div class="phone-notch"></div>
                  <div class="phone-screen-content">
                    <div class="phone-balance">$14,892.40</div>
                    <div class="phone-chart">
                      <div class="chart-bar h-40"></div>
                      <div class="chart-bar h-65"></div>
                      <div class="chart-bar h-85 active"></div>
                      <div class="chart-bar h-60"></div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
            <div class="project-info-body">
              <div class="project-meta-row">
                <span class="project-category">FINTECH & PAYMENTS</span>
                <span class="project-year">2023 - 2024</span>
              </div>
              <h3 class="project-title">Zenith Financial</h3>
              <p class="project-summary">
                Redesigning cross-border payouts and split-settlement for international creators, cutting transaction completion time by 42%.
              </p>
              <div class="project-tags-list">
                <span class="tag-chip">iOS / Android</span>
                <span class="tag-chip">Complex Data</span>
                <span class="tag-chip">User Research</span>
              </div>
              <button class="view-project-btn" data-project-id="zenith">
                <span>View Case Study</span>
                <span class="arrow-icon">→</span>
              </button>
            </div>
          </div>

          <!-- Card 3: Hyperion Design Tokens -->
          <div class="project-card" data-category="systems" data-project="hyperion">
            <div class="project-card-banner banner-gradient-purple">
              <span class="project-tag-sticker">SYSTEMS ARCHITECTURE</span>
              <div class="project-mockup-preview">
                <div class="mock-tokens-grid">
                  <span class="token-swatch bg-p-1"></span>
                  <span class="token-swatch bg-p-2"></span>
                  <span class="token-swatch bg-p-3"></span>
                  <span class="token-swatch bg-p-4"></span>
                </div>
              </div>
            </div>
            <div class="project-info-body">
              <div class="project-meta-row">
                <span class="project-category">DESIGN INFRASTRUCTURE</span>
                <span class="project-year">2023</span>
              </div>
              <h3 class="project-title">Hyperion Token Engine</h3>
              <p class="project-summary">
                Unified design token pipeline connecting Figma Variables to multi-brand React and Flutter apps with automatic regression checking.
              </p>
              <div class="project-tags-list">
                <span class="tag-chip">Figma API</span>
                <span class="tag-chip">Design Tokens</span>
                <span class="tag-chip">TypeScript</span>
              </div>
              <button class="view-project-btn" data-project-id="hyperion">
                <span>View Case Study</span>
                <span class="arrow-icon">→</span>
              </button>
            </div>
          </div>

          <!-- Card 4: Pulse AI Copilot -->
          <div class="project-card" data-category="product" data-project="pulse">
            <div class="project-card-banner banner-gradient-emerald">
              <span class="project-tag-sticker">AI INTERACTION</span>
              <div class="project-mockup-preview">
                <div class="mock-copilot-box">
                  <div class="copilot-prompt">✨ Generating interaction states...</div>
                  <div class="copilot-pulse-dot"></div>
                </div>
              </div>
            </div>
            <div class="project-info-body">
              <div class="project-meta-row">
                <span class="project-category">AI WORKFLOWS</span>
                <span class="project-year">2024</span>
              </div>
              <h3 class="project-title">Pulse AI Copilot</h3>
              <p class="project-summary">
                An ambient design assistant embedded in high-velocity IDEs, anticipating developer intent without cluttering viewport real estate.
              </p>
              <div class="project-tags-list">
                <span class="tag-chip">Ambient UI</span>
                <span class="tag-chip">Prompt Engineering</span>
                <span class="tag-chip">Prototyping</span>
              </div>
              <button class="view-project-btn" data-project-id="pulse">
                <span>View Case Study</span>
                <span class="arrow-icon">→</span>
              </button>
            </div>
          </div>

        </div>

      </div>
    </section>

    <!-- Hand-Drawn Wavy Section Divider -->
    <div class="sketch-section-divider">
      <svg class="divider-arch-svg" viewBox="0 0 1000 30" fill="none">
        <path d="M 20 22 Q 500 4 980 22" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.8" stroke-linecap="round"/>
      </svg>
    </div>

    <!-- ============================================== -->
    <!-- PLAYGROUND SECTION (Interactive Pixel Art Studio) -->
    <!-- ============================================== -->
    <section class="content-section playground-section" id="playground">
      <div class="section-container">
        
        <div class="section-badge-header">
          <span class="badge-tag-handwritten">creative playground!</span>
          <span class="badge-sub-quote">"Draw your own 8-bit icon below"</span>
        </div>

        <div class="playground-interactive-card">
          <div class="pixel-editor-header">
            <div class="editor-title-wrap">
              <span class="pixel-icon">👾</span>
              <span class="pixel-title">8-BIT PIXEL CANVAS</span>
            </div>
            <div class="color-palette-bar" id="pixelPalette">
              <button class="palette-swatch active" data-color="#f472b6" style="background: #f472b6;" title="Pink"></button>
              <button class="palette-swatch" data-color="#10b981" style="background: #10b981;" title="Emerald"></button>
              <button class="palette-swatch" data-color="#38bdf8" style="background: #38bdf8;" title="Cyan"></button>
              <button class="palette-swatch" data-color="#fbbf24" style="background: #fbbf24;" title="Gold"></button>
              <button class="palette-swatch" data-color="#ef4444" style="background: #ef4444;" title="Red"></button>
              <button class="palette-swatch" data-color="#ffffff" style="background: #ffffff;" title="White"></button>
              <button class="palette-swatch eraser-swatch" data-color="transparent" title="Eraser">🧹</button>
            </div>
            <div class="pixel-actions">
              <button class="pixel-btn" id="clearPixelGrid">Clear</button>
              <button class="pixel-btn pixel-btn-accent" id="stampSmiley">Stamp Smiley</button>
            </div>
          </div>

          <!-- Canvas Grid (16x16 interactive grid) -->
          <div class="pixel-grid-wrapper">
            <div class="pixel-grid" id="pixelGrid"></div>
          </div>

          <div class="playground-footer-tips">
            <span>💡 Click or drag across cells to draw. Try stamping Robin's pink smiley!</span>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- ============================================== -->
  <!-- FOOTER -->
  <!-- ============================================== -->
  <footer class="site-footer">
    <div class="footer-container">
      <div class="footer-left">
        <span class="footer-brand">ROBIN • PRODUCT DESIGNER</span>
        <span class="footer-city">Chicago, Illinois • Remote Worldwide</span>
      </div>
      <div class="footer-right">
        <button class="back-to-top-btn" id="backToTopBtn">
          <span>Back to Top</span>
          <span class="arrow-up">↑</span>
        </button>
      </div>
    </div>
  </footer>

  <!-- ============================================== -->
  <!-- INTERACTIVE CONTACT MODAL -->
  <!-- ============================================== -->
  <div class="modal-backdrop" id="contactModal" aria-hidden="true">
    <div class="modal-card">
      <div class="modal-header">
        <div class="modal-title-wrap">
          <span class="modal-badge-dot"></span>
          <h2 class="modal-title">Let's build something memorable</h2>
        </div>
        <button class="modal-close-btn" id="closeModalBtn" aria-label="Close modal">✕</button>
      </div>

      <div class="modal-body">
        <p class="modal-desc">
          I'm currently considering select full-time product design roles, design system advisory, and high-impact design projects.
        </p>

        <!-- Direct Email Fast-Copy Box -->
        <div class="email-copy-box">
          <div class="email-details">
            <span class="email-label">DIRECT INBOX</span>
            <span class="email-address" id="emailAddressText">robin.craft.design@gmail.com</span>
          </div>
          <button class="copy-email-btn" id="copyEmailBtn">
            <span class="copy-text" id="copyBtnText">Copy Email</span>
            <span class="copy-icon">📋</span>
          </button>
        </div>

        <!-- Quick Form -->
        <form class="contact-form" id="contactForm">
          <div class="form-row">
            <div class="form-group">
              <label for="senderName">Your Name</label>
              <input type="text" id="senderName" placeholder="e.g. Alex Miller" required />
            </div>
            <div class="form-group">
              <label for="senderEmail">Email Address</label>
              <input type="email" id="senderEmail" placeholder="alex@company.com" required />
            </div>
          </div>

          <div class="form-group">
            <label for="senderMessage">Project Details or Note</label>
            <textarea id="senderMessage" rows="4" placeholder="Tell me about what you're creating or the problem you're tackling..." required></textarea>
          </div>

          <button type="submit" class="submit-message-btn" id="submitFormBtn">
            <span>Send Message</span>
            <span class="send-icon">🚀</span>
          </button>
        </form>

        <div class="form-success-message" id="formSuccessMessage">
          <span>🎉 Message sent! Robin will get back to you within 24 hours.</span>
        </div>
      </div>
    </div>
  </div>

  <!-- ============================================== -->
  <!-- PROJECT CASE STUDY MODAL -->
  <!-- ============================================== -->
  <div class="modal-backdrop" id="caseStudyModal" aria-hidden="true">
    <div class="modal-card case-study-modal-card">
      <div class="modal-header">
        <div class="modal-title-wrap">
          <span class="case-study-badge" id="modalProjectTag">CASE STUDY</span>
          <h2 class="modal-title" id="modalProjectTitle">Project Title</h2>
        </div>
        <button class="modal-close-btn" id="closeCaseModalBtn" aria-label="Close modal">✕</button>
      </div>
      <div class="modal-body case-study-modal-body" id="modalProjectBody">
        <!-- Content populated via app.js -->
      </div>
    </div>
  </div>

  <!-- Toast Notification -->
  <div class="toast-notification" id="toast">
    <span class="toast-icon">✨</span>
    <span class="toast-message" id="toastMessage">Email copied to clipboard!</span>
  </div>

  <!-- Confetti Canvas Container -->
  <canvas class="confetti-canvas" id="confettiCanvas"></canvas>

  <script src="app.js"></script>
</body>
</html>
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html_content)

print("Wrote index.html successfully")
