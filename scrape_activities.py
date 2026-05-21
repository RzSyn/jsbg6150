"""
Scrape ONLY activities content from Wayback Machine archived pages and generate
styled HTML content pages for the Kru Pu website.
"""
import os, re, time, json, sys
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from html.parser import HTMLParser
import urllib.parse

# Force stdout/stderr to use UTF-8 on Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

BASE = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
BASE_URL = 'https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&'

PAGES = [
  # Activities
  ('pages/activities','award-school.html','ครูดีเด่นระดับโรงเรียน','ผลงานและกิจกรรม','🏆','#f59e0b','id=109&Itemid=109'),
  ('pages/activities','award-education.html','ครูดีเด่นระดับฝ่ายการศึกษา','ผลงานและกิจกรรม','🏆','#f59e0b','id=126&Itemid=129'),
  ('pages/activities','prosthetic-leg.html','โครงการขาเทียมพระราชทาน','ผลงานและกิจกรรม','🏆','#f59e0b','id=11&Itemid=102'),
  ('pages/activities','donate-aluminium.html','บริจาคอลูมิเนียมทำขาเทียม','ผลงานและกิจกรรม','🏆','#f59e0b','id=110&Itemid=110'),
  ('pages/activities','donate-hair.html','บริจาคเส้นผมเพื่อผู้ป่วยโรคมะเร็ง','ผลงานและกิจกรรม','🏆','#f59e0b','id=114&Itemid=114'),
  ('pages/activities','netgen.html','NetGen','ผลงานและกิจกรรม','🏆','#f59e0b','id=121&Itemid=120'),
  ('pages/activities','mos.html','MOS รอบ 2','ผลงานและกิจกรรม','🏆','#f59e0b','id=129&Itemid=132'),
  ('pages/activities','paint.html','สอนวาดรูปด้วย Paint','ผลงานและกิจกรรม','🏆','#f59e0b','id=42&Itemid=55'),
  ('pages/activities','project-eval.html','ประเมินโครงงาน','ผลงานและกิจกรรม','🏆','#f59e0b','id=116&Itemid=116'),
]

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'th,en;q=0.9',
}

def clean_html(raw, archive_url):
    raw = re.sub(r'<script[^>]*>.*?</script>', '', raw, flags=re.DOTALL|re.IGNORECASE)
    raw = re.sub(r'<style[^>]*>.*?</style>', '', raw, flags=re.DOTALL|re.IGNORECASE)
    raw = re.sub(r'<!-- BEGIN WAYBACK TOOLBAR INSERT -->.*?<!-- END WAYBACK TOOLBAR INSERT -->', '', raw, flags=re.DOTALL)
    raw = re.sub(r'<div[^>]*id="wm-ipp[^"]*"[^>]*>.*?</div>', '', raw, flags=re.DOTALL|re.IGNORECASE)

    content = ''
    body_match = re.search(r'<body[^>]*>(.*?)</body>', raw, re.DOTALL|re.IGNORECASE)
    if body_match:
        body = body_match.group(1)
        body = re.sub(r'<div[^>]*id="[^"]*(?:nav|menu|header|footer|sidebar|toolbar|breadcrumb|banner|top|bottom|pagination|tags)[^"]*"[^>]*>.*?(?=<div[^>]*(?:id|class)=)', '', body, flags=re.DOTALL|re.IGNORECASE)
        content_match = re.search(
            r'<div[^>]*class="[^"]*(?:item-page|contentpane|content-text|article|main-content)[^"]*"[^>]*>(.*?)(?=</div>\s*</div>\s*</td>|<div[^>]*class="[^"]*(?:pagination|tags|rating))',
            body, re.DOTALL|re.IGNORECASE
        )
        if content_match:
            content = content_match.group(1)
        else:
            content = body
    
    if not content:
        content = raw

    def fix_img(m):
        src = m.group(1)
        if src.startswith('http'):
            return m.group(0)
        if src.startswith('/web/'):
            return f'<img src="https://web.archive.org{src}"'
        return f'<img src="https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/{src.lstrip("/")}"'
    
    content = re.sub(r'<img[^>]*src=["\']([^"\']+)["\']', fix_img, content, flags=re.IGNORECASE)
    content = re.sub(r'<(p|div|span|td|tr|table)[^>]*>\s*</\1>', '', content)
    content = re.sub(r'\n{3,}', '\n\n', content)
    return content.strip()

def fetch_page(url):
    try:
        req = Request(url, headers=HEADERS)
        with urlopen(req, timeout=30) as resp:
            raw = resp.read()
            for enc in ['utf-8', 'tis-620', 'cp874', 'latin-1']:
                try:
                    return raw.decode(enc)
                except:
                    continue
            return raw.decode('utf-8', errors='replace')
    except Exception as e:
        print(f'  ERROR: {e}')
        return None

