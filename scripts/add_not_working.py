import re

html_file = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\index.html'
with open(html_file, 'r', encoding='utf-8') as f:
    html = f.read()

def add_not_working(match):
    inner_html = match.group(1)
    if '(ไม่ทำงาน!)' in inner_html:
        return match.group(0)
    return f'<a class="detail-item" href="#">{inner_html} <span style="color:#ef4444; font-size:11px; margin-left:4px;">(ไม่ทำงาน!)</span></a>'

new_html = re.sub(r'<a class="detail-item" href="#">([\s\S]*?)</a>', add_not_working, html)

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(new_html)

print('Updated empty links successfully.')
