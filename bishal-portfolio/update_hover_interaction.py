# Let's inspect the current robin styles in style.css and update them
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# We need to enhance the hover states for:
# 1. .sketch-rect-blue (fades out on hover)
# 2. .crop-selection-overlay (slides right & down to reveal ROBIN)
# 3. .tape-chicago (moves inside the shifted crop box and changes to pink tape with arrow)
# 4. .robin-master-canvas-container:hover

hover_css = """
/* ==========================================
   HERO CENTERPIECE HOVER INTERACTION
   Matches media_1788201235332.png
   ========================================== */

.robin-master-canvas-container {
  cursor: pointer;
}

/* Blue sketch box fades out on container hover */
.sketch-rect-blue {
  transition: opacity 0.4s cubic-bezier(0.16, 1, 0.3, 1), transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.robin-master-canvas-container:hover .sketch-rect-blue,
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
  transform: translate(145px, 20px) scale(1.05);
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
}
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "a") as f:
    f.write(hover_css)

print("Appended hover CSS")