def extract_content(html):
    if not html:
        return None, None
    html = re.sub(r'<!-- BEGIN WAYBACK TOOLBAR.*?<!-- END WAYBACK TOOLBAR INSERT -->', '', html, flags=re.DOTALL)
    html = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.DOTALL|re.IGNORECASE)
    html = re.sub(r'<style[^>]*>.*?</style>', ' ', html, flags=re.DOTALL|re.IGNORECASE)
    
    title_match = re.search(r'<title[^>]*>([^<]+)</title>', html, re.IGNORECASE)
    title = title_match.group(1).strip() if title_match else ''
    
    m = re.search(r'<div[^>]+class="[^"]*item-page[^"]*"[^>]*>(.*?)\s*<div[^>]+class="[^"]*(?:article-info|pagination|rating|tags)', html, re.DOTALL|re.IGNORECASE)
    if m:
        return title, m.group(1).strip()
    
    m = re.search(r'<td[^>]+class="[^"]*contentpane[^"]*"[^>]*>(.*?)</td>', html, re.DOTALL|re.IGNORECASE)
    if m:
        return title, m.group(1).strip()
    
    m = re.search(r'<div[^>]+class="[^"]*(?:article[-_]content|entry[-_]content|post[-_]content)[^"]*"[^>]*>(.*?)</div>', html, re.DOTALL|re.IGNORECASE)
    if m:
        return title, m.group(1).strip()

    tds = re.findall(r'<td[^>]*>(.*?)</td>', html, re.DOTALL|re.IGNORECASE)
    if tds:
        best = max(tds, key=len)
        if len(best) > 200:
            return title, best.strip()
    
    paras = re.findall(r'<p[^>]*>.*?</p>', html, re.DOTALL|re.IGNORECASE)
    if len(paras) > 1:
        return title, '\n'.join(paras)
    
    return title, None

def fix_content_urls(content, archive_base='https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/'):
    if not content:
        return content
    
    def fix_src(m):
        tag_start, attr, src = m.group(1), m.group(2), m.group(3)
        if src.startswith('http://') or src.startswith('https://'):
            if 'web.archive.org' not in src:
                return f'{tag_start}{attr}="https://web.archive.org/web/20190106195251/{src}"'
            return m.group(0)
        if src.startswith('/web/20'):
            return f'{tag_start}{attr}="https://web.archive.org{src}"'
        if src.startswith('/'):
            return f'{tag_start}{attr}="https://web.archive.org/web/20190106195251{src}"'
        return f'{tag_start}{attr}="{archive_base}{src}"'
    
    content = re.sub(r'(<img[^>]+)(src)=["\']([^"\']+)["\']', fix_src, content, flags=re.IGNORECASE)
    content = re.sub(r'(<source[^>]+)(src)=["\']([^"\']+)["\']', fix_src, content, flags=re.IGNORECASE)
    content = re.sub(r'\s+on\w+="[^"]*"', '', content, flags=re.IGNORECASE)
    content = re.sub(r'\s+on\w+=\'[^\']*\'', '', content, flags=re.IGNORECASE)
    return content

