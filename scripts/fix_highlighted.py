import os, re

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
backup_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot_backup'
index_file = os.path.join(base_dir, 'index.html')
backup_index = os.path.join(backup_dir, 'index.html')

# 1. Restore the user's highlighted items in index.html
highlighted_terms = [
    "Algorithm และการเขียนโปรแกรม",
    "ประวัติภาษา C , C\+\+",
    "การเขียนโปรแกรมภาษา C",
    "แบบฝึกหัด โครงสร้างภาษาซี",
    "วิธีการกำหนดค่าให้แก่ตัวแปร",
    "การแสดงผลและการรับข้อมูล",
    "คำสั่ง if , if else",
    "คำสั่ง nested if",
    "การแก้โจทย์ปัญหา"
]

with open(index_file, 'r', encoding='utf-8') as f:
    index_content = f.read()

if os.path.exists(backup_index):
    with open(backup_index, 'r', encoding='utf-8') as f:
        backup_content = f.read()
else:
    backup_content = ""

for term in highlighted_terms:
    # Remove (ไม่ทำงาน!) and disabled styles for this term in index.html
    # Find the <a> tag containing this term
    pattern = rf'(<a[^>]*>.*?{term}.*?</a>)'
    
    def replacer(match):
        a_tag = match.group(1)
        # Remove (ไม่ทำงาน!)
        a_tag = re.sub(r'<span[^>]*>\(ไม่ทำงาน!\)</span>', '', a_tag)
        # Remove pointer-events
        a_tag = re.sub(r'style=[\"\'][^\"\']*pointer-events:\s*none[^\"\']*[\"\']', '', a_tag)
        # If href="#", try to restore from backup
        if 'href="#"' in a_tag and backup_content:
            # Find the same term in backup and extract href
            backup_match = re.search(rf'<a[^>]*href=[\"\']([^\"\']+)[\"\'][^>]*>.*?{term}.*?</a>', backup_content)
            if backup_match:
                orig_href = backup_match.group(1)
                a_tag = a_tag.replace('href="#"', f'href="{orig_href}"')
        return a_tag

    index_content = re.sub(pattern, replacer, index_content, flags=re.DOTALL)

with open(index_file, 'w', encoding='utf-8') as f:
    f.write(index_content)

# 2. Fix the theme (white backgrounds) in all pages
for root, dirs, files in os.walk(os.path.join(base_dir, 'pages')):
    for file in files:
        if file.endswith('.html'):
            p = os.path.join(root, file)
            with open(p, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Remove white backgrounds
            new_content = re.sub(r'bgcolor=[\"\']#ffffff[\"\']', '', content, flags=re.IGNORECASE)
            new_content = re.sub(r'bgcolor=[\"\']white[\"\']', '', new_content, flags=re.IGNORECASE)
            new_content = re.sub(r'bgcolor=[\"\']#f0f0f0[\"\']', '', new_content, flags=re.IGNORECASE)
            new_content = re.sub(r'background-color:\s*(?:#ffffff|white|#f0f0f0|#fff)\s*;?', '', new_content, flags=re.IGNORECASE)
            new_content = re.sub(r'background:\s*(?:#ffffff|white|#f0f0f0|#fff)\s*;?', '', new_content, flags=re.IGNORECASE)

            # Also remove any (ไม่ทำงาน!) from the pages themselves just in case
            new_content = new_content.replace('(ไม่ทำงาน!)', '')
            
            if new_content != content:
                with open(p, 'w', encoding='utf-8') as wfile:
                    wfile.write(new_content)

print("Restored highlighted links and fixed white backgrounds.")
