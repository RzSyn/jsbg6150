import os, re

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
index_file = os.path.join(base_dir, 'index.html')
css_file = os.path.join(base_dir, 'css', 'style.css')

with open(index_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Remove the inline banner from hero-content
html_content = re.sub(r'\s*<div class="hero-inline-banner">.*?</div>', '', html_content, flags=re.DOTALL)

# Insert banner at the top of hero section, right after <div class="hero-bg">
banner_html = """
      <div class="hero-cover-photo">
        <img src="images/kru-pu.jpg" alt="Cover">
      </div>
"""
if 'hero-cover-photo' not in html_content:
    html_content = html_content.replace('<div class="hero-bg" aria-hidden="true"></div>',
    '<div class="hero-bg" aria-hidden="true"></div>\n' + banner_html)

with open(index_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

with open(css_file, 'r', encoding='utf-8') as f:
    css_content = f.read()

# Clean up old css
css_content = re.sub(r'\.hero-inline-banner \{.*?\n\}\n*\.hero-inline-banner img \{.*?\n\}\n*', '', css_content, flags=re.DOTALL)

new_css = """
.hero-cover-photo {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 45vh;
  min-height: 350px;
  z-index: 1;
}
.hero-cover-photo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  box-shadow: 0 10px 30px rgba(0,0,0,0.5);
  border-bottom: 2px solid var(--accent-purple);
}
.hero-content {
  margin-top: 45vh; /* Push content below the cover photo */
}
"""

if 'hero-cover-photo' not in css_content:
    css_content = css_content.replace('.hero-content {', new_css + '\n.hero-content {')

with open(css_file, 'w', encoding='utf-8') as f:
    f.write(css_content)

print('Updated to cover photo layout')
