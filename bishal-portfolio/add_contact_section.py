import re

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

contact_section_html = """
    <!-- ============================================== -->
    <!-- CONTACT SECTION (2-Page Interactive Flow) -->
    <!-- Matches media_1788203389601.png & media_1788203443632.png -->
    <!-- ============================================== -->
    <section class="content-section contact-section" id="contact">
      
      <!-- ========================================== -->
      <!-- PAGE 1 / STATE 1: OVERVIEW (media_1788203389601.png) -->
      <!-- ========================================== -->
      <div class="contact-view-page active" id="contactPage1">
        
        <!-- Top Center Smiley Face Graphic -->
        <div class="contact-top-smiley-wrap">
          <div class="contact-big-smiley">
            <div class="big-smiley-inner">
              <span class="big-eye eye-l"></span>
              <span class="big-eye eye-r"></span>
              <span class="big-cheek cheek-l"></span>
              <span class="big-cheek cheek-r"></span>
              <div class="big-smile-curve"></div>
            </div>
          </div>
        </div>

        <!-- Center LET'S TALK Header with Crop Overlay -->
        <div class="lets-talk-header-container">
          <div class="lets-talk-crop-box-wrap">
            <div class="lets-talk-crop-overlay">
              <div class="crop-corner corner-top-left"></div>
              <div class="crop-corner corner-top-right"></div>
              <div class="crop-corner corner-bottom-left"></div>
              <div class="crop-corner corner-bottom-right"></div>
              <div class="washi-tape-cyan-corner"></div>
            </div>
            <h2 class="pixel-lets-talk">LET'S TALK</h2>
          </div>

          <p class="lets-talk-handwritten-sub">
            Got a project, a hard problem, or just want to say hi? Send it over. I read every message.
          </p>
        </div>

        <!-- Main Content Area with Bishal Sarkar Widget & Mustard CONTACT Card -->
        <div class="contact-stage-layout">
          
          <!-- Left Floating Message Widget: Bishal Sarkar -->
          <div class="floating-author-card" id="authorCardBishal">
            <div class="washi-tape-mustard-top"></div>
            <div class="author-card-header">
              <div class="author-avatar-circle">
                <img src="assets/avatar_profile.jpg" alt="Bishal Sarkar portrait" />
              </div>
              <div class="author-info">
                <span class="author-name">Bishal Sarkar</span>
              </div>
            </div>
            <p class="author-card-bio">
              Open to contract work, full-time roles, and interesting conversations about hard design & AI problems.
            </p>
            <div class="author-reaction-row">
              <button class="author-reaction-pill" id="authorReactionBtn">
                <span class="reaction-icon">⚡</span>
                <span class="reaction-count" id="reactionCount">1</span>
              </button>
            </div>
          </div>

          <!-- Center/Main Mustard CONTACT Card (Clickable to switch to Page 2) -->
          <div class="mustard-contact-banner" id="triggerContactPage2Btn" title="Click to open contact form">
            <div class="banner-washi-tape tape-tl"></div>
            <div class="banner-washi-tape tape-tr"></div>
            
            <div class="mustard-banner-inner">
              <span class="mustard-handwritten-title">let's make something together</span>
              <h3 class="mustard-pixel-contact">CONTACT</h3>
              <div class="mustard-drop-line-btn">
                <span>DROP A LINE ↗</span>
              </div>
            </div>
          </div>

        </div>

      </div>

      <!-- ========================================== -->
      <!-- PAGE 2 / STATE 2: INTERACTIVE FORM (media_1788203443632.png) -->
      <!-- ========================================== -->
      <div class="contact-view-page" id="contactPage2">
        
        <div class="contact-page2-composition">
          
          <!-- Left Polaroid (random shot) -->
          <div class="contact-polaroid polaroid-tilt-left">
            <div class="washi-tape-piece tape-tl"></div>
            <div class="washi-tape-piece tape-tr"></div>
            <div class="polaroid-inner-frame">
              <img src="assets/pg_gallery_silhouette.jpg" alt="Art gallery exhibition silhouette" class="polaroid-photo" />
            </div>
            <div class="polaroid-bottom-bar">
              <span class="polaroid-caption-desc">random shot</span>
            </div>
          </div>

          <!-- Center Active Form Area -->
          <div class="contact-form-center-container">
            
            <!-- Top "say hi" Script with Double Underline -->
            <div class="say-hi-header-wrap">
              <span class="say-hi-script">say hi</span>
              <div class="say-hi-underline">
                <svg width="45" height="8" viewBox="0 0 45 8" fill="none">
                  <path d="M2 3 Q 22 7 43 2" stroke="#e8e8df" stroke-width="1.8" stroke-linecap="round"/>
                  <path d="M5 6 Q 22 9 39 5" stroke="#e8e8df" stroke-width="1.2" stroke-linecap="round"/>
                </svg>
              </div>
            </div>

            <!-- Blue Handled Bounding Box with CONTACT -->
            <div class="blue-handled-contact-box">
              <div class="blue-handle handle-tl"></div>
              <div class="blue-handle handle-tr"></div>
              <div class="blue-handle handle-bl"></div>
              <div class="blue-handle handle-br"></div>
              <h2 class="pixel-contact-title">CONTACT</h2>
            </div>

            <!-- Mustard Form Card Container -->
            <div class="mustard-form-card">
              <div class="form-instructions-header">
                GOT A PROJECT, A HARD PROBLEM, OR JUST WANT TO SAY HI? SEND IT OVER. I READ EVERY MESSAGE.
              </div>

              <!-- Interactive 2-Step Form -->
              <form class="mustard-interactive-form" id="mustardContactForm">
                
                <!-- Step 1: Message -->
                <div class="form-step active-step" id="formStep1">
                  <textarea class="mustard-textarea" id="mustardMessageInput" rows="4" placeholder="Tell me a story, or a project idea..." required></textarea>
                  <div class="form-btn-row">
                    <button type="button" class="step-nav-btn next-step-btn" id="toStep2Btn">
                      <span>NEXT (1/2)</span>
                    </button>
                    <button type="button" class="back-to-p1-btn" id="backToPage1Btn">
                      <span>← Back</span>
                    </button>
                  </div>
                </div>

                <!-- Step 2: Name & Email -->
                <div class="form-step" id="formStep2">
                  <div class="step2-fields">
                    <input type="text" class="mustard-input" id="mustardNameInput" placeholder="Your Name" required />
                    <input type="email" class="mustard-input" id="mustardEmailInput" placeholder="Your Email Address" required />
                  </div>
                  <div class="form-btn-row">
                    <button type="submit" class="step-nav-btn submit-final-btn" id="submitMustardBtn">
                      <span>SEND MESSAGE (2/2) 🚀</span>
                    </button>
                    <button type="button" class="back-to-p1-btn" id="backToStep1Btn">
                      <span>← Back</span>
                    </button>
                  </div>
                </div>

              </form>

              <div class="form-submitted-banner" id="mustardFormSuccess">
                <span>🎉 Message received! Bishal will reply within 24 hours.</span>
              </div>
            </div>

            <!-- Bottom Note with Arrow & Clickable Email -->
            <div class="contact-email-note-wrap">
              <div class="hand-arrow-email-row">
                <span class="curved-arrow-icon">⤷</span>
                <span class="email-note-handwritten">Open to new work and good problems</span>
              </div>
              <button class="clickable-copy-email" id="copyContactEmailBtn" title="Click to copy email">
                <span>bishal.craft.design@gmail.com</span>
              </button>
            </div>

            <!-- 3 Rounded Social Buttons -->
            <div class="contact-social-pills-row">
              <a href="https://linkedin.com" target="_blank" rel="noreferrer" class="social-pill-btn">
                <span class="social-pill-icon">in</span>
                <span class="social-pill-text">LINKEDIN</span>
              </a>
              <a href="https://dribbble.com" target="_blank" rel="noreferrer" class="social-pill-btn">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"/><path d="M19.13 5.09C15.22 9.14 10 10.44 2.25 10.94"/><path d="M21.75 12.84c-6.62-1.41-12.14 1-16.38 6.32"/><path d="M8.5 2.5c3.27 4.14 5.3 9.4 6 15.5"/></svg>
                <span class="social-pill-text">DRIBBBLE</span>
              </a>
              <a href="https://instagram.com" target="_blank" rel="noreferrer" class="social-pill-btn">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>
                <span class="social-pill-text">INSTAGRAM</span>
              </a>
            </div>

          </div>

          <!-- Right Polaroid (what is this) -->
          <div class="contact-polaroid polaroid-tilt-right">
            <div class="washi-tape-piece tape-tl"></div>
            <div class="washi-tape-piece tape-tr"></div>
            <div class="polaroid-inner-frame">
              <img src="assets/pg_gadgets.jpg" alt="Minimal tech gadgets flatlay" class="polaroid-photo" />
            </div>
            <div class="polaroid-bottom-bar">
              <span class="polaroid-caption-desc">what is this</span>
            </div>
          </div>

        </div>

      </div>

    </section>
"""

# Insert before footer
html = html.replace("  <!-- ============================================== -->\n  <!-- FOOTER -->", contact_section_html + "\n  <!-- ============================================== -->\n  <!-- FOOTER -->")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Inserted new 2-page contact section into index.html")
