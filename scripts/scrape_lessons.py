import os
import urllib.request
import re
from bs4 import BeautifulSoup
import time
import sys

# Fix encoding issue for printing Thai characters on Windows
if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot"
INDEX_PATH = os.path.join(BASE_DIR, "index.html")
WAYBACK_URL = "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/"

def fetch_html(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8', errors='replace')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def normalize_text(text):
    text = re.sub(r'\s+', ' ', text).strip()
    return text.lower()

def main():
    print("Parsing index.html...")
    with open(INDEX_PATH, 'r', encoding='utf-8') as f:
        local_soup = BeautifulSoup(f.read(), 'html.parser')
    
    local_links = local_soup.find_all('a', class_='detail-item')
    local_targets = []
    for link in local_links:
        href = link.get('href')
        if not href or href == "#" or href.startswith("http"):
            continue
        
        # Extract text without the span numbers if possible
        span_num = link.find('span', class_='detail-num')
        if span_num:
            span_num.decompose()
        span_icon = link.find('span', class_='detail-link-icon')
        if span_icon:
            span_icon.decompose()
        
        text = link.get_text().strip()
        local_targets.append({'href': href, 'text': text})
    
    print(f"Found {len(local_targets)} local targets.")
    
    print("Fetching Wayback homepage...")
    wayback_html = fetch_html(WAYBACK_URL)
    if not wayback_html:
        return
    
    wayback_soup = BeautifulSoup(wayback_html, 'html.parser')
    menu_links = wayback_soup.find_all('a', class_='mainlevel')
    menu_links += wayback_soup.find_all('a', class_='sublevel')
    
    # Some links might just be in content
    content_links = wayback_soup.find_all('a')
    all_wb_links = []
    for a in content_links:
        href = a.get('href')
        text = a.get_text().strip()
        if href and 'index.php?option=com_content' in href and text:
            # Resolve relative URLs
            if href.startswith('/web/'):
                href = 'https://web.archive.org' + href
            elif href.startswith('index.php'):
                href = WAYBACK_URL + href
            all_wb_links.append({'href': href, 'text': text})

    # Match links
    mapped_count = 0
    for target in local_targets:
        t_text = normalize_text(target['text'])
        best_match = None
        
        # Exact/Substring match
        for wb in all_wb_links:
            wb_text = normalize_text(wb['text'])
            if t_text in wb_text or wb_text in t_text:
                best_match = wb
                break
        
        # If no match, try harder heuristics or skip
        if not best_match:
            # Fallback mappings for some tricky ones
            if "ภาษา html พื้นฐาน" in t_text: best_match = next((w for w in all_wb_links if "01 ภาษา html" in normalize_text(w['text'])), None)
            if "การเติมสีสันให้เอกสาร" in t_text: best_match = next((w for w in all_wb_links if "02 การเติมสีสัน" in normalize_text(w['text'])), None)
            if "รูปภาพลงในเว็บ" in t_text: best_match = next((w for w in all_wb_links if "05" in normalize_text(w['text']) and "รูปภาพ" in normalize_text(w['text'])), None)
            
            # just print warning
            if not best_match:
                print(f"Warning: Could not match local link: {target['text']}")
                continue
        
        print(f"Mapping: {target['text']} -> {best_match['text']}")
        
        # Fetch actual content
        print(f"  Fetching: {best_match['href']}")
        page_html = fetch_html(best_match['href'])
        if not page_html: continue
        
        page_soup = BeautifulSoup(page_html, 'html.parser')
        
        # Extract main article tables
        tables = page_soup.find_all('table', class_='contentpaneopen')
        article_content = ""
        for t in tables:
            article_content += str(t)
            
        if not article_content:
            # Maybe inside a div
            div = page_soup.find('div', class_='article-content')
            if div: article_content = str(div)
            else: article_content = "<h2>Content not found, but file created.</h2>"
            
        # Wrap in template
        # Need to fix image paths from wayback
        article_content = re.sub(r'src="(/web/[^"]+)"', r'src="https://web.archive.org\1"', article_content)
        article_content = re.sub(r'src="(images/[^"]+)"', r'src="https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/\1"', article_content)
        
        # Determine depth for css paths
        depth = target['href'].count('/')
        css_path = "../" * depth + "css/style.css"
        index_path = "../" * depth + "index.html"
        
        template = f"""<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{target['text']} — ครูปู · Kru Pu</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

        body {{
            background: #0a0a0f;
            color: #e2e8f0;
            font-family: 'Sarabun', 'Inter', sans-serif;
            font-size: 16px;
            line-height: 1.8;
            min-height: 100vh;
        }}

        /* ---- floating orbs ---- */
        .orb {{
            position: fixed; border-radius: 50%; filter: blur(80px);
            pointer-events: none; z-index: 0;
        }}
        .orb-1 {{ width: 400px; height: 400px; background: rgba(124,58,237,0.15); top: -100px; right: -100px; }}
        .orb-2 {{ width: 300px; height: 300px; background: rgba(37,99,235,0.12); bottom: 100px; left: -80px; }}

        /* ---- top bar ---- */
        .topbar {{
            position: sticky; top: 0; z-index: 100;
            background: rgba(10,10,15,0.85);
            backdrop-filter: blur(16px);
            border-bottom: 1px solid rgba(255,255,255,0.07);
            padding: 0 24px;
            display: flex; align-items: center; gap: 16px; height: 60px;
        }}
        .topbar-brand {{ display: flex; align-items: center; gap: 10px; text-decoration: none; }}
        .topbar-logo {{
            width: 32px; height: 32px; border-radius: 8px;
            background: linear-gradient(135deg, #7c3aed, #2563eb);
            display: flex; align-items: center; justify-content: center;
            font-size: 13px; font-weight: 800; color: #fff;
        }}
        .topbar-name {{ font-size: 14px; font-weight: 600; color: #f1f5f9; }}
        .topbar-sep {{ color: rgba(255,255,255,0.2); font-size: 18px; }}
        .topbar-lesson {{ font-size: 14px; color: #a78bfa; font-weight: 500;
            white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 400px; }}
        .back-btn {{
            margin-left: auto;
            display: inline-flex; align-items: center; gap: 6px;
            padding: 7px 16px;
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 100px;
            color: #94a3b8; font-size: 13px; text-decoration: none;
            transition: all 0.2s ease; white-space: nowrap;
        }}
        .back-btn:hover {{ background: rgba(124,58,237,0.2); border-color: rgba(124,58,237,0.4); color: #a78bfa; }}

        /* ---- page layout ---- */
        .page-wrap {{
            position: relative; z-index: 1;
            max-width: 860px; margin: 48px auto;
            padding: 0 20px 80px;
        }}

        /* ---- lesson title card ---- */
        .lesson-header {{
            background: linear-gradient(135deg, rgba(124,58,237,0.15), rgba(37,99,235,0.1));
            border: 1px solid rgba(124,58,237,0.25);
            border-radius: 20px;
            padding: 36px 40px;
            margin-bottom: 32px;
        }}
        .lesson-tag {{
            display: inline-block;
            font-size: 11px; font-weight: 700; letter-spacing: 1.5px;
            text-transform: uppercase; color: #a78bfa;
            background: rgba(124,58,237,0.15);
            border: 1px solid rgba(124,58,237,0.3);
            padding: 4px 12px; border-radius: 100px;
            margin-bottom: 14px;
        }}
        .lesson-title {{
            font-size: 28px; font-weight: 700; color: #f1f5f9;
            line-height: 1.3;
        }}

        /* ---- content card ---- */
        .content-card {{
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 20px;
            padding: 40px;
        }}

        /* ---- typography overrides for Joomla content ---- */
        .content-card p {{ margin-bottom: 1.1em; color: #cbd5e1; }}
        .content-card h1, .content-card h2, .content-card h3,
        .content-card h4, .content-card h5 {{
            color: #a78bfa; font-weight: 700;
            margin: 1.4em 0 0.5em;
            line-height: 1.4;
        }}
        .content-card h1 {{ font-size: 22px; }}
        .content-card h2 {{ font-size: 20px; }}
        .content-card h3 {{ font-size: 18px; }}
        .content-card a {{ color: #60a5fa; }}
        .content-card a:hover {{ color: #a78bfa; }}
        .content-card img {{
            max-width: 100%; height: auto;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.08);
            margin: 12px 0;
        }}
        .content-card table {{
            width: 100%; border-collapse: collapse; margin: 16px 0;
        }}
        .content-card td, .content-card th {{
            padding: 10px 14px;
            border: 1px solid rgba(255,255,255,0.08) !important;
            background: transparent !important;
            color: #cbd5e1 !important;
            font-family: 'Sarabun', sans-serif !important;
        }}
        .content-card strong {{ color: #f1f5f9; }}
        /* kill all Joomla inline colour / font */
        .content-card font {{ color: inherit !important; font-family: inherit !important; font-size: inherit !important; }}
        .content-card span {{ color: inherit !important; }}
        /* hide Joomla PDF/Print/Email buttons row */
        .content-card .buttonheading {{ display: none; }}
        .content-card .createdate,
        .content-card .modifydate,
        .content-card .small {{ font-size: 12px; color: #475569 !important; }}

        /* ---- footer ---- */
        .lesson-footer {{
            margin-top: 48px;
            padding-top: 24px;
            border-top: 1px solid rgba(255,255,255,0.07);
            display: flex; justify-content: center;
        }}
        .footer-back {{
            display: inline-flex; align-items: center; gap: 8px;
            padding: 12px 28px;
            background: linear-gradient(135deg, #7c3aed, #2563eb);
            border-radius: 100px;
            color: #fff; font-weight: 600; font-size: 14px; text-decoration: none;
            transition: opacity 0.2s;
        }}
        .footer-back:hover {{ opacity: 0.85; }}
    </style>
</head>
<body>
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>

    <!-- Top navigation bar -->
    <header class="topbar">
        <a class="topbar-brand" href="{index_path}">
            <div class="topbar-logo">KP</div>
            <span class="topbar-name">ครูปู</span>
        </a>
        <span class="topbar-sep">/</span>
        <span class="topbar-lesson">{target['text']}</span>
        <a class="back-btn" href="{index_path}">← หน้าหลัก</a>
    </header>

    <div class="page-wrap">
        <!-- Lesson Header -->
        <div class="lesson-header">
            <div class="lesson-tag">📖 บทเรียน</div>
            <h1 class="lesson-title">{target['text']}</h1>
        </div>

        <!-- Lesson Content -->
        <div class="content-card">
            {article_content}
        </div>

        <!-- Footer back button -->
        <div class="lesson-footer">
            <a class="footer-back" href="{index_path}">← กลับไปหน้าหลัก</a>
        </div>
    </div>
</body>
</html>"""
        
        # Save file
        out_path = os.path.join(BASE_DIR, target['href'].replace("/", "\\"))
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(template)
        
        print(f"  Saved: {out_path}")
        mapped_count += 1
        time.sleep(1) # Be nice to Wayback machine

    print(f"Finished! Successfully mapped and saved {mapped_count} files.")

if __name__ == "__main__":
    main()
