contact_css = """
/* ==========================================================================
   2-PAGE INTERACTIVE CONTACT SECTION STYLES
   Matches media_1788203389601.png & media_1788203443632.png
   ========================================================================== */

.contact-section {
  padding: 60px 20px 100px 20px;
  position: relative;
  min-height: 860px;
}

.contact-view-page {
  display: none;
  width: 100%;
  max-width: 1300px;
  margin: 0 auto;
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 0.4s cubic-bezier(0.16, 1, 0.3, 1), transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.contact-view-page.active {
  display: block;
  opacity: 1;
  transform: translateY(0);
}

/* --- PAGE 1: OVERVIEW STYLES (media_1788203389601.png) --- */

/* Top Big Smiley Graphic */
.contact-top-smiley-wrap {
  display: flex;
  justify-content: center;
  margin-bottom: 24px;
}

.contact-big-smiley {
  width: 110px;
  height: 110px;
  border-radius: 50%;
  background-color: #806716;
  border: 3px solid #ffffff;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.6);
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: var(--transition-bounce);
  cursor: pointer;
}

.contact-big-smiley:hover {
  transform: scale(1.1) rotate(8deg);
}

.big-smiley-inner {
  position: relative;
  width: 100%;
  height: 100%;
}

.big-eye {
  position: absolute;
  top: 36px;
  width: 9px;
  height: 24px;
  background-color: #14130e;
  border-radius: 6px;
}

.big-eye.eye-l { left: 36px; }
.big-eye.eye-r { right: 36px; }

.big-cheek {
  position: absolute;
  top: 52px;
  width: 16px;
  height: 16px;
  background-color: #f472b6;
  border-radius: 50%;
  opacity: 0.9;
}

.big-cheek.cheek-l { left: 16px; }
.big-cheek.cheek-r { right: 16px; }

.big-smile-curve {
  position: absolute;
  bottom: 26px;
  left: 50%;
  transform: translateX(-50%);
  width: 48px;
  height: 24px;
  border-bottom: 4px solid #ffffff;
  border-radius: 0 0 30px 30px;
}

/* Center LET'S TALK & Crop Overlay */
.lets-talk-header-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  margin-bottom: 30px;
}

.lets-talk-crop-box-wrap {
  position: relative;
  display: inline-block;
}

.lets-talk-crop-overlay {
  position: absolute;
  top: -12px;
  left: -20px;
  width: 58%;
  height: 130%;
  background-color: rgba(235, 233, 246, 0.94);
  z-index: 2;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
  border-radius: 1px;
}

.washi-tape-cyan-corner {
  position: absolute;
  bottom: -6px;
  left: -8px;
  width: 32px;
  height: 14px;
  background-color: #38bdf8;
  opacity: 0.8;
  transform: rotate(-15deg);
  z-index: 10;
}

.pixel-lets-talk {
  position: relative;
  z-index: 3;
  font-family: var(--font-pixel);
  font-size: 64px;
  font-weight: 700;
  color: #ecebe4;
  letter-spacing: 0.08em;
  text-shadow: 3px 3px 0px #14130e;
  margin: 0;
}

.lets-talk-handwritten-sub {
  font-family: var(--font-hand);
  font-size: 24px;
  color: #dedecf;
  margin-top: 14px;
  max-width: 600px;
  line-height: 1.4;
}

/* Main Layout: Bishal Sarkar Widget & Mustard Banner */
.contact-stage-layout {
  position: relative;
  width: 100%;
  max-width: 900px;
  margin: 20px auto 0 auto;
}

/* Left Floating Message Widget: Bishal Sarkar */
.floating-author-card {
  position: absolute;
  left: 20px;
  top: -20px;
  width: 250px;
  background-color: #21252f;
  border: 1px solid rgba(255, 255, 255, 0.1);
  padding: 16px;
  border-radius: 8px;
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.65);
  z-index: 15;
  transition: transform 0.3s ease;
}

.floating-author-card:hover {
  transform: translateY(-4px) scale(1.03);
}

.washi-tape-mustard-top {
  position: absolute;
  top: -8px;
  left: -8px;
  width: 50px;
  height: 16px;
  background-color: rgba(251, 191, 36, 0.6);
  transform: rotate(-25deg);
  backdrop-filter: blur(2px);
}

.author-card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 10px;
}

.author-avatar-circle {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  overflow: hidden;
  border: 2px solid var(--accent-terracotta);
}

.author-avatar-circle img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.author-name {
  font-family: var(--font-sans);
  font-size: 13.5px;
  font-weight: 700;
  color: #ffffff;
}

.author-card-bio {
  font-size: 12px;
  line-height: 1.5;
  color: #d1d5db;
  margin-bottom: 12px;
}

.author-reaction-row {
  display: flex;
}

.author-reaction-pill {
  background-color: #1e293b;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 14px;
  padding: 3px 10px;
  display: flex;
  align-items: center;
  gap: 4px;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 11px;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.author-reaction-pill:hover {
  background-color: #3b82f6;
  border-color: #60a5fa;
}

/* Center Mustard CONTACT Card */
.mustard-contact-banner {
  background-color: #806716;
  border-radius: 2px;
  padding: 44px 24px 36px 24px;
  max-width: 680px;
  margin: 30px auto 0 auto;
  position: relative;
  box-shadow: 0 16px 50px rgba(0, 0, 0, 0.7);
  cursor: pointer;
  transition: var(--transition-bounce);
  text-align: center;
}

.mustard-contact-banner:hover {
  transform: translateY(-4px) scale(1.02);
  filter: brightness(1.08);
  box-shadow: 0 24px 70px rgba(0, 0, 0, 0.85);
}

.banner-washi-tape {
  position: absolute;
  width: 64px;
  height: 18px;
  background-color: rgba(30, 41, 59, 0.6);
  backdrop-filter: blur(2px);
}

.banner-washi-tape.tape-tl { top: -8px; left: -10px; transform: rotate(-15deg); }
.banner-washi-tape.tape-tr { top: -8px; right: -10px; transform: rotate(15deg); }

.mustard-handwritten-title {
  font-family: var(--font-hand);
  font-size: 24px;
  color: #f4f4ec;
  display: block;
  margin-bottom: 6px;
}

.mustard-pixel-contact {
  font-family: var(--font-pixel);
  font-size: 72px;
  font-weight: 700;
  color: #ffffff;
  letter-spacing: 0.1em;
  text-shadow: 3px 3px 0px #4d3d0c;
  margin-bottom: 12px;
}

.mustard-drop-line-btn {
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.12em;
  color: #fef08a;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  transition: transform 0.2s ease;
}

.mustard-contact-banner:hover .mustard-drop-line-btn {
  transform: translateY(-2px);
  color: #ffffff;
}

/* --- PAGE 2: INTERACTIVE FORM STYLES (media_1788203443632.png) --- */

.contact-page2-composition {
  display: grid;
  grid-template-columns: 260px 1fr 260px;
  gap: 36px;
  align-items: center;
  max-width: 1240px;
  margin: 0 auto;
}

.contact-polaroid {
  background-color: #212019;
  border: 1px solid rgba(255, 255, 255, 0.08);
  padding: 12px 12px 16px 12px;
  border-radius: 2px;
  box-shadow: 0 16px 45px rgba(0, 0, 0, 0.7);
  position: relative;
  transition: var(--transition-bounce);
  cursor: pointer;
}

.contact-polaroid:hover {
  transform: rotate(0deg) scale(1.06);
  z-index: 10;
}

.contact-polaroid.polaroid-tilt-left { transform: rotate(-6deg); }
.contact-polaroid.polaroid-tilt-right { transform: rotate(6deg); }

/* Center Form Container */
.contact-form-center-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
  max-width: 520px;
  margin: 0 auto;
}

.say-hi-header-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 12px;
}

.say-hi-script {
  font-family: var(--font-hand);
  font-size: 24px;
  font-weight: 600;
  color: #e8e8df;
}

.say-hi-underline {
  margin-top: -2px;
}

/* Blue Handled Bounding Box with CONTACT */
.blue-handled-contact-box {
  position: relative;
  border: 1.5px solid #3b82f6;
  padding: 4px 28px;
  margin-bottom: 16px;
  display: inline-block;
}

.blue-handle {
  position: absolute;
  width: 9px;
  height: 9px;
  background-color: #3b82f6;
}

.handle-tl { top: -5px; left: -5px; }
.handle-tr { top: -5px; right: -5px; }
.handle-bl { bottom: -5px; left: -5px; }
.handle-br { bottom: -5px; right: -5px; }

.pixel-contact-title {
  font-family: var(--font-pixel);
  font-size: 54px;
  font-weight: 700;
  color: #ecebe4;
  letter-spacing: 0.1em;
  margin: 0;
  text-shadow: 2px 2px 0px #14130e;
}

/* Mustard Form Card */
.mustard-form-card {
  background-color: #7a6319;
  border-radius: 4px;
  padding: 24px 28px;
  width: 100%;
  box-shadow: 0 16px 45px rgba(0, 0, 0, 0.6);
  margin-bottom: 16px;
}

.form-instructions-header {
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #ffffff;
  line-height: 1.55;
  margin-bottom: 18px;
}

.form-step {
  display: none;
}

.form-step.active-step {
  display: block;
}

.mustard-textarea {
  width: 100%;
  background: transparent;
  border: none;
  border-bottom: 1px solid rgba(255, 255, 255, 0.25);
  color: #ffffff;
  font-family: var(--font-sans);
  font-size: 14px;
  padding: 8px 0;
  outline: none;
  resize: vertical;
  min-height: 70px;
  margin-bottom: 16px;
}

.mustard-textarea::placeholder, .mustard-input::placeholder {
  color: rgba(255, 255, 255, 0.55);
}

.step2-fields {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 16px;
}

.mustard-input {
  width: 100%;
  background: transparent;
  border: none;
  border-bottom: 1px solid rgba(255, 255, 255, 0.25);
  color: #ffffff;
  font-family: var(--font-sans);
  font-size: 14px;
  padding: 8px 0;
  outline: none;
}

.mustard-input:focus, .mustard-textarea:focus {
  border-bottom-color: #ffffff;
}

.form-btn-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.step-nav-btn {
  background-color: #14130e;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 700;
  padding: 9px 20px;
  border-radius: 3px;
  border: none;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.step-nav-btn:hover {
  background-color: #000000;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.5);
}

.back-to-p1-btn {
  background: transparent;
  color: rgba(255, 255, 255, 0.85);
  font-family: var(--font-mono);
  font-size: 11px;
  border: none;
  cursor: pointer;
  transition: color 0.2s;
}

.back-to-p1-btn:hover {
  color: #ffffff;
}

.form-submitted-banner {
  display: none;
  background: rgba(16, 185, 129, 0.2);
  border: 1px solid #10b981;
  border-radius: 4px;
  padding: 12px;
  color: #a7f3d0;
  font-family: var(--font-mono);
  font-size: 12px;
  text-align: center;
}

/* Bottom Email & Socials */
.contact-email-note-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-top: 10px;
  text-align: center;
}

.hand-arrow-email-row {
  display: flex;
  align-items: center;
  gap: 8px;
}

.curved-arrow-icon {
  font-size: 18px;
  color: #dedecf;
  transform: rotate(-10deg);
}

.email-note-handwritten {
  font-family: var(--font-hand);
  font-size: 20px;
  color: #dedecf;
}

.clickable-copy-email {
  background: none;
  border: none;
  font-family: var(--font-mono);
  font-size: 13.5px;
  font-weight: 600;
  color: #38bdf8;
  cursor: pointer;
  margin-top: 4px;
  text-decoration: underline;
  transition: color 0.2s;
}

.clickable-copy-email:hover {
  color: #7dd3fc;
}

/* 3 Rounded Social Buttons */
.contact-social-pills-row {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  margin-top: 20px;
  background: #1c1f26;
  border: 1px solid rgba(255, 255, 255, 0.08);
  padding: 8px 16px;
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
}

.social-pill-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 700;
  text-decoration: none;
  padding: 6px 12px;
  border-radius: 6px;
  transition: background 0.2s, transform 0.2s;
}

.social-pill-btn:hover {
  background: rgba(255, 255, 255, 0.1);
  transform: translateY(-1px);
}

.social-pill-icon {
  font-weight: 800;
}

@media (max-width: 1024px) {
  .contact-page2-composition {
    grid-template-columns: 1fr;
  }
  .floating-author-card {
    position: static;
    margin: 0 auto 20px auto;
  }
}
"""

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "a") as f:
    f.write(contact_css)

print("Appended 2-page contact styles to style.css")
