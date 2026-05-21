import os, re

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
index_file = os.path.join(base_dir, 'index.html')
css_file = os.path.join(base_dir, 'css', 'style.css')

with open(index_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Remove old absolute banner
html_content = re.sub(r'\s*<div class="hero-banner"></div>', '', html_content, flags=re.DOTALL)

# Insert new inline banner inside hero-content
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

# Remove old absolute banner css
css_content = re.sub(r'\.hero-banner \{.*?\n\}\n*', '', css_content, flags=re.DOTALL)

inline_banner_css = """
.hero-inline-banner {
  width: 100%;
  max-width: 1000px;
  margin: 0 auto 32px auto;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
  border: 1px solid var(--border-subtle);
  animation: fadeInDown 0.8s ease both;
}
.hero-inline-banner img {
  display: block;
  width: 100%;
  height: auto;
  max-height: 400px;
  object-fit: cover;
  object-position: center;
}
"""
if 'hero-inline-banner' not in css_content:
    css_content = css_content.replace('.hero-badge {', inline_banner_css + '\n.hero-badge {')

with open(css_file, 'w', encoding='utf-8') as f:
    f.write(css_content)

print('Replaced banner')
