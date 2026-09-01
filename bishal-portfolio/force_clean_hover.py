import time
timestamp = int(time.time())

# 1. Update index.html with cache-buster
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

import re
html = re.sub(r'href="style\.css(\?v=[^"]*)?"', f'href="style.css?v={timestamp}"', html)
html = re.sub(r'src="app\.js(\?v=[^"]*)?"', f'src="app.js?v={timestamp}"', html)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print(f"Added cache buster v={timestamp} to index.html")

# 2. Update style.css to remove all jittery pixel-char transforms
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Make pixel-char hover purely a smooth color glow without position shift
old_char_hover = """.pixel-char:hover {
  transform: translateY(-4px) scale(1.08);
  color: #ffffff;
}"""

new_char_hover = """.pixel-char:hover {
  color: #ffffff;
  text-shadow: 0 0 12px rgba(255, 255, 255, 0.4);
}"""

if old_char_hover in css:
    css = css.replace(old_char_hover, new_char_hover)
else:
    css = re.sub(r'\.pixel-char:hover\s*\{[^}]*\}', new_char_hover, css)

# Make crop overlay strictly non-interactive and static
css = re.sub(
    r'\.crop-selection-overlay\s*\{[^}]*\}',
    """.crop-selection-overlay {
  position: absolute;
  top: -12px;
  right: -14px;
  width: 55%;
  height: 150px;
  background-color: rgba(235, 233, 245, 0.94);
  z-index: 2;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
  border-radius: 1px;
  pointer-events: none !important;
  user-select: none;
}""",
    css
)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css)

print("Updated style.css with static, glitch-free typography")
