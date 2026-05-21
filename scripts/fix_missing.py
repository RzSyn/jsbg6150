import sys
import urllib.request
import re
from bs4 import BeautifulSoup
import os
import time

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot"
INDEX_PATH = os.path.join(BASE_DIR, "index.html")
WAYBACK_URL = "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/"

# Manual URL mappings for lessons that couldn't be auto-matched
MANUAL_MAPPINGS = {
    "Frame by Frame": {
        "href": "pages/flash/frame-by-frame.html",
        "url": "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&id=63&Itemid=64"
    },
    "วาดหน้าคน (วงกลม+เส้น)": {
        "href": "pages/flash/draw-face.html",
        "url": "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&id=64&Itemid=65"
    },
    "สร้างสี่เหลี่ยมด้วย Action Script": {
        "href": "pages/flash/actionscript-rect.html",
        "url": "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&id=79&Itemid=83"
    },
    "แสดงเส้นทางเดินของเว็บ": {
        "href": "pages/joomla/breadcrumb.html",
        "url": "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&id=34&Itemid=45"
    },
    "บริจาคอลูมิเนียมทำขาเทียม": {
        "href": "pages/activities/donate-aluminium.html",
        "url": "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&id=14&Itemid=104"
    },
    "บริจาคเส้นผม ผู้ป่วยมะเร็ง": {
        "href": "pages/activities/donate-hair.html",
        "url": "https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&id=15&Itemid=105"
    },
}

def fetch_html(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=20) as response:
            return response.read().decode('utf-8', errors='replace')
    except Exception as e:
        print(f"  Error: {e}")
        return None

