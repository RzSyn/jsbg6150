import os, re
base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\pages'

count = 0
for root, dirs, files in os.walk(base_dir):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # 1. Fix CSS variables
            new_content = content.replace('var(--bg-body)', 'var(--bg-primary)')
            
            # 2. Remove Joomla buttonheadings (PDF, Print, Email buttons)
            new_content = re.sub(r'<td[^>]*class=[\"\']buttonheading[\"\'][^>]*>.*?</td>', '', new_content, flags=re.DOTALL | re.IGNORECASE)
            
            # 3. Clean any stray (นำภาพออกเพราะมีปัญหา)
            new_content = new_content.replace('(นำภาพออกเพราะมีปัญหา)', '')
            new_content = new_content.replace('(ไม่ทำงาน!)', '')
            
            if new_content != content:
                with open(p, 'w', encoding='utf-8') as wfile:
                    wfile.write(new_content)
                count += 1

print(f"Fixed theme and tags in {count} files.")
