import os
import re
from bs4 import BeautifulSoup
import requests
import concurrent.futures

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
html_files = []
for root, _, files in os.walk(base_dir):
    for f in files:
        if f.endswith('.html'):
            html_files.append(os.path.join(root, f))

# 1. Collect all unique urls to check
urls_to_check = set()
files_with_wayback = []

for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    if 'web.archive.org' in content:
        files_with_wayback.append(fpath)
        soup = BeautifulSoup(content, 'html.parser')
        for a in soup.find_all('a', href=True):
            href = a['href']
            if 'web.archive.org' in href:
                match = re.search(r'https?://web\.archive\.org/web/\d+/(https?://.*)', href)
                if match:
                    original_url = match.group(1)
                    if 'jsbg.joseph.ac.th' not in original_url and 'joseph.ac.th' not in original_url:
                        urls_to_check.add(original_url)

print(f"Found {len(urls_to_check)} unique external URLs to check.")

# 2. Check URLs
url_status = {}
def check_url(url):
    try:
        r = requests.head(url, timeout=5, allow_redirects=True)
        if r.status_code >= 400:
            # try GET just in case HEAD is blocked
            r = requests.get(url, timeout=5, allow_redirects=True, stream=True)
        return r.status_code < 400
    except:
        return False

print("Checking URLs...")
with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
    future_to_url = {executor.submit(check_url, url): url for url in urls_to_check}
    for future in concurrent.futures.as_completed(future_to_url):
        url = future_to_url[future]
        try:
            status = future.result()
        except Exception:
            status = False
        url_status[url] = status

print("Finished checking URLs. Now modifying HTML files...")

# 3. Modify files
for fpath in files_with_wayback:
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    soup = BeautifulSoup(content, 'html.parser')
    modified = False
    for a in soup.find_all('a', href=True):
        href = a['href']
        if 'web.archive.org' in href:
            match = re.search(r'https?://web\.archive\.org/web/\d+/(https?://.*)', href)
            if match:
                original_url = match.group(1)
                
                # Rule 1: Joseph School
                if 'jsbg.joseph.ac.th' in original_url or 'joseph.ac.th' in original_url:
                    a['href'] = 'http://joseph.ac.th'
                    # create warning span
                    warning = soup.new_tag('span', attrs={'class': 'new-web-warning'})
                    warning.string = ' (ข้อมูลอาจไม่มีเพราะเป็นเว็บใหม่)'
                    a.append(warning)
                    modified = True
                
                # Rule 2 & 3: Other external URLs
                else:
                    is_alive = url_status.get(original_url, False)
                    a['href'] = original_url
                    if not is_alive:
                        # add class broken-link
                        classes = a.get('class', [])
                        if 'broken-link' not in classes:
                            classes.append('broken-link')
                        a['class'] = classes
                        warning = soup.new_tag('span', attrs={'class': 'broken-link'})
                        warning.string = ' (ลิงค์ไม่สามารถใช้งานได้)'
                        a.append(warning)
                    modified = True

    if modified:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(str(soup))

print("All files updated successfully.")