def build_page(title, index_path, article_content):
    article_content = re.sub(r'src="(/web/[^"]+)"', r'src="https://web.archive.org\1"', article_content)
    article_content = re.sub(r'src="(images/[^"]+)"', r'src="https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/\1"', article_content)
    return f"""<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} — ครูปู · Kru Pu</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
        body{{background:#0a0a0f;color:#e2e8f0;font-family:'Sarabun','Inter',sans-serif;font-size:16px;line-height:1.8;min-height:100vh}}
        .orb{{position:fixed;border-radius:50%;filter:blur(80px);pointer-events:none;z-index:0}}
        .orb-1{{width:400px;height:400px;background:rgba(124,58,237,0.15);top:-100px;right:-100px}}
        .orb-2{{width:300px;height:300px;background:rgba(37,99,235,0.12);bottom:100px;left:-80px}}
        .topbar{{position:sticky;top:0;z-index:100;background:rgba(10,10,15,0.85);backdrop-filter:blur(16px);border-bottom:1px solid rgba(255,255,255,0.07);padding:0 24px;display:flex;align-items:center;gap:16px;height:60px}}
        .topbar-brand{{display:flex;align-items:center;gap:10px;text-decoration:none}}
        .topbar-logo{{width:32px;height:32px;border-radius:8px;background:linear-gradient(135deg,#7c3aed,#2563eb);display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:800;color:#fff}}
        .topbar-name{{font-size:14px;font-weight:600;color:#f1f5f9}}
        .topbar-sep{{color:rgba(255,255,255,0.2);font-size:18px}}
        .topbar-lesson{{font-size:14px;color:#a78bfa;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:400px}}
        .back-btn{{margin-left:auto;display:inline-flex;align-items:center;gap:6px;padding:7px 16px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.1);border-radius:100px;color:#94a3b8;font-size:13px;text-decoration:none;transition:all 0.2s ease;white-space:nowrap}}
        .back-btn:hover{{background:rgba(124,58,237,0.2);border-color:rgba(124,58,237,0.4);color:#a78bfa}}
        .page-wrap{{position:relative;z-index:1;max-width:860px;margin:48px auto;padding:0 20px 80px}}
        .lesson-header{{background:linear-gradient(135deg,rgba(124,58,237,0.15),rgba(37,99,235,0.1));border:1px solid rgba(124,58,237,0.25);border-radius:20px;padding:36px 40px;margin-bottom:32px}}
        .lesson-tag{{display:inline-block;font-size:11px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#a78bfa;background:rgba(124,58,237,0.15);border:1px solid rgba(124,58,237,0.3);padding:4px 12px;border-radius:100px;margin-bottom:14px}}
        .lesson-title{{font-size:28px;font-weight:700;color:#f1f5f9;line-height:1.3}}
        .content-card{{background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);border-radius:20px;padding:40px}}
        .content-card p{{margin-bottom:1.1em;color:#cbd5e1}}
        .content-card h1,.content-card h2,.content-card h3,.content-card h4,.content-card h5{{color:#a78bfa;font-weight:700;margin:1.4em 0 0.5em;line-height:1.4}}
        .content-card h1{{font-size:22px}}.content-card h2{{font-size:20px}}.content-card h3{{font-size:18px}}
        .content-card a{{color:#60a5fa}}.content-card a:hover{{color:#a78bfa}}
        .content-card img{{max-width:100%;height:auto;border-radius:10px;border:1px solid rgba(255,255,255,0.08);margin:12px 0}}
        .content-card table{{width:100%;border-collapse:collapse;margin:16px 0}}
        .content-card td,.content-card th{{padding:10px 14px;border:1px solid rgba(255,255,255,0.08)!important;background:transparent!important;color:#cbd5e1!important;font-family:'Sarabun',sans-serif!important}}
        .content-card strong{{color:#f1f5f9}}
        .content-card font{{color:inherit!important;font-family:inherit!important;font-size:inherit!important}}
        .content-card span{{color:inherit!important}}
        .content-card .buttonheading{{display:none}}
        .content-card .createdate,.content-card .modifydate,.content-card .small{{font-size:12px;color:#475569!important}}
        .lesson-footer{{margin-top:48px;padding-top:24px;border-top:1px solid rgba(255,255,255,0.07);display:flex;justify-content:center}}
        .footer-back{{display:inline-flex;align-items:center;gap:8px;padding:12px 28px;background:linear-gradient(135deg,#7c3aed,#2563eb);border-radius:100px;color:#fff;font-weight:600;font-size:14px;text-decoration:none;transition:opacity 0.2s}}
        .footer-back:hover{{opacity:0.85}}
    </style>
</head>
<body>
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    <header class="topbar">
        <a class="topbar-brand" href="{index_path}">
            <div class="topbar-logo">KP</div>
            <span class="topbar-name">ครูปู</span>
        </a>
        <span class="topbar-sep">/</span>
        <span class="topbar-lesson">{title}</span>
        <a class="back-btn" href="{index_path}">← หน้าหลัก</a>
    </header>
    <div class="page-wrap">
        <div class="lesson-header">
            <div class="lesson-tag">📖 บทเรียน</div>
            <h1 class="lesson-title">{title}</h1>
        </div>
        <div class="content-card">{article_content}</div>
        <div class="lesson-footer">
            <a class="footer-back" href="{index_path}">← กลับไปหน้าหลัก</a>
        </div>
    </div>
</body>
</html>"""

def main():
    saved = 0
    for title, info in MANUAL_MAPPINGS.items():
        print(f"\nFetching: {title}")
        html = fetch_html(info['url'])
        if not html:
            # Try alternative timestamps
            for ts in ['20181201', '20180601', '20190201']:
                alt_url = info['url'].replace('20190106195251', ts + '000000')
                print(f"  Retrying with timestamp {ts}...")
                html = fetch_html(alt_url)
                if html:
                    break
        
        if not html:
            print(f"  Could not fetch. Creating placeholder.")
            article_content = f"<p style='color:#f59e0b'>⚠️ ไม่สามารถโหลดเนื้อหาบทเรียนนี้จากเซิร์ฟเวอร์ archive ได้ กรุณาลองใหม่อีกครั้งในภายหลัง</p>"
        else:
            soup = BeautifulSoup(html, 'html.parser')
            tables = soup.find_all('table', class_='contentpaneopen')
            article_content = ''.join(str(t) for t in tables)
            if not article_content:
                div = soup.find('div', class_='article-content')
                article_content = str(div) if div else "<p>เนื้อหาอยู่ระหว่างการจัดเตรียม</p>"

        out_path = os.path.join(BASE_DIR, info['href'].replace('/', os.sep))
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        
        depth = info['href'].count('/')
        index_path = '../' * depth + 'index.html'
        
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(build_page(title, index_path, article_content))
        
        print(f"  Saved: {out_path}")
        saved += 1
        time.sleep(1.5)

    print(f"\nDone! Saved {saved} missing lesson files.")

if __name__ == "__main__":
    main()
