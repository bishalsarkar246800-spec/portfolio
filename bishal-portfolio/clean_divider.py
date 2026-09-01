with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# Remove the divider before playground
html = html.replace("""    <!-- Hand-Drawn Wavy Section Divider -->
    <div class="sketch-section-divider">
      <svg class="divider-arch-svg" viewBox="0 0 1000 30" fill="none">
        <path d="M 20 22 Q 500 4 980 22" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.8" stroke-linecap="round"/>
      </svg>
    </div>

    <!-- ============================================== -->
    <!-- PLAYGROUND SECTION (Interactive Pixel Art Studio) -->
    <!-- ============================================== -->
    <section class="content-section playground-section" id="playground">""", """    <!-- ============================================== -->
    <!-- PLAYGROUND SECTION -->
    <!-- ============================================== -->
    <section class="content-section playground-section" id="playground">""")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Cleaned divider before playground")
