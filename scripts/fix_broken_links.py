import os, re

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
index_file = os.path.join(base_dir, 'index.html')

false_positives = [
    r'pages\activities\paint.html',
    r'pages\joomla\youtube.html'
]

actually_broken = [
    r'pages\activities\award-education.html',
    r'pages\activities\award-school.html',
    r'pages\activities\project-eval.html',
    r'pages\flash\popup.html',
    r'pages\joomla\search.html',
    r'pages\media\assignments.html',
    r'pages\media\digital-media.html',
    r'pages\media\elearning.html',
    r'pages\media\infographic.html',
    r'pages\media\quiz.html'
]

# 1. Fix the false positive files themselves
for fp in false_positives:
    path = os.path.join(base_dir, fp)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove the (ไม่ทำงาน!) mark
    new_content = re.sub(r'\s*<span style="color:#ef4444; font-size:18px;">\(ไม่ทำงาน!\)</span>', '', content)
    
    if content != new_content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)

# 2. Update index.html
with open(index_file, 'r', encoding='utf-8') as f:
    index_content = f.read()

# Fix false positives in index.html
for fp in false_positives:
    web_path = fp.replace('\\', '/')
    pattern = rf'(<a[^>]*href=[\"\']{re.escape(web_path)}[\"\'][^>]*>.*?)(\s*<span style="color:#ef4444; font-size:11px; margin-left:4px;">\(ไม่ทำงาน!\)</span>)(.*?(?:</span>)?.*?)(</a>)'
    index_content = re.sub(pattern, r'\1\3\4', index_content, flags=re.DOTALL)

# Make actually broken links unclickable in index.html
for ab in actually_broken:
    web_path = ab.replace('\\', '/')
    pattern = rf'(<a[^>]*)(href=[\"\']{re.escape(web_path)}[\"\'])([^>]*>)'
    
    def unclick_replacer(match):
        # Prevent multiple pointer-events additions
        if 'pointer-events: none' in match.group(1) or 'pointer-events: none' in match.group(3):
            return match.group(0)
        
        # We need to add style="..." and replace href
        # To avoid breaking existing styles, let's just insert an inline style and change href
        g1 = match.group(1)
        g3 = match.group(3)
        return g1 + 'href="#" style="pointer-events: none; opacity: 0.6;" ' + g3
        
    index_content = re.sub(pattern, unclick_replacer, index_content)

with open(index_file, 'w', encoding='utf-8') as f:
    f.write(index_content)

print("Fixed false positives and made broken links unclickable.")
