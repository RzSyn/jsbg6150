import os, re

base_dir = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
pages_dir = os.path.join(base_dir, 'pages')
index_file = os.path.join(base_dir, 'index.html')

explicitly_broken = {
    r'pages\activities\award-school.html',
    r'pages\activities\award-education.html',
    r'pages\activities\project-eval.html',
    r'pages\media\quiz.html',
    r'pages\media\digital-media.html',
    r'pages\media\infographic.html',
    r'pages\media\elearning.html'
}

all_broken_files = set(explicitly_broken)

def strip_tags(text):
    return re.sub(r'<[^>]+>', '', text)

def process_page(file_path):
    rel_path = os.path.relpath(file_path, base_dir)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if page has placehold.co images
    has_images = bool(re.search(r'<img[^>]*src=[\"\']https?://placehold\.co[^\"\']+[\"\'][^>]*>', content))
    
    # Extract content text to evaluate if comprehensible
    content_card_match = re.search(r'<div class="content-card">(.*?)</div>', content, re.DOTALL)
    text_length = 0
    if content_card_match:
        text_length = len(strip_tags(content_card_match.group(1)).strip())
    
    is_broken = rel_path in all_broken_files
    
    # If it relies on images and has very little text, mark it broken
    if has_images and text_length < 250:
        is_broken = True
        all_broken_files.add(rel_path)
    
    modified = False
    new_content = content
    
    if is_broken:
        # Mark title with (ไม่ทำงาน!)
        if '(ไม่ทำงาน!)' not in new_content:
            new_content = re.sub(
                r'(<h1 class="lesson-title">.*?)(</h1>)', 
                r'\1 <span style="color:#ef4444; font-size:18px;">(ไม่ทำงาน!)</span>\2', 
                new_content
            )
            modified = True
            
    if has_images:
        # Remove placeholder image and replace with text
        replacement_text = r'<span style="color:#f59e0b; font-size:14px; font-style:italic; display:inline-block; margin: 10px 0;">(นำภาพออกเพราะมีปัญหา)</span>'
        new_content = re.sub(r'<img[^>]*src=[\"\']https?://placehold\.co[^\"\']+[\"\'][^>]*>', replacement_text, new_content)
        modified = True
        
    if modified:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)

# 1. Process all pages
for root, dirs, files in os.walk(pages_dir):
    for f in files:
        if f.endswith('.html'):
            process_page(os.path.join(root, f))

# 2. Update index.html links
with open(index_file, 'r', encoding='utf-8') as f:
    index_content = f.read()

index_modified = False
for broken_rel_path in all_broken_files:
    # Convert windows path to web path
    web_path = broken_rel_path.replace('\\', '/')
    
    # Find link pointing to this path and append (ไม่ทำงาน!)
    # Pattern: <a ... href="web_path">...</a>
    pattern = rf'(<a[^>]*href=[\"\']{re.escape(web_path)}[\"\'][^>]*>.*?(?:</span>)?.*?)(</a>)'
    
    def replacer(match):
        inner = match.group(1)
        if '(ไม่ทำงาน!)' in inner:
            return match.group(0)
        return inner + ' <span style="color:#ef4444; font-size:11px; margin-left:4px;">(ไม่ทำงาน!)</span>' + match.group(2)
    
    new_index, num_subs = re.subn(pattern, replacer, index_content, flags=re.DOTALL)
    if num_subs > 0 and index_content != new_index:
        index_content = new_index
        index_modified = True

if index_modified:
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(index_content)

print(f"Processed {len(all_broken_files)} broken files.")
