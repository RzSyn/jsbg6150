import os
import re
import urllib.request
import sys
import time

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot"
PAGES_DIR = os.path.join(BASE_DIR, "pages")
LOCAL_IMG_DIR = os.path.join(BASE_DIR, "images", "lessons")
os.makedirs(LOCAL_IMG_DIR, exist_ok=True)

def safe_filename(url):
    """Convert a URL to a safe local filename."""
    name = re.sub(r'[^a-zA-Z0-9._-]', '_', url.split('/')[-1].split('?')[0])
    if not name or len(name) < 3:
        name = re.sub(r'[^a-zA-Z0-9._-]', '_', url)[-60:]
    # ensure has extension
    if '.' not in name[-6:]:
        name += '.jpg'
    return name

def download_image(url, dest_path):
    if os.path.exists(dest_path):
        return True
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
        with open(dest_path, 'wb') as f:
            f.write(data)
        return True
    except Exception as e:
        print(f"  Failed to download {url[:80]}: {e}")
        return False

# Gather all HTML files
html_files = []
for root, dirs, files in os.walk(PAGES_DIR):
    for f in files:
        if f.endswith('.html'):
            html_files.append(os.path.join(root, f))

print(f"Found {len(html_files)} lesson HTML files")

total_fixed = 0
total_failed = 0

for html_path in html_files:
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find all Wayback image URLs
    wayback_imgs = re.findall(r'src="(https://web\.archive\.org[^"]+)"', content)
    if not wayback_imgs:
        continue

    modified = content
    changed = False

    for img_url in wayback_imgs:
        filename = safe_filename(img_url)
        dest_path = os.path.join(LOCAL_IMG_DIR, filename)

        # Calculate relative path from HTML file to images/lessons/
        rel_depth = html_path.replace(BASE_DIR + os.sep, '').count(os.sep)
        rel_prefix = '../' * rel_depth
        local_src = rel_prefix + 'images/lessons/' + filename

        print(f"Downloading: {filename}")
        ok = download_image(img_url, dest_path)
        if ok:
            modified = modified.replace(f'src="{img_url}"', f'src="{local_src}"')
            changed = True
            total_fixed += 1
        else:
            total_failed += 1

        time.sleep(0.3)

    if changed:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(modified)
        print(f"  Updated: {os.path.basename(html_path)}")

print(f"\nDone! Fixed {total_fixed} images, failed {total_failed}.")
