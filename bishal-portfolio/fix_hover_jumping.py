# 1. Update style.css
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Replace the aggressive 160px jumping animation with stable, glitch-free hover styles
old_hover_rules = """.robin-master-canvas-container:hover .sketch-rect-blue,
.robin-master-canvas-container.hovered .sketch-rect-blue {
  opacity: 0;
  transform: scale(0.95);
  pointer-events: none;
}

/* Crop Selection Overlay slides down-right to reveal ROBIN */
.crop-selection-overlay {
  transition: transform 0.5s cubic-bezier(0.34, 1.56, 0.64, 1), width 0.4s ease, height 0.4s ease, box-shadow 0.4s ease;
  will-change: transform;
}

.robin-master-canvas-container:hover .crop-selection-overlay,
.robin-master-canvas-container.hovered .crop-selection-overlay {
  transform: translate3d(160px, 20px, 0) scale(1.05);
  width: 62%;
  height: 180px;
  background-color: rgba(230, 232, 245, 0.98);
  box-shadow: 0 16px 45px rgba(0, 0, 0, 0.6);
  z-index: 8;
}

/* Chicago, IL tape moves inside the crop box on hover and turns pink */
.tape-chicago {
  transition: transform 0.5s cubic-bezier(0.34, 1.56, 0.64, 1), opacity 0.3s ease;
  z-index: 12;
}

.tape-chicago-inner {
  transition: background-color 0.4s ease, transform 0.4s ease;
}

.robin-master-canvas-container:hover .tape-chicago,
.robin-master-canvas-container.hovered .tape-chicago {
  transform: translate(75px, -5px) rotate(0deg);
}

.robin-master-canvas-container:hover .tape-chicago-inner,
.robin-master-canvas-container.hovered .tape-chicago-inner {
  background-color: #d89ec5; /* Pink / lilac tape as shown in hover screenshot */
  color: #14130e;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.3);
}

.robin-master-canvas-container:hover .tape-chicago .tape-text-handwritten,
.robin-master-canvas-container.hovered .tape-chicago .tape-text-handwritten {
  color: #26241e;
}

.robin-master-canvas-container:hover .arrow-to-crop path,
.robin-master-canvas-container.hovered .arrow-to-crop path {
  stroke: #26241e;
}

/* ROBIN pixel letters glow on hover */
.robin-master-canvas-container:hover .pixel-robin-letters,
.robin-master-canvas-container.hovered .pixel-robin-letters {
  color: #ffffff;
  text-shadow: 0 0 16px rgba(255, 255, 255, 0.4), 4px 4px 0px #12110c;
}"""

new_hover_rules = """/* Stable, Glitch-Free Hover Effects for Hero Typography */
.robin-master-canvas-container {
  transition: transform 0.3s ease;
}

.crop-selection-overlay {
  position: absolute;
  top: -12px;
  right: -14px;
  width: 55%;
  height: 150px;
  background-color: rgba(235, 233, 245, 0.94);
  z-index: 2;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
  border-radius: 1px;
  pointer-events: none;
  transition: box-shadow 0.3s ease, filter 0.3s ease;
}

.robin-master-canvas-container:hover .crop-selection-overlay {
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.7);
  filter: brightness(1.02);
}

.robin-master-canvas-container:hover .pixel-robin-letters {
  color: #ffffff;
  text-shadow: 0 0 14px rgba(255, 255, 255, 0.35), 3px 3px 0px #12110c;
}"""

if old_hover_rules in css:
    css = css.replace(old_hover_rules, new_hover_rules)
else:
    import re
    css = re.sub(r'/\* Crop Selection Overlay slides down-right.*?(?=\.about-section|\n/\* ===)', new_hover_rules + "\n\n", css, flags=re.DOTALL)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css)

print("Updated style.css with rock-solid glitch-free hover rules")

# 2. Update app.js (clean up all hover event listeners on hero text)
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

import re
js = re.sub(r'// ==========================================\s*// 16\. HERO MAIN TEXT HOVER INTERACTION.*?(?=// ==========================================|$)', '', js, flags=re.DOTALL)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Cleaned up hover listeners in app.js")
