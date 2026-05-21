import os
from bs4 import BeautifulSoup

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
html_files = []
for root, _, files in os.walk(base_dir):
    for f in files:
        if f.endswith('.html'):
            html_files.append(os.path.join(root, f))

files_modified = 0
links_removed = 0

for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    soup = BeautifulSoup(content, 'html.parser')
    modified = False
    
    # Find all <a> tags that have class broken-link or contain new-web-warning
    to_remove = []
    for a in soup.find_all('a'):
        classes = a.get('class', [])
        if 'broken-link' in classes:
            to_remove.append(a)
        elif a.find('span', class_='new-web-warning'):
            to_remove.append(a)
            
    if to_remove:
        for a in to_remove:
            a.decompose()  # completely remove the tag and its contents
            links_removed += 1
        
        # Add the banner at the top of the content
        # We will try to find a good place. Usually .main-content, .content, or just inside body after .hero
        banner = soup.new_tag('div', attrs={'class': 'broken-link-alert'})
        banner.string = '⚠️ เว็บที่ใช้การไม่ได้ได้ถูกนำออก'
        
        main_content = soup.find(class_='main-content')
        if main_content:
            main_content.insert(0, banner)
        else:
            container = soup.find(class_='container')
            if container:
                container.insert(0, banner)
            else:
                body = soup.find('body')
                if body:
                    body.insert(0, banner)
                    
        modified = True
        
    if modified:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(str(soup))
        files_modified += 1

print(f"Removed {links_removed} broken links across {files_modified} files.")
