with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Replace the chamfered project cards styles with the sticky overlapping & bigger styles
new_sticky_css = """
/* ==========================================================================
   ENLARGED STICKY OVERLAPPING PROJECT CARDS (Matches media_1788202763461.png)
   ========================================================================== */

.case-studies-section {
  padding: 60px 24px 140px 24px;
  max-width: 1480px;
  margin: 0 auto;
  position: relative;
}

.projects-showcase-container {
  display: flex;
  flex-direction: column;
  gap: 160px;
  width: 100%;
  position: relative;
}

.chamfer-project-card {
  position: sticky;
  width: 100%;
  min-height: 540px;
  border-radius: 4px;
  overflow: hidden;
  box-shadow: 0 24px 80px rgba(0, 0, 0, 0.85);
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.3s ease;
}

/* Card 1: Royal Blue Theme (Top Sticky Stack) */
.card-theme-blue {
  background-color: #1e4ed8;
  top: 70px;
  z-index: 2;
  clip-path: polygon(
    0 0,
    220px 0,
    260px 42px,
    100% 42px,
    100% 100%,
    0 100%
  );
}

/* Card 2: Deep Charcoal Theme (Overlaps Card 1 while scrolling) */
.card-theme-dark {
  background-color: #14130e;
  border: 1px solid rgba(255, 255, 255, 0.08);
  top: 110px;
  z-index: 5;
  margin-top: -60px;
  clip-path: polygon(
    0 42px,
    240px 42px,
    280px 0px,
    460px 0px,
    500px 42px,
    100% 42px,
    100% 100%,
    0 100%
  );
}

/* Notch Tab on Card 1 (Left Aligned) */
.card-theme-blue .chamfer-notch-tab {
  position: absolute;
  top: 0;
  left: 0;
  height: 42px;
  width: 220px;
  padding: 0 24px;
  display: flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.12em;
  color: #ffffff;
  z-index: 10;
}

/* Notch Tab on Card 2 (Offset to Middle-Left matching screenshot) */
.card-theme-dark .chamfer-notch-tab {
  position: absolute;
  top: 0;
  left: 280px;
  height: 42px;
  width: 180px;
  padding: 0 20px;
  display: flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.12em;
  color: #ffffff;
  z-index: 10;
}

.notch-diamond {
  font-size: 11px;
  opacity: 0.9;
}

/* Inner 2-column Grid — Enlarged & Spacious */
.chamfer-card-inner {
  display: grid;
  grid-template-columns: 1.15fr 1.2fr;
  gap: 50px;
  padding: 72px 54px 50px 54px;
  align-items: center;
  min-height: 480px;
}

/* Left Info Column */
.chamfer-info-col {
  display: flex;
  flex-direction: column;
}

.project-date-dot-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
}

.date-dot {
  width: 8px;
  height: 8px;
  background-color: #ffffff;
  border-radius: 50%;
  opacity: 0.9;
}

.card-theme-dark .date-dot {
  background-color: #38bdf8;
  box-shadow: 0 0 8px #38bdf8;
}

.project-date-text {
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: rgba(255, 255, 255, 0.85);
}

.chamfer-project-title {
  font-family: var(--font-sans);
  font-size: 54px;
  font-weight: 700;
  color: #ffffff;
  line-height: 1.1;
  margin-bottom: 18px;
  letter-spacing: -0.025em;
}

.chamfer-project-desc {
  font-size: 16.5px;
  line-height: 1.65;
  color: rgba(255, 255, 255, 0.92);
  margin-bottom: 28px;
  max-width: 520px;
}

.card-theme-dark .chamfer-project-desc {
  color: #c7c6bd;
}

.chamfer-view-btn {
  background: transparent;
  border: none;
  padding: 0;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 13.5px;
  font-weight: 700;
  letter-spacing: 0.1em;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  margin-bottom: 40px;
  align-self: flex-start;
  transition: transform 0.2s ease, opacity 0.2s ease;
}

.chamfer-view-btn:hover {
  transform: translateX(5px);
  opacity: 0.85;
}

.btn-arrow {
  font-size: 16px;
}

/* Bottom Tag Chips */
.chamfer-tags-row {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.chamfer-chip {
  background-color: #0f172a;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  padding: 7px 16px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  clip-path: polygon(8px 0%, 100% 0%, 100% 100%, 0% 100%, 0% 8px);
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.35);
}

.card-theme-dark .chamfer-chip {
  background-color: #212019;
  border-color: rgba(255, 255, 255, 0.1);
}

/* Right Media Column — Enlarged Showcase Frame */
.chamfer-media-col {
  display: flex;
  justify-content: center;
}

.chamfer-media-frame {
  position: relative;
  width: 100%;
  max-width: 600px;
  height: 380px;
  border-radius: 4px;
  background-color: #0f172a;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6);
}

.chamfer-media-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  border-radius: 2px;
}

/* Media Washi Tapes */
.media-tape {
  position: absolute;
  width: 65px;
  height: 20px;
  background-color: rgba(15, 23, 42, 0.75);
  backdrop-filter: blur(4px);
  z-index: 10;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
}

.media-tape.tape-tl { top: -10px; left: -12px; transform: rotate(-20deg); }
.media-tape.tape-tr { top: -10px; right: -12px; transform: rotate(18deg); }
.media-tape.tape-br { bottom: -10px; right: -12px; transform: rotate(-15deg); }

@media (max-width: 1100px) {
  .chamfer-card-inner {
    grid-template-columns: 1fr;
    padding: 60px 28px 36px 28px;
  }
  .chamfer-project-title { font-size: 40px; }
  .chamfer-media-frame { height: 300px; max-width: 100%; }
  .card-theme-dark .chamfer-notch-tab { left: 40px; }
}
"""

import re
css = re.sub(r'/\* ==========================================================================\s*CHAMFERED PROJECT CARDS STYLES.*?(?=\.playground-section|$)', new_sticky_css + "\n\n", css, flags=re.DOTALL)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css)

print("Updated style.css with enlarged sticky overlapping project cards")
