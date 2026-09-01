with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Replace .playground-moodboard-stage and .moodboard-card styles
old_pg_stage_css = """.playground-moodboard-stage {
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
}"""

new_pg_stage_css = """.playground-moodboard-stage {
  position: relative;
  width: 100%;
  max-width: 1400px;
  height: 720px;
  margin: 0 auto;
  border: none;
  background: transparent;
  box-shadow: none;
  overflow: visible;
  transform-origin: center center;
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Individual Moodboard Cards (Seamless Floating Cards without frame border) */
.moodboard-card {
  position: absolute;
  background-color: transparent;
  border: none;
  border-radius: 2px;
  padding: 0;
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.65);
  cursor: grab;
  user-select: none;
  touch-action: none;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s ease;
}"""

if old_pg_stage_css in css:
    css = css.replace(old_pg_stage_css, new_pg_stage_css)
    with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
        f.write(css)
    print("Replaced playground borders successfully!")
else:
    print("Exact string not found, doing regex replacement...")
    import re
    css = re.sub(
        r'\.playground-moodboard-stage\s*\{[^}]*\}',
        """.playground-moodboard-stage {
  position: relative;
  width: 100%;
  max-width: 1400px;
  height: 720px;
  margin: 0 auto;
  border: none !important;
  background: transparent !important;
  box-shadow: none !important;
  overflow: visible;
  transform-origin: center center;
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}""",
        css
    )
    css = re.sub(
        r'\.moodboard-card\s*\{[^}]*\}',
        """.moodboard-card {
  position: absolute;
  background-color: transparent !important;
  border: none !important;
  border-radius: 2px;
  padding: 0 !important;
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.65);
  cursor: grab;
  user-select: none;
  touch-action: none;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s ease;
}""",
        css
    )
    with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
        f.write(css)
    print("Regex replacement completed!")

