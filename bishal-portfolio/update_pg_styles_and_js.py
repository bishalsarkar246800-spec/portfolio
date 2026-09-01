with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

pg_css = """
/* ==========================================================================
   JUST FOR FUN PLAYGROUND SECTION STYLES (Matches media_1788201571351.png)
   ========================================================================== */

.playground-section {
  padding: 50px 20px 90px 20px;
  position: relative;
  min-height: 900px;
}

.playground-header-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2px;
  margin-bottom: 24px;
  text-align: center;
}

.pg-handwritten-subtitle {
  font-family: var(--font-hand);
  font-size: 26px;
  font-weight: 600;
  color: #dedecf;
  letter-spacing: 0.02em;
}

.pg-pixel-headline {
  font-family: var(--font-pixel);
  font-size: 58px;
  font-weight: 700;
  color: #ecebe4;
  letter-spacing: 0.06em;
  text-shadow: 3px 3px 0px #14130e;
  margin-top: -2px;
}

/* Moodboard Canvas */
.playground-moodboard-stage {
  position: relative;
  width: 100%;
  max-width: 1300px;
  height: 720px;
  margin: 0 auto;
  border-radius: 8px;
  background: radial-gradient(circle at center, #191812 0%, #13120d 75%);
  border: 1px dashed rgba(255, 255, 255, 0.06);
  box-shadow: inset 0 2px 20px rgba(0, 0, 0, 0.6);
  overflow: hidden;
  transform-origin: center center;
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Individual Moodboard Cards */
.moodboard-card {
  position: absolute;
  background-color: #212019;
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 2px;
  padding: 8px 8px 10px 8px;
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.65);
  cursor: grab;
  user-select: none;
  touch-action: none;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s ease;
}

.moodboard-card:active {
  cursor: grabbing;
  z-index: 100 !important;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.85);
}

.moodboard-card:hover {
  filter: brightness(1.08);
  box-shadow: 0 18px 45px rgba(0, 0, 0, 0.75);
}

.card-img-wrap {
  width: 100%;
  height: 100%;
  overflow: hidden;
  background: #14130e;
  border-radius: 1px;
}

.card-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  pointer-events: none;
}

/* Washi Tapes on Cards */
.card-tape {
  position: absolute;
  top: -8px;
  left: -8px;
  padding: 3px 10px;
  z-index: 10;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.35);
  backdrop-filter: blur(2px);
}

.card-tape span {
  font-family: var(--font-hand);
  font-size: 15px;
  font-weight: 700;
  color: #ffffff;
  white-space: nowrap;
}

.tape-green { background-color: #1e5c46; transform: rotate(-8deg); }
.tape-slate { background-color: #3f444e; transform: rotate(-5deg); }
.tape-mustard { background-color: #7e6718; transform: rotate(6deg); }
.tape-emerald { background-color: #147a50; transform: rotate(-4deg); }

/* Exact Card Coordinates & Sizes matching screenshot */
.card-sound {
  width: 155px;
  height: 155px;
  top: 30px;
  left: 43%;
  transform: rotate(-3deg);
  z-index: 5;
}

.card-gadgets {
  width: 145px;
  height: 180px;
  top: 35px;
  right: 18%;
  transform: rotate(5deg);
  z-index: 4;
}

.card-mac {
  width: 160px;
  height: 160px;
  top: 195px;
  left: 39%;
  transform: rotate(-2deg);
  z-index: 6;
}

.card-bauhaus {
  width: 140px;
  height: 140px;
  top: 185px;
  left: 52%;
  transform: rotate(4deg);
  z-index: 3;
}

.card-booklet {
  width: 155px;
  height: 170px;
  top: 340px;
  left: 23%;
  transform: rotate(-5deg);
  z-index: 4;
}

.card-gallery {
  width: 170px;
  height: 205px;
  top: 375px;
  left: 40%;
  transform: rotate(3deg);
  z-index: 8;
}

.card-purple-desk {
  width: 175px;
  height: 175px;
  top: 360px;
  left: 51%;
  transform: rotate(-3deg);
  z-index: 7;
}

.card-mobile {
  width: 125px;
  height: 170px;
  top: 390px;
  right: 25%;
  transform: rotate(5deg);
  z-index: 5;
}

/* Zoom Controls */
.moodboard-zoom-controls {
  position: absolute;
  bottom: 20px;
  right: 20px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  z-index: 30;
}

.zoom-btn {
  width: 32px;
  height: 32px;
  background: rgba(26, 25, 19, 0.9);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 16px;
  font-weight: 700;
  border-radius: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(8px);
  transition: var(--transition-smooth);
}

.zoom-btn:hover {
  background: #ffffff;
  color: #14130e;
  border-color: #ffffff;
  transform: scale(1.1);
}

/* Playground Preview Modal */
.pg-preview-modal-card {
  max-width: 680px;
}

.pg-modal-body {
  display: flex;
  flex-direction: column;
  gap: 16px;
  padding: 24px;
}

.pg-modal-image-wrap {
  width: 100%;
  max-height: 420px;
  overflow: hidden;
  border-radius: 8px;
  background: #14130e;
  display: flex;
  align-items: center;
  justify-content: center;
}

.pg-modal-image-wrap img {
  max-width: 100%;
  max-height: 400px;
  object-fit: contain;
  border-radius: 6px;
}

.pg-modal-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.pg-modal-tag {
  align-self: flex-start;
  background: var(--accent-gold-nav);
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 4px;
}

.pg-modal-desc {
  font-size: 14.5px;
  line-height: 1.6;
  color: #c7c6bd;
}

@media (max-width: 768px) {
  .pg-pixel-headline { font-size: 38px; }
  .playground-moodboard-stage { height: 950px; }
  .card-sound { left: 10%; top: 20px; }
  .card-gadgets { right: 10%; top: 20px; }
  .card-mac { left: 10%; top: 210px; }
  .card-bauhaus { right: 10%; top: 210px; left: auto; }
  .card-booklet { left: 10%; top: 380px; }
  .card-gallery { right: 10%; top: 380px; left: auto; }
  .card-purple-desk { left: 10%; top: 600px; }
  .card-mobile { right: 10%; top: 600px; }
}
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "a") as f:
    f.write(pg_css)

print("Updated style.css with playground moodboard styles")
