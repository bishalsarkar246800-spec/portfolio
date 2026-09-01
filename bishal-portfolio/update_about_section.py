import re

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# Replace the about-section HTML with the exact structure from media_1788201406240.png
old_about_regex = r'<section class="content-section about-section" id="about">.*?</section>'

new_about_html = """<section class="content-section about-section" id="about">
      <!-- Top Arched Sketch Divider -->
      <div class="about-top-arch">
        <svg class="arch-line-svg" viewBox="0 0 1200 35" fill="none">
          <path d="M 10 30 Q 600 4 1190 30" stroke="rgba(255, 255, 255, 0.22)" stroke-width="1.8" stroke-linecap="round"/>
        </svg>
      </div>

      <div class="about-stage-wrapper">
        
        <!-- Left Handwritten Label -->
        <div class="about-left-header">
          <span class="handwritten-about-tag">about me!</span>
        </div>

        <div class="about-composition-grid">
          
          <!-- Left Polaroid Card (User Portrait) -->
          <div class="about-polaroid polaroid-tilt-left" id="polaroidRobin">
            <div class="washi-tape-piece tape-tl"></div>
            <div class="washi-tape-piece tape-tr"></div>
            <div class="polaroid-inner-frame">
              <img src="assets/avatar_profile.jpg" alt="Biswal profile portrait" class="polaroid-photo" />
            </div>
            <div class="polaroid-bottom-bar">
              <span class="polaroid-caption-year">2026</span>
            </div>
          </div>

          <!-- Center Story & Badges -->
          <div class="about-center-dialogue">
            <!-- [what's up] Box -->
            <div class="whats-up-box" id="whatsUpBox">
              <span class="whats-up-title">what's up</span>
            </div>

            <!-- Handwritten Bio Text -->
            <p class="about-handwritten-bio">
              I'm a <strong>B.Tech CSE (Data Science & Machine Learning)</strong> student at <strong>LPU</strong>, currently in my second year. 
              ✨ I care about the small details, the edge cases everyone forgets, and building intelligent software that genuinely shapes the world and makes someone's day easier. 🎨
            </p>

            <!-- 4 Jagged Stamp Badges with Emoji Chips -->
            <div class="torn-badges-container">
              <!-- Row 1 -->
              <div class="torn-badge-row">
                <!-- Interaction Design -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-gold" data-skill="Interaction Design">
                    <span class="stamp-btn-text">Interaction Design</span>
                  </button>
                  <div class="stamp-icon-chip chip-gold">
                    <span class="chip-emoji">🎨</span>
                  </div>
                </div>

                <!-- Prototyping -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-emerald" data-skill="Prototyping">
                    <span class="stamp-btn-text">Prototyping</span>
                  </button>
                  <div class="stamp-icon-chip chip-emerald">
                    <span class="chip-emoji">🧩</span>
                  </div>
                </div>
              </div>

              <!-- Row 2 -->
              <div class="torn-badge-row">
                <!-- User Research -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-rose" data-skill="User Research">
                    <span class="stamp-btn-text">User Research</span>
                  </button>
                  <div class="stamp-icon-chip chip-rose">
                    <span class="chip-emoji">👀</span>
                  </div>
                </div>

                <!-- Motion Design -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-blue" data-skill="Motion Design">
                    <span class="stamp-btn-text">Motion Design</span>
                  </button>
                  <div class="stamp-icon-chip chip-blue">
                    <span class="chip-emoji">💡</span>
                  </div>
                </div>
              </div>
            </div>

          </div>

          <!-- Right Polaroid Card (Workspace Setup) -->
          <div class="about-polaroid polaroid-tilt-right" id="polaroidStudio">
            <div class="washi-tape-piece tape-tl"></div>
            <div class="washi-tape-piece tape-tr"></div>
            <div class="polaroid-inner-frame">
              <img src="assets/workspace_setup.jpg" alt="Developer workstation setup" class="polaroid-photo" />
            </div>
            <div class="polaroid-bottom-bar">
              <span class="polaroid-caption-desc">my workspace</span>
            </div>
          </div>

        </div>

      </div>
    </section>"""

html = re.sub(old_about_regex, new_about_html, html, flags=re.DOTALL)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Updated index.html about section")
