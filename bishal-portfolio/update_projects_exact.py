import re

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# Replace the case-studies section with the new chamfered showcase cards
old_cs_regex = r'<section class="content-section case-studies-section" id="case-studies">.*?</section>'

new_cs_html = """<section class="content-section case-studies-section" id="case-studies">
      <div class="projects-showcase-container">
        
        <!-- PROJECT 01: Email / Spam Classifier (Royal Blue Chamfered Banner) -->
        <article class="chamfer-project-card card-theme-blue" id="projectSpamClassifier">
          <!-- Top Chamfered Notch Tag -->
          <div class="chamfer-notch-tab">
            <span class="notch-diamond">◆</span>
            <span class="notch-label">PROJECT 01</span>
          </div>

          <div class="chamfer-card-inner">
            
            <!-- Left Info Column -->
            <div class="chamfer-info-col">
              <div class="project-date-dot-row">
                <span class="date-dot"></span>
                <span class="project-date-text">MAR 19, 2026</span>
              </div>

              <h2 class="chamfer-project-title">Email / Spam Classifier</h2>

              <p class="chamfer-project-desc">
                Machine learning NLP classification pipeline built to detect phishing, malicious payloads, and unsolicited spam with 99.2% accuracy in real-time.
              </p>

              <button class="chamfer-view-btn view-project-btn" data-project-id="spam_classifier">
                <span class="btn-text">VIEW PROJECT</span>
                <span class="btn-arrow">↗</span>
              </button>

              <!-- Bottom Angled Tag Chips -->
              <div class="chamfer-tags-row">
                <span class="chamfer-chip">MACHINE LEARNING</span>
                <span class="chamfer-chip">NLP & PYTHON</span>
                <span class="chamfer-chip">DATA SCIENCE</span>
              </div>
            </div>

            <!-- Right Framed Photo Column with Washi Tapes -->
            <div class="chamfer-media-col">
              <div class="chamfer-media-frame">
                <div class="media-tape tape-tl"></div>
                <div class="media-tape tape-tr"></div>
                <div class="media-tape tape-br"></div>
                <img src="assets/project_spam_classifier.jpg" alt="Email spam classifier mobile and web application" class="chamfer-media-img" />
              </div>
            </div>

          </div>
        </article>

        <!-- PROJECT 02: SoftwareForge (Dark Charcoal Chamfered Banner) -->
        <article class="chamfer-project-card card-theme-dark" id="projectSoftwareForge">
          <!-- Top Chamfered Notch Tag -->
          <div class="chamfer-notch-tab">
            <span class="notch-diamond">◆</span>
            <span class="notch-label">PROJECT 02</span>
          </div>

          <div class="chamfer-card-inner">
            
            <!-- Left Info Column -->
            <div class="chamfer-info-col">
              <div class="project-date-dot-row">
                <span class="date-dot"></span>
                <span class="project-date-text">MAR 2, 2026</span>
              </div>

              <h2 class="chamfer-project-title">SoftwareForge</h2>

              <p class="chamfer-project-desc">
                An intelligent collaborative developer toolkit and project infrastructure platform streamlining repo templates, automated testing, and team metrics.
              </p>

              <button class="chamfer-view-btn view-project-btn" data-project-id="software_forge">
                <span class="btn-text">VIEW PROJECT</span>
                <span class="btn-arrow">↗</span>
              </button>

              <!-- Bottom Angled Tag Chips -->
              <div class="chamfer-tags-row">
                <span class="chamfer-chip">DEVELOPER TOOL</span>
                <span class="chamfer-chip">FULL STACK</span>
                <span class="chamfer-chip">SYSTEM ARCHITECTURE</span>
              </div>
            </div>

            <!-- Right Framed Photo Column with Washi Tapes -->
            <div class="chamfer-media-col">
              <div class="chamfer-media-frame">
                <div class="media-tape tape-tl"></div>
                <div class="media-tape tape-tr"></div>
                <div class="media-tape tape-br"></div>
                <img src="assets/project_software_forge.jpg" alt="SoftwareForge platform UI on mobile and desktop" class="chamfer-media-img" />
              </div>
            </div>

          </div>
        </article>

      </div>
    </section>"""

html = re.sub(old_cs_regex, new_cs_html, html, flags=re.DOTALL)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Updated index.html case studies section with chamfered project cards")
