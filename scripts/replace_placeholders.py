import os, re
import urllib.parse

base = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\pages'

count_files = 0
count_imgs = 0

def get_text(path):
    path = path.lower()
    if r'\cpp' in path or 'cpp' in path: return 'C++ Lesson Image'
    if r'\html' in path or 'html' in path: return 'HTML Lesson Image'
    if r'\flash' in path or 'flash' in path: return 'Flash Lesson Image'
    if r'\joomla' in path or 'joomla' in path: return 'Joomla Lesson Image'
    if r'prosthetic' in path: return 'Prosthetic Leg Project'
    if r'award' in path: return 'Award & Portfolio'
    if r'donate' in path: return 'Aluminium Donation'
    if r'\media' in path: return 'Media & Infographic'
    return 'Lesson Image'

for root, dirs, files in os.walk(base):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            text = get_text(p)
            encoded_text = urllib.parse.quote(text + '\n(Unavailable)')
            
            with open(p, 'r', encoding='utf-8') as file:
                content = file.read()
            
            matches = re.findall(r'src=[\"\']https?://loremflickr\.com/[^\"\']+[\"\']', content)
            if matches:
                # Replace loremflickr with placehold.co
                replacement = f'src=\"https://placehold.co/600x400/1e1e2e/a78bfa?text={encoded_text}\"'
                new_content = re.sub(r'src=[\"\']https?://loremflickr\.com/[^\"\']+[\"\']', replacement, content)
                with open(p, 'w', encoding='utf-8') as wfile:
                    wfile.write(new_content)
                count_files += 1
                count_imgs += len(matches)

print(f'Replaced {count_imgs} images across {count_files} files with UI placeholders.')
