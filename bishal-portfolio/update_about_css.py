with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

about_css_append = """
/* ==========================================================================
   UPDATED ABOUT SECTION STYLES (Matches media_1788201406240.png)
   ========================================================================== */

.about-section {
  padding: 50px 24px 80px 24px;
  position: relative;
}

.about-top-arch {
  width: 100%;
  max-width: 1100px;
  margin: 0 auto 20px auto;
  opacity: 0.8;
}

.about-stage-wrapper {
  max-width: 1240px;
  margin: 0 auto;
  position: relative;
}

.about-left-header {
  margin-bottom: 8px;
  padding-left: 20px;
}

.handwritten-about-tag {
  font-family: var(--font-hand);
  font-size: 28px;
  font-weight: 600;
  color: #dedecf;
  letter-spacing: 0.02em;
}

.about-composition-grid {
  display: grid;
  grid-template-columns: 270px 1fr 290px;
  gap: 32px;
  align-items: center;
  position: relative;
}

/* Polaroids */
.about-polaroid {
  background-color: #212019;
  border: 1px solid rgba(255, 255, 255, 0.08);
  padding: 12px 12px 16px 12px;
  border-radius: 2px;
  box-shadow: 0 16px 45px rgba(0, 0, 0, 0.7);
  position: relative;
  transition: var(--transition-bounce);
  cursor: pointer;
}

.about-polaroid:hover {
  transform: rotate(0deg) scale(1.06);
  z-index: 20;
  box-shadow: 0 22px 60px rgba(0, 0, 0, 0.9);
}

.about-polaroid.polaroid-tilt-left {
  transform: rotate(-6deg);
  margin-top: 40px;
}

.about-polaroid.polaroid-tilt-right {
  transform: rotate(8deg);
  margin-top: -30px;
}

.washi-tape-piece {
  position: absolute;
  width: 64px;
  height: 20px;
  background-color: rgba(251, 191, 36, 0.55);
  backdrop-filter: blur(2px);
  z-index: 5;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.about-polaroid .tape-tl {
  top: -10px;
  left: -8px;
  transform: rotate(-25deg);
}

.about-polaroid .tape-tr {
  top: -10px;
  right: -8px;
  transform: rotate(25deg);
}

.polaroid-inner-frame {
  width: 100%;
  height: 240px;
  overflow: hidden;
  background-color: #14130e;
  border-radius: 1px;
}

.polaroid-photo {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.3s ease;
}

.about-polaroid:hover .polaroid-photo {
  transform: scale(1.04);
}

.polaroid-bottom-bar {
  margin-top: 10px;
  text-align: center;
}

.polaroid-caption-year, .polaroid-caption-desc {
  font-family: var(--font-hand);
  font-size: 19px;
  font-weight: 600;
  color: #a3a298;
}

/* Center Dialogue */
.about-center-dialogue {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  max-width: 620px;
  margin: 0 auto;
  gap: 20px;
}

.whats-up-box {
  border: 1.4px solid rgba(255, 255, 255, 0.4);
  border-radius: 4px;
  padding: 6px 22px;
  background: rgba(255, 255, 255, 0.02);
  cursor: pointer;
  transition: var(--transition-bounce);
}

.whats-up-box:hover {
  transform: scale(1.08);
  border-color: #ffffff;
  background: rgba(255, 255, 255, 0.08);
  box-shadow: 0 4px 16px rgba(255, 255, 255, 0.15);
}

.whats-up-title {
  font-family: var(--font-mono);
  font-size: 26px;
  font-weight: 500;
  color: #ffffff;
  letter-spacing: 0.02em;
}

.about-handwritten-bio {
  font-family: var(--font-hand);
  font-size: 27px;
  line-height: 1.55;
  color: #f4f4ec;
  font-weight: 600;
  letter-spacing: 0.01em;
}

.about-handwritten-bio strong {
  color: #ffffff;
  font-weight: 700;
}

/* Jagged Stamp Badges */
.torn-badges-container {
  display: flex;
  flex-direction: column;
  gap: 14px;
  width: 100%;
  align-items: center;
  margin-top: 8px;
}

.torn-badge-row {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  flex-wrap: wrap;
}

.stamp-pill-group {
  display: flex;
  align-items: center;
  gap: 6px;
}

.torn-stamp-btn {
  border: none;
  padding: 10px 24px;
  font-family: var(--font-sans);
  font-size: 15px;
  font-weight: 700;
  color: #ffffff;
  cursor: pointer;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.4);
  transition: var(--transition-bounce);
  position: relative;
  /* Serrated stamp postage border */
  clip-path: polygon(
    0% 4px, 3px 0%, calc(100% - 3px) 0%, 100% 4px,
    calc(100% - 2px) 10px, 100% 16px, calc(100% - 2px) 22px, 100% 28px, calc(100% - 2px) 34px, 100% 40px,
    calc(100% - 3px) 100%, 3px 100%, 0% calc(100% - 4px),
    2px calc(100% - 10px), 0% calc(100% - 16px), 2px calc(100% - 22px), 0% calc(100% - 28px), 2px calc(100% - 34px), 0% 4px
  );
}

.torn-stamp-btn:hover {
  transform: translateY(-3px) scale(1.05);
  filter: brightness(1.15);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.6);
}

.stamp-gold { background-color: #7e6718; }
.stamp-emerald { background-color: #147a50; }
.stamp-rose { background-color: #a61448; }
.stamp-blue { background-color: #1d5ec4; }

.stamp-icon-chip {
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.4);
  cursor: pointer;
  transition: var(--transition-bounce);
  clip-path: polygon(
    0% 4px, 4px 0%, calc(100% - 4px) 0%, 100% 4px,
    calc(100% - 2px) 12px, 100% 20px, calc(100% - 2px) 28px, 100% 36px, calc(100% - 4px) 100%,
    4px 100%, 0% calc(100% - 4px),
    2px calc(100% - 12px), 0% calc(100% - 20px), 2px calc(100% - 28px), 0% 4px
  );
}

.stamp-icon-chip:hover {
  transform: scale(1.15) rotate(8deg);
}

.chip-gold { background-color: #59480f; }
.chip-emerald { background-color: #0e5437; }
.chip-rose { background-color: #730d31; }
.chip-blue { background-color: #133f85; }

.chip-emoji {
  font-size: 19px;
  line-height: 1;
}

@media (max-width: 1024px) {
  .about-composition-grid {
    grid-template-columns: 1fr;
    max-width: 580px;
    margin: 0 auto;
  }
  .about-polaroid.polaroid-tilt-left,
  .about-polaroid.polaroid-tilt-right {
    margin: 20px auto;
    max-width: 320px;
  }
}
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "a") as f:
    f.write(about_css_append)

print("Updated style.css with new about section styles")