def make_page(rel_dir, fname, title, cat, icon, color, content, archive_url):
    depth = rel_dir.count('/') + 1
    back = '../' * depth
    
    if not content:
        content_html = f'''
<div class="no-content">
  <div class="nc-icon">📄</div>
  <h3>ไม่สามารถโหลดเนื้อหาได้</h3>
  <p>กรุณาดูเนื้อหาต้นฉบับจาก Wayback Machine</p>
  <a href="{archive_url}" target="_blank" class="nc-link">เปิดต้นฉบับ ↗</a>
</div>'''
    else:
        content_html = f'<div class="lesson-body">{content}</div>'

    return f'''<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | ครูวรายุภัสร์ ปานอำพันธ์</title>
  <meta name="description" content="{title} — เว็บไซต์การเรียนการสอนของครูวรายุภัสร์ ปานอำพันธ์ โรงเรียนยอแซฟอุปถัมภ์ สามพราน">
  <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <style>
    *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
    :root{{
      --bg:#0a0a0f;--bg2:#0f0f1a;--bg3:#141424;
      --glass:rgba(255,255,255,0.05);--glass-b:rgba(255,255,255,0.09);
      --purple:{color};--accent:#a78bfa;
      --text:#f1f5f9;--text2:#94a3b8;--text3:#475569;
      --border:rgba(255,255,255,0.08);
    }}
    html{{scroll-behavior:smooth}}
    body{{font-family:'Sarabun',sans-serif;background:var(--bg);color:var(--text);line-height:1.8;min-height:100vh;}}
    ::-webkit-scrollbar{{width:5px}}::-webkit-scrollbar-thumb{{background:var(--purple);border-radius:3px}}
    
    /* === TOP BAR === */
    .topbar{{position:sticky;top:0;z-index:100;background:rgba(10,10,15,0.95);backdrop-filter:blur(20px);border-bottom:1px solid var(--border);padding:12px 32px;display:flex;align-items:center;gap:16px;flex-wrap:wrap;}}
    .back-btn{{display:flex;align-items:center;gap:7px;color:var(--accent);text-decoration:none;font-size:14px;font-weight:700;padding:7px 16px;background:rgba(124,58,237,0.1);border:1px solid rgba(124,58,237,0.2);border-radius:100px;transition:all 0.3s;white-space:nowrap}}
    .back-btn:hover{{background:rgba(124,58,237,0.22);transform:translateX(-2px)}}
    .breadcrumb{{font-size:13px;color:var(--text3);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:1}}
    .breadcrumb span{{color:{color}}}
    .src-btn{{display:flex;align-items:center;gap:7px;color:var(--text3);text-decoration:none;font-size:12px;padding:6px 14px;background:rgba(255,255,255,0.04);border:1px solid var(--border);border-radius:100px;transition:all 0.3s;margin-left:auto;white-space:nowrap}}
    .src-btn:hover{{color:var(--text2);border-color:rgba(255,255,255,0.18)}}
    
    /* === PAGE HEADER === */
    .page-header{{background:linear-gradient(135deg,rgba(10,10,15,0.8),rgba(30,10,60,0.6));border-bottom:1px solid var(--border);padding:40px 80px 32px;position:relative;overflow:hidden}}
    .page-header::before{{content:'';position:absolute;top:-60%;right:-10%;width:400px;height:400px;background:radial-gradient(circle,rgba(124,58,237,0.12),transparent 60%);pointer-events:none}}
    .ph-icon{{font-size:36px;margin-bottom:12px}}
    .ph-cat{{font-size:11px;color:var(--text3);font-weight:700;text-transform:uppercase;letter-spacing:2px;margin-bottom:8px}}
    .ph-title{{font-size:clamp(1.4rem,3vw,2.2rem);font-weight:800;line-height:1.25;background:linear-gradient(135deg,#fff 20%,{color} 80%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}}
    
    /* === CONTENT AREA === */
    .content-wrap{{max-width:900px;margin:0 auto;padding:48px 40px 80px}}
    
    /* === LESSON BODY (original content styles overridden) === */
    .lesson-body{{color:var(--text2);font-size:16px;line-height:1.9}}
    .lesson-body h1,.lesson-body h2,.lesson-body h3,.lesson-body h4{{
      color:var(--text);font-weight:700;margin:2rem 0 0.8rem;
      padding-left:14px;border-left:3px solid {color};
    }}
    .lesson-body h1{{font-size:1.8rem;border-left-width:4px}}
    .lesson-body h2{{font-size:1.4rem}}
    .lesson-body h3{{font-size:1.2rem}}
    .lesson-body p{{margin-bottom:1rem;color:var(--text2)}}
    .lesson-body strong,.lesson-body b{{color:var(--text);font-weight:700}}
    .lesson-body em,.lesson-body i{{color:{color};font-style:normal;font-weight:600}}
    
    .lesson-body a{{color:var(--accent);text-decoration:none;border-bottom:1px solid rgba(167,139,250,0.3);transition:border-color 0.2s}}
    .lesson-body a:hover{{border-color:var(--accent)}}
    
    .lesson-body ul,.lesson-body ol{{padding-left:24px;margin-bottom:1rem;}}
    .lesson-body li{{margin-bottom:0.4rem;color:var(--text2)}}
    .lesson-body li::marker{{color:{color}}}
    
    .lesson-body table{{width:100%;border-collapse:collapse;margin:1.5rem 0;font-size:14px;background:var(--glass);border-radius:12px;overflow:hidden;border:1px solid var(--border)}}
    .lesson-body th{{background:rgba(124,58,237,0.15);color:var(--text);font-weight:700;padding:12px 16px;text-align:left;border-bottom:1px solid var(--border)}}
    .lesson-body td{{padding:10px 16px;color:var(--text2);border-bottom:1px solid rgba(255,255,255,0.04)}}
    .lesson-body tr:last-child td{{border-bottom:none}}
    .lesson-body tr:hover td{{background:rgba(255,255,255,0.03)}}
    
    .lesson-body img{{max-width:100%;border-radius:12px;margin:1rem 0;border:1px solid var(--border);box-shadow:0 4px 20px rgba(0,0,0,0.4);display:block}}
    .lesson-body center{{text-align:center;margin:1rem 0}}
    .lesson-body center img{{margin:0 auto;display:inline-block}}
    
    /* Code blocks */
    .lesson-body pre,.lesson-body code{{
      font-family:'JetBrains Mono',monospace;
      background:rgba(0,0,0,0.4);
      border:1px solid rgba(255,255,255,0.08);
      border-radius:8px;
      font-size:13px;color:#e2e8f0;
    }}
    .lesson-body code{{padding:2px 8px;border-radius:4px}}
    .lesson-body pre{{padding:16px 20px;overflow-x:auto;margin:1rem 0;line-height:1.6}}
    .lesson-body pre code{{background:none;border:none;padding:0;font-size:inherit}}
    
    /* Box styles from original */
    .lesson-body .box,.lesson-body .note,.lesson-body blockquote{{
      background:rgba(124,58,237,0.08);border:1px solid rgba(124,58,237,0.2);
      border-left:3px solid {color};border-radius:8px;
      padding:16px 20px;margin:1.2rem 0;color:var(--text2)
    }}
    
    /* Font color overrides from original site */
    .lesson-body [color],[style*="color:red"],[style*="color:blue"],[style*="color:green"]{{
      /* Keep original colors but slightly adjusted for dark bg */
    }}
    .lesson-body font[color="red"]{{color:#f87171!important}}
    .lesson-body font[color="blue"]{{color:#60a5fa!important}}
    .lesson-body font[color="green"]{{color:#34d399!important}}
    .lesson-body font[color="#FF0000"]{{color:#f87171!important}}
    .lesson-body font[color="#0000FF"]{{color:#60a5fa!important}}
    .lesson-body font[color="#006600"],.lesson-body font[color="#009900"]{{color:#34d399!important}}
    .lesson-body font{{color:inherit}}
    
    /* No content */
    .no-content{{text-align:center;padding:80px 40px;color:var(--text3)}}
    .nc-icon{{font-size:64px;margin-bottom:20px;opacity:0.5}}
    .nc-link{{display:inline-flex;align-items:center;gap:8px;padding:12px 24px;background:rgba(124,58,237,0.15);border:1px solid rgba(124,58,237,0.3);border-radius:100px;color:var(--accent);text-decoration:none;font-weight:600;margin-top:16px;transition:all 0.3s}}
    .nc-link:hover{{background:rgba(124,58,237,0.25)}}
    
    /* Footer */
    .page-footer{{text-align:center;padding:24px 40px;border-top:1px solid var(--border);color:var(--text3);font-size:13px;margin-top:40px}}
    .page-footer a{{color:var(--accent);text-decoration:none}}
    
    /* Responsive */
    @media(max-width:768px){{
      .topbar,.content-wrap{{padding-left:20px;padding-right:20px}}
      .page-header{{padding:32px 20px 24px}}
      .src-btn{{display:none}}
    }}
  </style>
</head>
<body>
  
  <!-- Top Bar -->
  <div class="topbar">
    <a class="back-btn" href="{back}index.html">&#8592; กลับหน้าหลัก</a>
    <div class="breadcrumb">{cat} &rsaquo; <span>{title}</span></div>
    <a class="src-btn" href="{archive_url}" target="_blank">&#128279; ต้นฉบับ 2562</a>
  </div>
  
  <!-- Page Header -->
  <div class="page-header">
    <div class="ph-icon">{icon}</div>
    <div class="ph-cat">{cat}</div>
    <h1 class="ph-title">{title}</h1>
  </div>
  
  <!-- Content -->
  <div class="content-wrap">
    {content_html}
  </div>
  
  <!-- Footer -->
  <div class="page-footer">
    เนื้อหาจาก <a href="{archive_url}" target="_blank">jsbg.joseph.ac.th/6150</a> — ครูวรายุภัสร์ ปานอำพันธ์ &nbsp;·&nbsp; โรงเรียนยอแซฟอุปถัมภ์ สามพราน
  </div>

</body>
</html>'''

ok, failed = 0, []
for (rel_dir, fname, title, cat, icon, color, params) in PAGES:
    archive_url = BASE_URL + params
    out_dir = os.path.join(BASE, rel_dir)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, fname)
    
    print(f'Fetching: {title[:40]}...', end=' ', flush=True)
    html = fetch_page(archive_url)
    
    if html:
        _, content = extract_content(html)
        if content:
            content = fix_content_urls(content)
        page_html = make_page(rel_dir, fname, title, cat, icon, color, content, archive_url)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(page_html)
        status = 'OK' if content else 'NO-CONTENT'
        print(f'[{status}]')
        ok += 1
    else:
        page_html = make_page(rel_dir, fname, title, cat, icon, color, None, archive_url)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(page_html)
        print('[FETCH-FAILED]')
        failed.append(fname)
    
    time.sleep(1.5)

print(f'\n=== DONE ACTIVITIES ===')
print(f'Processed: {ok}/{len(PAGES)}')
