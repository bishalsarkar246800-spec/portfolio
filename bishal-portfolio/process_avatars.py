import subprocess
import os

img1_src = "/Users/apple/.gemini/antigravity/brain/86e71609-f1e9-4db2-a133-8c2047bb1337/.user_uploaded/media_1788201068704.png"
img2_src = "/Users/apple/.gemini/antigravity/brain/86e71609-f1e9-4db2-a133-8c2047bb1337/.user_uploaded/media_1788201074454.png"
dst_dir = "/Users/apple/.gemini/antigravity/scratch/robin-portfolio/assets"

# For image 1 (front): width 1024, height 576.
# The face is centered horizontally (x: 224 to 800) and top-aligned (y: 30 to 550).
# Crop 520x520 centered horizontally and biased slightly towards the top
# sips -c H W crops from center.
# Let's create high quality square crops:
cmd1 = f"sips -c 540 540 '{img1_src}' --out '{dst_dir}/avatar_front.png'"
cmd2 = f"sips -c 540 540 '{img2_src}' --out '{dst_dir}/avatar_profile.png'"

subprocess.run(cmd1, shell=True, check=True)
subprocess.run(cmd2, shell=True, check=True)

# Also copy them as avatar_smiling.jpg and avatar_profile.jpg
cmd3 = f"sips -s format jpeg '{dst_dir}/avatar_front.png' --out '{dst_dir}/avatar_smiling.jpg'"
cmd4 = f"sips -s format jpeg '{dst_dir}/avatar_profile.png' --out '{dst_dir}/avatar_profile.jpg'"
subprocess.run(cmd3, shell=True, check=True)
subprocess.run(cmd4, shell=True, check=True)

print("Avatars processed and converted successfully.")
