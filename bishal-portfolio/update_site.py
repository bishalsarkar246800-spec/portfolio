with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Replace avatar styles to perfectly fit the circle with ideal position and scale
old_avatar_css = """.avatar-border-ring {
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
}"""

new_avatar_css = """.avatar-border-ring {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  border: 4px solid var(--accent-terracotta);
  overflow: hidden;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.6);
  background-color: #0ea5e9;
  transition: var(--transition-bounce);
  display: flex;
  align-items: center;
  justify-content: center;
}

.floating-avatar:hover .avatar-border-ring {
  transform: scale(1.18);
  border-color: #f97316;
  box-shadow: 0 10px 30px rgba(249, 115, 22, 0.5);
}

.avatar-photo {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 20%;
  display: block;
  border-radius: 50%;
}"""

if old_avatar_css in css:
    css = css.replace(old_avatar_css, new_avatar_css)
    with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
        f.write(css)
    print("Updated style.css successfully")
else:
    print("Old CSS block not found verbatim, rewriting...")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# Update image paths and alt attributes
html = html.replace('src="assets/avatar_smiling.jpg" alt="Robin smiling outdoors"', 'src="assets/avatar_smiling.jpg" alt="Front-facing portrait in circle"')
html = html.replace('src="assets/avatar_profile.jpg" alt="Robin wearing yellow cap"', 'src="assets/avatar_profile.jpg" alt="Profile portrait looking right in circle"')
html = html.replace('Robin • 2024', 'Biswal • 2024')

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Updated index.html successfully")
