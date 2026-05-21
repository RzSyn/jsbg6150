import os

base = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\pages'
count = 0
for root, dirs, files in os.walk(base):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as file:
                content = file.read()
            if 'href="/web/' in content:
                new_content = content.replace('href="/web/', 'href="https://web.archive.org/web/')
                with open(p, 'w', encoding='utf-8') as wfile:
                    wfile.write(new_content)
                count += 1
print(f'Fixed absolute Wayback links in {count} files.')
