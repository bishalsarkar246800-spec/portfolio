with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Replace header and navbar styles
old_header_css = """/* --- Header & Top Navigation --- */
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
}"""

new_header_css = """/* --- Header & Top Navigation (Exact Match to media_1788201976574.png) --- */
.site-header {
  position: sticky;
  top: 0;
  left: 0;
  width: 100%;
  height: 52px;
  z-index: 100;
  background: #14130e;
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}

.header-container {
  max-width: 100%;
  width: 100%;
  height: 100%;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.header-left {
  height: 100%;
  display: flex;
  align-items: stretch;
  gap: 0;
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
  margin-right: 22px;
  align-self: center;
  transition: var(--transition-bounce);
}

.smiley-svg {
  width: 28px;
  height: 28px;
  display: block;
  filter: drop-shadow(0 2px 5px rgba(244, 114, 182, 0.3));
  transition: var(--transition-bounce);
}

.pink-smiley-badge:hover .smiley-svg {
  transform: scale(1.15) rotate(12deg);
}

/* Navigation Links — Full-Height Flush Tabs */
.nav-links {
  height: 100%;
  display: flex;
  align-items: stretch;
  gap: 0;
  margin: 0;
  padding: 0;
}

.nav-link {
  height: 100%;
  text-decoration: none;
  color: #d1d0c5;
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  padding: 0 18px;
  border-radius: 0 !important;
  border: none !important;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: background 0.15s ease, color 0.15s ease;
}

.nav-link:hover {
  color: #ffffff;
  background: rgba(255, 255, 255, 0.05);
}

/* Active tab: Full-height flush gold block matching reference screenshot */
.nav-link.active {
  background-color: #786018 !important;
  color: #ffffff !important;
  height: 100% !important;
  border: none !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  padding: 0 22px;
}"""

if old_header_css in css:
    css = css.replace(old_header_css, new_header_css)
    with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
        f.write(css)
    print("Updated navbar styles with exact string match")
else:
    print("Doing regex replacement for header styles...")
    import re
    css = re.sub(r'/\* --- Header & Top Navigation --- \*/.*?(?=\.nav-star)', new_header_css + "\n\n", css, flags=re.DOTALL)
    with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
        f.write(css)
    print("Updated navbar via regex")

