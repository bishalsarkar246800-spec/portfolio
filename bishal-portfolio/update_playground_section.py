import re

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "r") as f:
    html = f.read()

# Replace the playground section in index.html
old_pg_regex = r'<section class="content-section playground-section" id="playground">.*?</section>'

new_pg_html = """<section class="content-section playground-section" id="playground">
      <div class="playground-header-wrap">
        <span class="pg-handwritten-subtitle">playground</span>
        <h2 class="pg-pixel-headline">JUST FOR FUN</h2>
      </div>

      <!-- Interactive Canvas / Moodboard Stage -->
      <div class="playground-moodboard-stage" id="moodboardStage">
        
        <!-- Interactive Draggable / Clickable Art Cards -->
        
        <!-- Card 1: sound! (Crystal Cube) -->
        <div class="moodboard-card card-sound draggable-pg-card" id="cardSound" data-title="Generative Voxel Sound Matrix" data-tape="sound!" data-img="assets/pg_crystal.png" data-desc="Experimental 3D audio-reactive voxel crystal synthesized using procedural shaders.">
          <div class="card-tape tape-green">
            <span>sound!</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_crystal.png" alt="Generative voxel crystal art" />
          </div>
        </div>

        <!-- Card 2: what is this (Gadgets Flatlay) -->
        <div class="moodboard-card card-gadgets draggable-pg-card" id="cardGadgets" data-title="Minimal EDC Studio Gear" data-tape="what is this" data-img="assets/pg_gadgets.jpg" data-desc="Everyday tactile tools: custom Bluetooth controller, pastel blue silicon case, and high-fidelity audio monitors.">
          <div class="card-tape tape-green">
            <span>what is this</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_gadgets.jpg" alt="Minimal tech flatlay" />
          </div>
        </div>

        <!-- Card 3: hello world (Macintosh 128k) -->
        <div class="moodboard-card card-mac draggable-pg-card" id="cardMac" data-title="Vintage 1984 Macintosh Interface" data-tape="hello world" data-img="assets/pg_mac.png" data-desc="Recreating the iconic Susan Kare MacPaint UI and bitmapped typography in pure SVG & canvas.">
          <div class="card-tape tape-slate">
            <span>hello world</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_mac.png" alt="Retro vintage Macintosh computer" />
          </div>
        </div>

        <!-- Card 4: first time (Bauhaus Architecture) -->
        <div class="moodboard-card card-bauhaus draggable-pg-card" id="cardBauhaus" data-title="Bauhaus Geometric Colonnade" data-tape="first time" data-img="assets/pg_bauhaus.jpg" data-desc="Exploring warm Mediterranean color palettes and strict architectural rhythm in 3D space.">
          <div class="card-tape tape-mustard">
            <span>first time</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_bauhaus.jpg" alt="Bauhaus architectural illustration" />
          </div>
        </div>

        <!-- Card 5: 20th, take (Floating 3D Booklet) -->
        <div class="moodboard-card card-booklet draggable-pg-card" id="cardBooklet" data-title="Experimental Editorial Typography" data-tape="20th, take" data-img="assets/pg_booklet.png" data-desc="Kinetic typography experiments exploring fluid glyph distortion and tactile print layouts.">
          <div class="card-tape tape-slate">
            <span>20th, take</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_booklet.png" alt="3D typography booklet" />
          </div>
        </div>

        <!-- Card 6: random shot (Art Gallery Silhouette) -->
        <div class="moodboard-card card-gallery draggable-pg-card" id="cardGallery" data-title="Exhibition Hall Study" data-tape="random shot" data-img="assets/pg_gallery_silhouette.jpg" data-desc="Capturing human scale, ambient warmth, and dramatic light diffusion in modern brutalist galleries.">
          <div class="card-tape tape-mustard">
            <span>random shot</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_gallery_silhouette.jpg" alt="Modern art gallery silhouette" />
          </div>
        </div>

        <!-- Card 7: practicess (3D Purple Desk) -->
        <div class="moodboard-card card-purple-desk draggable-pg-card" id="cardPurpleDesk" data-title="Claymorphism Creative Studio" data-tape="practicess" data-img="assets/pg_purple_desk.png" data-desc="Soft tactile 3D illustration exploring isometric proportions, cozy materials, and lighting physics.">
          <div class="card-tape tape-emerald">
            <span>practicess</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_purple_desk.png" alt="3D isometric desk illustration" />
          </div>
        </div>

        <!-- Card 8: app (Cyberpunk Neon Mobile) -->
        <div class="moodboard-card card-mobile draggable-pg-card" id="cardMobile" data-title="Cyberpunk HUD System UI" data-tape="app" data-img="assets/pg_mobile_app.jpg" data-desc="High-density data visualization system designed for futuristic wearable devices and spatial glass displays.">
          <div class="card-tape tape-mustard">
            <span>app</span>
          </div>
          <div class="card-img-wrap">
            <img src="assets/pg_mobile_app.jpg" alt="Cyberpunk neon mobile HUD" />
          </div>
        </div>

        <!-- Zoom / Pan Controls (Bottom Right) -->
        <div class="moodboard-zoom-controls">
          <button class="zoom-btn" id="zoomInBtn" title="Zoom In" aria-label="Zoom In">+</button>
          <button class="zoom-btn" id="zoomOutBtn" title="Zoom Out" aria-label="Zoom Out">−</button>
        </div>

      </div>

      <!-- Quick Modal for Playground Card Previews -->
      <div class="modal-backdrop" id="playgroundModal" aria-hidden="true">
        <div class="modal-card pg-preview-modal-card">
          <div class="modal-header">
            <div class="modal-title-wrap">
              <span class="modal-badge-dot"></span>
              <h2 class="modal-title" id="pgModalTitle">Creative Experiment</h2>
            </div>
            <button class="modal-close-btn" id="closePgModalBtn" aria-label="Close modal">✕</button>
          </div>
          <div class="modal-body pg-modal-body">
            <div class="pg-modal-image-wrap">
              <img src="" alt="" id="pgModalImg" />
            </div>
            <div class="pg-modal-info">
              <span class="pg-modal-tag" id="pgModalTag">PLAYGROUND</span>
              <p class="pg-modal-desc" id="pgModalDesc">Description of experiment</p>
            </div>
          </div>
        </div>
      </div>
    </section>"""

html = re.sub(old_pg_regex, new_pg_html, html, flags=re.DOTALL)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/index.html", "w") as f:
    f.write(html)

print("Updated index.html with new playground section")
