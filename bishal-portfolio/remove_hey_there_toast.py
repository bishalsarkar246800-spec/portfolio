with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

old_avatar_click = """  function setupAvatarClick(avatarEl, name) {
    if (!avatarEl) return;
    avatarEl.style.cursor = 'pointer';
    avatarEl.addEventListener('click', (e) => {
      play8BitSound('fanfare');
      avatarEl.style.transform = 'scale(1.25) rotate(15deg)';
      setTimeout(() => { avatarEl.style.transform = ''; }, 450);
      const rect = avatarEl.getBoundingClientRect();
      createConfettiBurst(rect.left + rect.width / 2, rect.top + rect.height / 2);
      showToast(`Hey there! I'm Bishal 👋`);
    });
  }"""

new_avatar_click = """  function setupAvatarClick(avatarEl, name) {
    if (!avatarEl) return;
    avatarEl.style.cursor = 'default';
  }"""

js = js.replace(old_avatar_click, new_avatar_click)

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Removed 'Hey there!' avatar popup and confetti")
