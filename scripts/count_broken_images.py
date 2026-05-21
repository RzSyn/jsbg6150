import os, re

base = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\pages'
img_count = 0
broken_images = []

for root, dirs, files in os.walk(base):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as file:
                content = file.read()
            imgs = re.findall(r'<img[^>]*src=[\"\'](https?://web\.archive\.org/web/[^\"\']+)[\"\'][^>]*>', content)
            if imgs:
                img_count += len(imgs)
                broken_images.append((p, len(imgs)))

print(f'Total broken images found: {img_count} across {len(broken_images)} files.')
