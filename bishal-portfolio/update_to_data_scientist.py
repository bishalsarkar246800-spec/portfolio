import re

# ==============================================================================
# 1. UPDATE INDEX.HTML
# ==============================================================================
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# Meta & Title
html = html.replace(
    "<title>Bishal — Product Designer & Developer</title>",
    "<title>Bishal — Data Scientist & ML Engineer</title>"
)
html = html.replace(
    '<meta name="description" content="I design software that gets out of your way. Product designer based in Chicago, IL." />',
    '<meta name="description" content="I build intelligent machine learning models and data systems that shape the world. Data Scientist & ML Engineer." />'
)

# Hero Sticker
html = html.replace(
    '<span class="tape-text-handwritten">Product Designer</span>',
    '<span class="tape-text-handwritten">Data Scientist</span>'
)

# Hero Headline
old_hero_headline = """          <h1 class="hero-headline">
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
          </h1>"""

new_hero_headline = """          <h1 class="hero-headline">
            <span class="headline-line-1">
              I build intelligent models that 
              <span class="badge-icon badge-green-eye" title="Machine Learning Accuracy">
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
              shape the world. 
              <span class="badge-icon badge-pink-flower" title="Data Science & AI Innovation">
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
          </h1>"""

html = html.replace(old_hero_headline, new_hero_headline)

# About Me Postage Stamp Badges
old_badges = """              <!-- Row 1 -->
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
              </div>"""

new_badges = """              <!-- Row 1 -->
              <div class="torn-badge-row">
                <!-- Machine Learning -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-gold" data-skill="Machine Learning">
                    <span class="stamp-btn-text">Machine Learning</span>
                  </button>
                  <div class="stamp-icon-chip chip-gold">
                    <span class="chip-emoji">🧠</span>
                  </div>
                </div>

                <!-- Deep Learning & NLP -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-emerald" data-skill="Deep Learning & NLP">
                    <span class="stamp-btn-text">Deep Learning & NLP</span>
                  </button>
                  <div class="stamp-icon-chip chip-emerald">
                    <span class="chip-emoji">🤖</span>
                  </div>
                </div>
              </div>

              <!-- Row 2 -->
              <div class="torn-badge-row">
                <!-- Data Analytics -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-rose" data-skill="Data Analytics">
                    <span class="stamp-btn-text">Data Analytics</span>
                  </button>
                  <div class="stamp-icon-chip chip-rose">
                    <span class="chip-emoji">📊</span>
                  </div>
                </div>

                <!-- AI Engineering -->
                <div class="stamp-pill-group">
                  <button class="torn-stamp-btn stamp-blue" data-skill="AI Engineering">
                    <span class="stamp-btn-text">AI Engineering</span>
                  </button>
                  <div class="stamp-icon-chip chip-blue">
                    <span class="chip-emoji">⚡</span>
                  </div>
                </div>
              </div>"""

html = html.replace(old_badges, new_badges)

# Contact section author card bio
html = html.replace(
    "Open to contract work, full-time roles, and interesting conversations about hard design & AI problems.",
    "B.Tech CSE (DS & ML) @ LPU. Open to Data Science internships, ML research roles, and AI engineering projects."
)

# Footer Brand & description
html = html.replace(
    '<span class="footer-brand">BISHAL • PRODUCT DESIGNER & DEVELOPER</span>',
    '<span class="footer-brand">BISHAL • DATA SCIENTIST & ML ENGINEER</span>'
)
html = html.replace(
    "I'm currently considering select full-time product design roles, design system advisory, and high-impact design projects.",
    "I'm currently considering select Data Science internships, ML engineering roles, and high-impact AI research projects."
)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Updated index.html to Data Scientist successfully")

# ==============================================================================
# 2. UPDATE APP.JS
# ==============================================================================
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

js = js.replace(
    "showToast('🎨 Product Designer & Design Technologist');",
    "showToast('📊 Data Scientist & ML Engineer');"
)
js = js.replace(
    "showToast('✨ Interaction Design: Crafting intuitive, frictionless digital experiences');",
    "showToast('🧠 Machine Learning: Building high-accuracy predictive & classification models');"
)
js = js.replace(
    "showToast('🧩 Prototyping: Rapid proof-of-concept models in Figma & Code');",
    "showToast('🤖 Deep Learning & NLP: Training transformer & neural sequence models');"
)
js = js.replace(
    "showToast('👀 User Research: Evidence-based usability studies & data analytics');",
    "showToast('📊 Data Analytics: Statistical analysis, EDA & visual insights');"
)
js = js.replace(
    "showToast('💡 Motion Design: Micro-interactions, kinetic curves & spatial UI');",
    "showToast('⚡ AI Engineering: Deploying scalable real-time ML inference APIs');"
)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Updated app.js toasts for Data Science skills")
