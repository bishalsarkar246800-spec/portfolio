import re

# ==============================================================================
# 1. UPDATE INDEX.HTML
# ==============================================================================
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# Update email
html = html.replace("bishal.craft.design@gmail.com", "krishsarkar246800@gmail.com")

# Update header socials: LinkedIn & GitHub (replacing Instagram)
old_header_socials = """        <div class="social-circles">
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
        </div>"""

new_header_socials = """        <div class="social-circles">
          <!-- LinkedIn -->
          <a href="https://www.linkedin.com/in/bishal18sarkar" target="_blank" rel="noreferrer" class="social-circle circle-linkedin" title="LinkedIn" aria-label="LinkedIn">
            <span class="social-text">in</span>
          </a>
          
          <!-- GitHub -->
          <a href="https://github.com/bishalsarkar246800-spec" target="_blank" rel="noreferrer" class="social-circle circle-github" title="GitHub" aria-label="GitHub">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
              <path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"/>
            </svg>
          </a>
        </div>"""

html = html.replace(old_header_socials, new_header_socials)

# Update contact section page 2 socials: LinkedIn & GitHub (replacing Instagram)
old_contact_socials = """            <!-- 3 Rounded Social Buttons -->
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
            </div>"""

new_contact_socials = """            <!-- 2 Rounded Social Buttons: LinkedIn & GitHub -->
            <div class="contact-social-pills-row">
              <a href="https://www.linkedin.com/in/bishal18sarkar" target="_blank" rel="noreferrer" class="social-pill-btn">
                <span class="social-pill-icon">in</span>
                <span class="social-pill-text">LINKEDIN</span>
              </a>
              <a href="https://github.com/bishalsarkar246800-spec" target="_blank" rel="noreferrer" class="social-pill-btn">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
                  <path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"/>
                </svg>
                <span class="social-pill-text">GITHUB</span>
              </a>
            </div>"""

html = html.replace(old_contact_socials, new_contact_socials)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Updated index.html links and email")

# ==============================================================================
# 2. UPDATE APP.JS
# ==============================================================================
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

js = js.replace("bishal.craft.design@gmail.com", "krishsarkar246800@gmail.com")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Updated app.js email strings")

# ==============================================================================
# 3. UPDATE STYLE.CSS FOR GITHUB SOCIAL CIRCLE
# ==============================================================================
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

if ".circle-github" not in css:
    github_circle_css = """
.circle-github {
  background-color: #24292f;
  color: #ffffff;
  border-color: rgba(255, 255, 255, 0.15);
}

.circle-github:hover {
  background-color: #0d1117;
  border-color: #ffffff;
  color: #ffffff;
  transform: translateY(-2px);
}
"""
    css += github_circle_css
    with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
        f.write(css)
    print("Added .circle-github styles to style.css")
