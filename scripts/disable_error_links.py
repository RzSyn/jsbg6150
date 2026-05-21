import re

html_file = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\index.html'
with open(html_file, 'r', encoding='utf-8') as f:
    html = f.read()

paths_to_disable = [
    'pages/activities/donate-aluminium.html',
    'pages/activities/donate-hair.html',
    'pages/flash/actionscript-rect.html',
    'pages/flash/action-script-rect.html',
    'pages/flash/draw-face.html',
    'pages/flash/frame-by-frame.html',
    'pages/joomla/breadcrumb.html'
]

def disable_link(match):
    href = match.group(1)
    inner_text = match.group(2)
    if href in paths_to_disable:
        if '(ไม่ทำงาน!)' not in inner_text:
            inner_text = f'{inner_text} <span style="color:#ef4444; font-size:11px; margin-left:4px;">(ไม่ทำงาน!)</span>'
        return f'<a class="detail-item" href="#">{inner_text}</a>'
    return match.group(0)

new_html = re.sub(r'<a class="detail-item" href="([^"]+)">([\s\S]*?)</a>', disable_link, html)

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(new_html)

print('Disabled the placeholder error links in index.html')
