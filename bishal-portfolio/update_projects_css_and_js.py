with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

projects_css = """
/* ==========================================================================
   CHAMFERED PROJECT CARDS STYLES (Matches media_1788202313900.png)
   ========================================================================== */

.case-studies-section {
  padding: 50px 20px 80px 20px;
  max-width: 1320px;
  margin: 0 auto;
}

.projects-showcase-container {
  display: flex;
  flex-direction: column;
  gap: 48px;
  width: 100%;
}

.chamfer-project-card {
  position: relative;
  width: 100%;
  border-radius: 4px;
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.7);
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.3s ease;
  clip-path: polygon(
    0 0,
    210px 0,
    248px 38px,
    100% 38px,
    100% 100%,
    0 100%
  );
}

.chamfer-project-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 28px 80px rgba(0, 0, 0, 0.85);
}

/* Card 1: Royal Blue Theme */
.card-theme-blue {
  background-color: #1e4ed8;
}

/* Card 2: Deep Charcoal Theme */
.card-theme-dark {
  background-color: #161510;
  border: 1px solid rgba(255, 255, 255, 0.08);
}

/* Top Notch Tab */
.chamfer-notch-tab {
  position: absolute;
  top: 0;
  left: 0;
  height: 38px;
  width: 210px;
  padding: 0 24px;
  display: flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.12em;
  color: #ffffff;
  z-index: 5;
}

.notch-diamond {
  font-size: 11px;
  opacity: 0.9;
}

/* Inner 2-column Grid */
.chamfer-card-inner {
  display: grid;
  grid-template-columns: 1.05fr 1.15fr;
  gap: 40px;
  padding: 64px 44px 44px 44px;
  align-items: center;
}

/* Left Info Column */
.chamfer-info-col {
  display: flex;
  flex-direction: column;
}

.project-date-dot-row {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
}

.date-dot {
  width: 7px;
  height: 7px;
  background-color: #ffffff;
  border-radius: 50%;
  opacity: 0.9;
}

.card-theme-dark .date-dot {
  background-color: #38bdf8;
  box-shadow: 0 0 6px #38bdf8;
}

.project-date-text {
  font-family: var(--font-mono);
  font-size: 12.5px;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: rgba(255, 255, 255, 0.85);
}

.chamfer-project-title {
  font-family: var(--font-sans);
  font-size: 46px;
  font-weight: 700;
  color: #ffffff;
  line-height: 1.1;
  margin-bottom: 16px;
  letter-spacing: -0.02em;
}

.chamfer-project-desc {
  font-size: 15px;
  line-height: 1.6;
  color: rgba(255, 255, 255, 0.88);
  margin-bottom: 24px;
  max-width: 480px;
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
  font-size: 12.5px;
  font-weight: 700;
  letter-spacing: 0.1em;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  margin-bottom: 34px;
  align-self: flex-start;
  transition: transform 0.2s ease, opacity 0.2s ease;
}

.chamfer-view-btn:hover {
  transform: translateX(4px);
  opacity: 0.85;
}

.btn-arrow {
  font-size: 15px;
}

/* Bottom Tag Chips */
.chamfer-tags-row {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.chamfer-chip {
  background-color: #0f172a;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  padding: 6px 14px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  clip-path: polygon(8px 0%, 100% 0%, 100% 100%, 0% 100%, 0% 8px);
  box-shadow: 0 3px 8px rgba(0, 0, 0, 0.35);
}

.card-theme-dark .chamfer-chip {
  background-color: #212019;
  border-color: rgba(255, 255, 255, 0.1);
}

/* Right Media Column */
.chamfer-media-col {
  display: flex;
  justify-content: center;
}

.chamfer-media-frame {
  position: relative;
  width: 100%;
  max-width: 540px;
  border-radius: 4px;
  background-color: #0f172a;
  box-shadow: 0 16px 45px rgba(0, 0, 0, 0.55);
}

.chamfer-media-img {
  width: 100%;
  height: 320px;
  object-fit: cover;
  display: block;
  border-radius: 2px;
}

/* Media Washi Tapes */
.media-tape {
  position: absolute;
  width: 60px;
  height: 18px;
  background-color: rgba(15, 23, 42, 0.75);
  backdrop-filter: blur(4px);
  z-index: 10;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
}

.media-tape.tape-tl { top: -8px; left: -10px; transform: rotate(-20deg); }
.media-tape.tape-tr { top: -8px; right: -10px; transform: rotate(18deg); }
.media-tape.tape-br { bottom: -8px; right: -10px; transform: rotate(-15deg); }

@media (max-width: 1024px) {
  .chamfer-card-inner {
    grid-template-columns: 1fr;
    padding: 56px 24px 32px 24px;
  }
  .chamfer-project-title { font-size: 36px; }
  .chamfer-media-img { height: 260px; }
}
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "a") as f:
    f.write(projects_css)

print("Updated style.css with chamfered project card styles")
