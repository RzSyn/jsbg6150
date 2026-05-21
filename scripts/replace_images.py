import os, re

base = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\pages'

def get_keyword(path):
    path = path.lower()
    if r'\cpp' in path or 'cpp' in path: return 'programming,code'
    if r'\html' in path or 'html' in path: return 'website,design'
    if r'\flash' in path or 'flash' in path: return 'animation,graphic'
    if r'\joomla' in path or 'joomla' in path: return 'website,laptop'
    if r'prosthetic' in path: return 'hospital,care'
    if r'award' in path: return 'award,teacher'
    if r'donate' in path: return 'recycle,cans'
    if r'\media' in path: return 'chart,infographic'
    return 'education,school'

img_id = 1

def replace_img(match):
    global img_id
    img_id += 1
    # We use global keyword via closure from the loop
    return f'src="https://loremflickr.com/600/400/{current_keyword}?lock={img_id}"'

count_files = 0
count_imgs = 0

for root, dirs, files in os.walk(base):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            current_keyword = get_keyword(p)
            with open(p, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # Find how many matches first
            matches = re.findall(r'src=[\"\']https?://web\.archive\.org/web/[^\"\']+[\"\']', content)
            if matches:
                new_content = re.sub(r'src=[\"\']https?://web\.archive\.org/web/[^\"\']+[\"\']', replace_img, content)
                with open(p, 'w', encoding='utf-8') as wfile:
                    wfile.write(new_content)
                count_files += 1
                count_imgs += len(matches)

print(f'Replaced {count_imgs} images across {count_files} files with placeholder images.')
