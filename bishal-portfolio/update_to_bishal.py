import re

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# 1. Update Title and Meta
html = html.replace("<title>Robin — Product Designer</title>", "<title>Bishal — Product Designer & Developer</title>")
html = html.replace('alt="Robin Logo"', 'alt="Bishal Logo"')

# 2. Update Pixel Letters from ROBIN to BISHAL
old_pixel_letters = """            <!-- Big 8-Bit Pixel Typography "ROBIN" -->
            <div class="pixel-robin-letters" aria-label="ROBIN">
              <span class="pixel-char">R</span>
              <span class="pixel-char">O</span>
              <span class="pixel-char">B</span>
              <span class="pixel-char">I</span>
              <span class="pixel-char">N</span>
            </div>"""

new_pixel_letters = """            <!-- Big 8-Bit Pixel Typography "BISHAL" -->
            <div class="pixel-robin-letters" aria-label="BISHAL">
              <span class="pixel-char">B</span>
              <span class="pixel-char">I</span>
              <span class="pixel-char">S</span>
              <span class="pixel-char">H</span>
              <span class="pixel-char">A</span>
              <span class="pixel-char">L</span>
            </div>"""

html = html.replace(old_pixel_letters, new_pixel_letters)

# Update SVG bounding boxes for 6 letters
old_svg_red = """<svg class="sketch-rect-red" viewBox="0 0 380 130" preserveAspectRatio="none">
              <path d="M 12 8 Q 190 2 368 7 Q 374 65 368 122 Q 190 127 10 123 Q 4 65 12 8 Z" fill="none" stroke="#ef4444" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>"""

new_svg_red = """<svg class="sketch-rect-red" viewBox="0 0 440 130" preserveAspectRatio="none">
              <path d="M 12 8 Q 220 2 428 7 Q 434 65 428 122 Q 220 127 10 123 Q 4 65 12 8 Z" fill="none" stroke="#ef4444" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>"""

html = html.replace(old_svg_red, new_svg_red)

old_svg_blue = """<svg class="sketch-rect-blue" viewBox="0 0 200 130" preserveAspectRatio="none">
              <path d="M 8 7 Q 100 3 192 8 Q 196 65 192 122 Q 100 126 8 123 Q 4 65 8 7 Z" fill="none" stroke="#38bdf8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>"""

new_svg_blue = """<svg class="sketch-rect-blue" viewBox="0 0 230 130" preserveAspectRatio="none">
              <path d="M 8 7 Q 115 3 222 8 Q 226 65 222 122 Q 115 126 8 123 Q 4 65 8 7 Z" fill="none" stroke="#38bdf8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>"""

html = html.replace(old_svg_blue, new_svg_blue)

# 3. Clean divider line between Hero and About Section (keep only the clean arch line at the top of About Me!)
html = re.sub(r'<!-- Hand-Drawn Wavy Section Divider -->\s*<div class="sketch-section-divider">.*?</div>', '', html, flags=re.DOTALL)

# 4. Update Footer Brand and email references
html = html.replace("ROBIN • PRODUCT DESIGNER", "BISHAL • PRODUCT DESIGNER & DEVELOPER")
html = html.replace("robin.craft.design@gmail.com", "bishal.craft.design@gmail.com")
html = html.replace("Robin will get back to you", "Bishal will get back to you")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Updated index.html to Bishal and cleaned divider")
