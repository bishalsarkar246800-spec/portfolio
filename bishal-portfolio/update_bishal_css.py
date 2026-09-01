with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "r") as f:
    css = f.read()

# Update .robin-frame-wrapper width to 440px and font-size
css = css.replace("width: 380px;\n  height: 126px;", "width: 440px;\n  height: 126px;")
css = css.replace("font-size: 78px;\n  font-weight: 700;\n  letter-spacing: 0.12em;", "font-size: 72px;\n  font-weight: 700;\n  letter-spacing: 0.1em;")
css = css.replace("width: 58%;\n  height: 150px;", "width: 55%;\n  height: 150px;")
css = css.replace("transform: translate(145px, 20px) scale(1.05);", "transform: translate(160px, 20px) scale(1.05);")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/style.css", "w") as f:
    f.write(css)

print("Updated style.css for BISHAL pixel letters")
