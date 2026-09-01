with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

# Update notes for 6 letters
js = js.replace("const chordNotes = [261.63, 293.66, 329.63, 392.00, 440.00];", "const chordNotes = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25];")
js = js.replace("Hey there! I'm Biswal / Robin 👋", "Hey there! I'm Bishal 👋")
js = js.replace("Stamped Robin Smiley! 🌸", "Stamped Bishal Smiley! 🌸")
js = js.replace("robin.craft.design@gmail.com", "bishal.craft.design@gmail.com")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Updated app.js for Bishal")
