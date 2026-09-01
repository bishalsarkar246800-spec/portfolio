import re
import time

timestamp = int(time.time())

# 1. Update index.html cache-buster
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

html = re.sub(r'href="style\.css(\?v=[^"]*)?"', f'href="style.css?v={timestamp}"', html)
html = re.sub(r'src="app\.js(\?v=[^"]*)?"', f'src="app.js?v={timestamp}"', html)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print(f"Updated cache buster in index.html to v={timestamp}")

# 2. Update style.css to make crop box completely static like LET'S TALK
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Replace all .crop-selection-overlay definitions with completely static styling
static_crop_css = """.crop-selection-overlay {
  position: absolute;
  top: -12px;
  right: -14px;
  width: 52%;
  height: 150px;
  background-color: rgba(235, 233, 245, 0.94);
  z-index: 2;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
  border-radius: 1px;
  pointer-events: none !important;
  user-select: none;
  transform: none !important;
  transition: none !important;
}"""

# Remove any hover modification on crop-selection-overlay
css = re.sub(r'\.crop-selection-overlay\s*\{[^}]*\}', static_crop_css, css)
css = re.sub(r'\.robin-master-canvas-container:hover\s*\.crop-selection-overlay\s*\{[^}]*\}', '', css)
css = re.sub(r'\.robin-master-canvas-container\.hovered\s*\.crop-selection-overlay\s*\{[^}]*\}', '', css)
css = re.sub(r'\.robin-master-canvas-container:hover\s*\.sketch-rect-blue\s*\{[^}]*\}', '', css)
css = re.sub(r'\.robin-master-canvas-container\.hovered\s*\.sketch-rect-blue\s*\{[^}]*\}', '', css)
css = re.sub(r'\.robin-master-canvas-container:hover\s*\.tape-chicago\s*\{[^}]*\}', '', css)
css = re.sub(r'\.robin-master-canvas-container\.hovered\s*\.tape-chicago\s*\{[^}]*\}', '', css)
css = re.sub(r'\.robin-master-canvas-container:hover\s*\.tape-chicago-inner\s*\{[^}]*\}', '', css)
css = re.sub(r'\.robin-master-canvas-container\.hovered\s*\.tape-chicago-inner\s*\{[^}]*\}', '', css)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css)

print("Updated style.css: Hero crop box is now 100% fixed and static just like LET'S TALK")
