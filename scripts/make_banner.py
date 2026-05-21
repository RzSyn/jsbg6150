import os, re

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
index_file = os.path.join(base_dir, 'index.html')
css_file = os.path.join(base_dir, 'css', 'style.css')

with open(index_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Remove the profile wrap
html_content = re.sub(r'\s*<div class="hero-profile-wrap">.*?</div>', '', html_content, flags=re.DOTALL)

# Add hero banner
if 'hero-banner' not in html_content:
    html_content = html_content.replace('<div class="hero-bg" aria-hidden="true"></div>', 
    '<div class="hero-bg" aria-hidden="true"></div>\n      <div class="hero-banner"></div>')

with open(index_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

with open(css_file, 'r', encoding='utf-8') as f:
    css_content = f.read()

# Remove profile wrap css
css_content = re.sub(r'\.hero-profile-wrap \{.*?\n\}\n*', '', css_content, flags=re.DOTALL)
css_content = re.sub(r'\.hero-profile-img \{.*?\n\}\n*', '', css_content, flags=re.DOTALL)

banner_css = '''
.hero-banner {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 60vh;
  min-height: 400px;
  background: url('../images/kru-pu.jpg') center/cover no-repeat;
  z-index: 0;
  opacity: 0.4;
  -webkit-mask-image: linear-gradient(to bottom, rgba(0,0,0,1) 10%, rgba(0,0,0,0) 100%);
  mask-image: linear-gradient(to bottom, rgba(0,0,0,1) 10%, rgba(0,0,0,0) 100%);
}
'''
if 'hero-banner' not in css_content:
    css_content = css_content.replace('.hero-bg {', banner_css + '\n.hero-bg {')

with open(css_file, 'w', encoding='utf-8') as f:
    f.write(css_content)
print('Updated to banner')
