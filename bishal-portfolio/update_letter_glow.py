import time
timestamp = int(time.time())

# 1. Update index.html cache-buster
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

import re
html = re.sub(r'href="style\.css(\?v=[^"]*)?"', f'href="style.css?v={timestamp}"', html)
html = re.sub(r'src="app\.js(\?v=[^"]*)?"', f'src="app.js?v={timestamp}"', html)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

# 2. Update style.css for brilliant, even letter glow across BIS and HAL
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

old_pixel_css = """.pixel-robin-letters {
  position: relative;
  z-index: 4;
  font-family: var(--font-pixel);
  font-size: 72px;
  font-weight: 700;
  letter-spacing: 0.1em;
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
  color: #ffffff;
  text-shadow: 0 0 12px rgba(255, 255, 255, 0.4);
}"""

new_pixel_css = """.pixel-robin-letters {
  position: relative;
  z-index: 10;
  font-family: var(--font-pixel);
  font-size: 72px;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: #ecebe4;
  display: flex;
  align-items: center;
  justify-content: center;
  text-shadow: 3px 3px 0px #12110c;
  transform: translateY(-2px);
  user-select: none;
  pointer-events: auto;
}

.pixel-char {
  display: inline-block;
  cursor: pointer;
  pointer-events: auto;
  transition: color 0.15s ease, text-shadow 0.15s ease;
}

/* Brilliant, vivid glow when cursor hovers over any letter (BIS or HAL) */
.pixel-char:hover {
  color: #ffffff !important;
  text-shadow: 0 0 18px rgba(255, 255, 255, 0.95), 0 0 35px rgba(56, 189, 248, 0.85), 3px 3px 0px #12110c !important;
}

.robin-master-canvas-container:hover .pixel-robin-letters {
  color: #ffffff;
  text-shadow: 0 0 14px rgba(255, 255, 255, 0.6), 0 0 28px rgba(56, 189, 248, 0.4), 3px 3px 0px #12110c;
}"""

if old_pixel_css in css:
    css = css.replace(old_pixel_css, new_pixel_css)
else:
    css = re.sub(r'\.pixel-robin-letters\s*\{[^}]*\}.*?\.pixel-char:hover\s*\{[^}]*\}', new_pixel_css, css, flags=re.DOTALL)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css)

print("Updated style.css: letters now have high z-index and brilliant glow across BIS and HAL")
