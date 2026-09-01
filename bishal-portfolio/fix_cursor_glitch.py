# 1. Update style.css
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Ensure .crop-selection-overlay has pointer-events: none and smooth transition
old_crop_css = """.crop-selection-overlay {
  position: absolute;
  top: -12px;
  right: -14px;
  width: 55%;
  height: 150px;
  background-color: rgba(235, 233, 245, 0.94);
  z-index: 2;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
  border-radius: 1px;
  transition: transform 0.2s ease;
}"""

new_crop_css = """.crop-selection-overlay {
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
  transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), background-color 0.3s ease, box-shadow 0.3s ease;
  will-change: transform;
}"""

if old_crop_css in css:
    css = css.replace(old_crop_css, new_crop_css)

# Update hover transform
css = css.replace(
    "transform: translate(160px, 20px) scale(1.05);",
    "transform: translate3d(160px, 20px, 0) scale(1.05);"
)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css)

print("Updated style.css to prevent cursor glitch")

# 2. Update app.js (remove conflicting mousemove listener)
with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

old_hover_block = """// ==========================================
// 16. HERO MAIN TEXT HOVER INTERACTION (Interactive Reveal)
// ==========================================
const robinContainer = document.querySelector('.robin-master-canvas-container');
const heroHeadline = document.querySelector('.hero-headline');

function handleHeroHoverEnter() {
  if (!robinContainer) return;
  robinContainer.classList.add('hovered');
  play8BitSound('blip');
}

function handleHeroHoverLeave() {
  if (!robinContainer) return;
  robinContainer.classList.remove('hovered');
}

if (robinContainer) {
  robinContainer.addEventListener('mouseenter', handleHeroHoverEnter);
  robinContainer.addEventListener('mouseleave', handleHeroHoverLeave);

  // Mobile / touch toggle
  robinContainer.addEventListener('click', (e) => {
    // If not dragging sticker
    if (!e.target.closest('.draggable-item')) {
      robinContainer.classList.toggle('hovered');
      play8BitSound('click');
    }
  });

  // Subtle interactive parallax tilt on mousemove
  robinContainer.addEventListener('mousemove', (e) => {
    if (!robinContainer.classList.contains('hovered')) return;
    const rect = robinContainer.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width - 0.5;
    const y = (e.clientY - rect.top) / rect.height - 0.5;
    const cropBox = document.getElementById('cropBox');
    if (cropBox) {
      cropBox.style.transform = `translate(${145 + x * 20}px, ${20 + y * 20}px) scale(1.05)`;
    }
  });

  robinContainer.addEventListener('mouseleave', () => {
    const cropBox = document.getElementById('cropBox');
    if (cropBox) {
      cropBox.style.transform = '';
    }
  });

  if (heroHeadline) {
    heroHeadline.addEventListener('mouseenter', handleHeroHoverEnter);
    heroHeadline.addEventListener('mouseleave', handleHeroHoverLeave);
  }
}"""

new_hover_block = """// ==========================================
// 16. HERO MAIN TEXT HOVER INTERACTION (Clean & Smooth Glitch-Free)
// ==========================================
const robinContainer = document.querySelector('.robin-master-canvas-container');
const heroHeadline = document.querySelector('.hero-headline');

function handleHeroHoverEnter() {
  if (!robinContainer) return;
  robinContainer.classList.add('hovered');
  play8BitSound('blip');
}

function handleHeroHoverLeave() {
  if (!robinContainer) return;
  robinContainer.classList.remove('hovered');
}

if (robinContainer) {
  robinContainer.addEventListener('mouseenter', handleHeroHoverEnter);
  robinContainer.addEventListener('mouseleave', handleHeroHoverLeave);

  // Mobile / touch toggle
  robinContainer.addEventListener('click', (e) => {
    if (!e.target.closest('.draggable-item')) {
      robinContainer.classList.toggle('hovered');
      play8BitSound('click');
    }
  });

  if (heroHeadline) {
    heroHeadline.addEventListener('mouseenter', handleHeroHoverEnter);
    heroHeadline.addEventListener('mouseleave', handleHeroHoverLeave);
  }
}"""

js = js.replace(old_hover_block, new_hover_block)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Updated app.js to remove conflicting mousemove jitter")
