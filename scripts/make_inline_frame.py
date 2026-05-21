import os, re

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
index_file = os.path.join(base_dir, 'index.html')
css_file = os.path.join(base_dir, 'css', 'style.css')

with open(index_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Remove the absolute cover photo
html_content = re.sub(r'\s*<div class="hero-cover-photo">.*?</div>', '', html_content, flags=re.DOTALL)

banner_html = """
          <div class="hero-inline-banner">
             <img src="images/kru-pu.jpg" alt="ครูวรายุภัสร์ ปานอำพันธ์">
          </div>
"""
if 'hero-inline-banner' not in html_content:
    html_content = html_content.replace('<div class="hero-badge" aria-label="สถานะเว็บไซต์">', banner_html + '          <div class="hero-badge" aria-label="สถานะเว็บไซต์">')

with open(index_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

with open(css_file, 'r', encoding='utf-8') as f:
    css_content = f.read()

# Remove old absolute cover photo css
css_content = re.sub(r'\.hero-cover-photo \{.*?\n\}\n*\.hero-cover-photo img \{.*?\n\}\n*', '', css_content, flags=re.DOTALL)
# Remove margin-top from hero-content
css_content = re.sub(r'margin-top: 45vh; /\* Push content below the cover photo \*/\n', '', css_content)
css_content = re.sub(r'margin-top: 45vh;\s*', '', css_content)

inline_banner_css = """
.hero-inline-banner {
  width: 100%;
  margin: 0 auto 32px auto;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.4);
  border: 1px solid rgba(255, 255, 255, 0.1);
  animation: fadeInDown 0.8s ease both;
}
.hero-inline-banner img {
  display: block;
  width: 100%;
  height: auto;
  max-height: 450px;
  object-fit: cover;
  object-position: center;
}
"""
if 'hero-inline-banner' not in css_content:
    css_content = css_content.replace('.hero-badge {', inline_banner_css + '\n.hero-badge {')

# Also increase max-width of hero-content a bit to make the banner bigger but safe
css_content = css_content.replace('max-width: 900px;', 'max-width: 1050px;')

with open(css_file, 'w', encoding='utf-8') as f:
    f.write(css_content)

print('Reverted to inline banner')
