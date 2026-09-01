with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

js = js.replace("      showToast('Back to top! 🚀');\n", "")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Removed Back to top toast notification")
