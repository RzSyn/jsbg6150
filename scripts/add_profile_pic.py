import os

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
index_file = os.path.join(base_dir, 'index.html')
css_file = os.path.join(base_dir, 'css', 'style.css')

# 1. Update index.html
with open(index_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

profile_html = """
          <div class="hero-profile-wrap">
             <img src="images/kru-pu.jpg" alt="ครูวรายุภัสร์ ปานอำพันธ์" class="hero-profile-img">
          </div>
"""
if 'hero-profile-wrap' not in html_content:
    html_content = html_content.replace('<p class="hero-school">', profile_html + '          <p class="hero-school">')
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

# 2. Update style.css
with open(css_file, 'r', encoding='utf-8') as f:
    css_content = f.read()

profile_css = """
.hero-profile-wrap {
  margin: 0 auto 24px;
  width: 150px;
  height: 150px;
  border-radius: 50%;
  padding: 4px;
  background: linear-gradient(135deg, var(--accent-purple), var(--accent-blue));
  box-shadow: var(--shadow-glow-purple);
  animation: fadeInDown 0.8s ease 0.05s both;
}

.hero-profile-img {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
  background: var(--bg-primary);
  border: 4px solid var(--bg-primary);
}
"""
if 'hero-profile-wrap' not in css_content:
    css_content = css_content.replace('.hero-school {', profile_css + '\n.hero-school {')
    with open(css_file, 'w', encoding='utf-8') as f:
        f.write(css_content)

print('Updated index.html and style.css successfully.')
