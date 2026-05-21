"""
Post-processor for Kru Pu Reboot website.
- Maps original Joomla article URLs (e.g. index.php?id=157) to local renovated pages.
- Resolves all relative and Wayback relative URLs (href, src, style background-images).
- Injects premium modern CSS styles for Joomla's JW Simple Image Gallery so they display as gorgeous grids.
"""
import os
import re
import sys

# Force UTF-8 encoding on Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

BASE = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
ARCHIVE_BASE = 'https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/'

# PAGES list mapping (from scrape_retry.py)
PAGES = [
  # HTML
  ('pages/html','pretest.html','Pretest ทดสอบก่อนเรียน','id=165'),
  ('pages/html','01-html-basics.html','01 ภาษา HTML พื้นฐาน','id=157'),
  ('pages/html','02-colors.html','02 การเติมสีสันให้เอกสาร','id=159'),
  ('pages/html','03-fonts.html','03 รูปแบบของตัวอักษร','id=160'),
  ('pages/html','04-layout.html','04 การจัดรูปแบบโฮมเพจ','id=161'),
  ('pages/html','05-images.html','05 การใส่รูปภาพลงในเว็บเพจ','id=162'),
  ('pages/html','06-links.html','06 การเชื่อมโยงข้อมูล Link','id=163'),
  ('pages/html','07-multimedia.html','07 Multimedia','id=167'),
  ('pages/html','08-table.html','08 การสร้างตาราง','id=168'),
  ('pages/html','09-list.html','09 การใช้ List','id=171'),
  ('pages/html','10-div.html','10 Div and Layout','id=170'),
  ('pages/html','11-css.html','11 CSS Styling','id=169'),
  # C++
  ('pages/cpp','ch1-algorithm.html','บทที่ 1 Algorithm และการเขียนโปรแกรม','id=95'),
  ('pages/cpp','history.html','ประวัติภาษา C, C++','id=48'),
  ('pages/cpp','advantages.html','ข้อดีของภาษา C และ C++','id=49'),
  ('pages/cpp','datatypes.html','ชนิดข้อมูล และ ตัวแปร','id=97'),
  ('pages/cpp','operators.html','ตัวดำเนินการ Operator','id=130'),
  ('pages/cpp','increment.html','ตัวดำเนินการเพิ่ม-ลด','id=105'),
  ('pages/cpp','comparison.html','เครื่องหมายเปรียบเทียบ-ตรรกะ','id=55'),
  ('pages/cpp','ch2-programming.html','บทที่ 2 การเขียนโปรแกรมภาษา C++','id=93'),
  ('pages/cpp','dev-steps.html','ขั้นตอนพัฒนาโปรแกรม C++','id=50'),
  ('pages/cpp','structure.html','โครงสร้างของโปรแกรม C++','id=51'),
  ('pages/cpp','identifier.html','Identifier ใน C++','id=47'),
  ('pages/cpp','variables.html','การประกาศตัวแปร','id=53'),
  ('pages/cpp','io.html','การแสดงผลและการรับข้อมูล','id=46'),
  ('pages/cpp','ch3-decision.html','บทที่ 3 โครงสร้างการตัดสินใจ','id=23'),
  ('pages/cpp','if-else.html','คำสั่ง if, if else','id=22'),
  ('pages/cpp','nested-if.html','คำสั่ง nested if','id=131'),
  ('pages/cpp','switch.html','คำสั่ง switch case','id=132'),
  ('pages/cpp','for.html','คำสั่ง for','id=133'),
  ('pages/cpp','while.html','คำสั่ง while','id=106'),
  ('pages/cpp','do-while.html','คำสั่ง do while','id=111'),
  ('pages/cpp','break-continue.html','คำสั่ง break continue','id=135'),
  ('pages/cpp','function.html','Function','id=112'),
  ('pages/cpp','array.html','Array 1 มิติ','id=33'),
  ('pages/cpp','bubble-sort.html','Bubble Sort','id=85'),
  ('pages/cpp','pointer.html','Pointer','id=70'),
  # Flash
  ('pages/flash','basics.html','พื้นฐาน Flash','id=80'),
  ('pages/flash','motion-tween.html','Motion Tween','id=65'),
  ('pages/flash','shape-tween.html','Shape Tween','id=66'),
  ('pages/flash','popup.html','Pop Up','id=67'),
  ('pages/flash','mouse-event.html','Mouse Event','id=68'),
  ('pages/flash','frame-by-frame.html','Frame by Frame','id=72'),
  ('pages/flash','draw-face.html','วาดหน้าคนจากวงกลมและเส้นตรง','id=79'),
  ('pages/flash','action-script-rect.html','สร้างสี่เหลี่ยมด้วย Action Script','id=81'),
  ('pages/flash','timer.html','การใช้งาน Timer','id=82'),
  ('pages/flash','m6-semester2.html','แบบเรียน ม.6 ภาคเรียนที่ 2','id=127'),
  # Joomla
  ('pages/joomla','worksheet1.html','ใบงานที่ 1','id=31'),
  ('pages/joomla','youtube.html','การใส่ไฟล์วิดีโอ YouTube','id=38'),
  ('pages/joomla','extension.html','Extension ใน Joomla','id=21'),
  ('pages/joomla','breadcrumb.html','แสดงเส้นทางเดินของเว็บ','id=36'),
  ('pages/joomla','search.html','การสร้าง Search','id=35'),
  ('pages/joomla','menu.html','การสร้าง Menu','id=107'),
  ('pages/joomla','favicon.html','การสร้าง Favicon','id=117'),
  # Digital Media
  ('pages/media','digital-media.html','Digital Media สื่อดิจิตอล','id=144'),
  ('pages/media','infographic.html','Infographic','id=146'),
  ('pages/media','assignments.html','ตามงาน','id=150'),
  ('pages/media','elearning.html','สื่อ E-Learning','id=155'),
  ('pages/media','quiz.html','แบบทดสอบ Online','id=154'),
  # Activities
  ('pages/activities','award-school.html','ครูดีเด่นระดับโรงเรียน','id=109'),
  ('pages/activities','award-education.html','ครูดีเด่นระดับฝ่ายการศึกษา','id=126'),
  ('pages/activities','prosthetic-leg.html','โครงการขาเทียมพระราชทาน','id=11&'),  # id=11
  ('pages/activities','donate-aluminium.html','บริจาคอลูมิเนียมทำขาเทียม','id=110'),
  ('pages/activities','donate-hair.html','บริจาคเส้นผมเพื่อผู้ป่วยโรคมะเร็ง','id=114'),
  ('pages/activities','netgen.html','NetGen','id=121'),
  ('pages/activities','mos.html','MOS รอบ 2','id=129'),
  ('pages/activities','paint.html','สอนวาดรูปด้วย Paint','id=42&'),  # id=42
  ('pages/activities','project-eval.html','ประเมินโครงงาน','id=116'),
]

# Build id to page info mapping
ID_MAP = {}
for rel_dir, fname, title, param_part in PAGES:
    # Extract numeric id from params part (e.g. id=165 -> 165, id=11& -> 11)
    m = re.search(r'id=(\d+)', param_part)
    if m:
        article_id = int(m.group(1))
        ID_MAP[article_id] = (rel_dir, fname)

# Custom premium styling for JW Simple Image Gallery and minor overrides
GALLERY_CSS = """
    /* === MODERN PREVENTATIVE GALLERY OVERRIDES === */
    .sigFreeContainer {
      display: grid !important;
      grid-template-columns: repeat(auto-fill, minmax(130px, 1fr)) !important;
      gap: 16px !important;
      list-style: none !important;
      padding: 0 !important;
      margin: 2rem 0 !important;
    }
    .sigFreeThumb {
      margin: 0 !important;
      background: var(--glass) !important;
      border: 1px solid var(--border) !important;
      border-radius: 12px !important;
      overflow: hidden !important;
      aspect-ratio: 4/3 !important;
      transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
      display: block !important;
      width: 100% !important;
      height: 100% !important;
    }
    .sigFreeThumb:hover {
      transform: translateY(-4px) scale(1.02) !important;
      border-color: var(--purple) !important;
      box-shadow: 0 8px 24px rgba(124, 58, 237, 0.25) !important;
    }
    .sigFreeLinkOuterWrapper, .sigFreeLinkWrapper, .sigFreeLink {
      display: block !important;
      width: 100% !important;
      height: 100% !important;
      border: none !important;
      padding: 0 !important;
      margin: 0 !important;
    }
    .sigFreeImg {
      display: block !important;
      width: 100% !important;
      height: 100% !important;
      background-size: cover !important;
      background-position: center !important;
      background-repeat: no-repeat !important;
      opacity: 0.85 !important;
      transition: all 0.3s ease !important;
      border: none !important;
      box-shadow: none !important;
      margin: 0 !important;
    }
    .sigFreeThumb:hover .sigFreeImg {
      opacity: 1 !important;
    }
    /* Hide transparent placeholder gif and show background image */
    .sigFreeImg[src*="transparent.gif"] {
      object-position: -9999px -9999px !important;
    }
"""

def get_relative_url(from_dir, to_dir, to_fname):
    """Calculate the correct relative url from one pages subfolder to another."""
    from_parts = [p for p in from_dir.replace('\\', '/').split('/') if p]
    to_parts = [p for p in to_dir.replace('\\', '/').split('/') if p]
    
    # All files are under pages/<cat>/<fname>
    # E.g. from_dir = 'pages/cpp', to_dir = 'pages/html' -> '../html/<fname>'
    # E.g. from_dir = 'pages/cpp', to_dir = 'pages/cpp' -> '<fname>'
    if from_parts[-1] == to_parts[-1]:
        return to_fname
    else:
        return f'../{to_parts[-1]}/{to_fname}'

def fix_url(url, current_dir):
    """Fixes a single URL to point correctly to Wayback or locally."""
    if not url:
        return url
    
    url = url.strip()
    
    # Skip mailto, hash links, javascript
    if url.startswith(('mailto:', '#', 'javascript:')):
        return url
    
    # 1. Check if it's a Joomla Article ID link (which we should interlink locally!)
    # Pattern to match article ID from query parameters
    id_match = re.search(r'(?:[?&])id=(\d+)', url)
    if id_match:
        art_id = int(id_match.group(1))
        if art_id in ID_MAP:
            target_dir, target_fname = ID_MAP[art_id]
            local_rel_url = get_relative_url(current_dir, target_dir, target_fname)
            return local_rel_url
            
    # 2. General URL rewrites to Wayback
    # If it's already an absolute archive URL, let it be but make sure it uses https
    if 'web.archive.org' in url:
        if url.startswith('http://web.archive.org'):
            return url.replace('http://web.archive.org', 'https://web.archive.org', 1)
        elif url.startswith('//web.archive.org'):
            return 'https:' + url
        return url
        
    # If it starts with absolute joseph school address
    if 'jsbg.joseph.ac.th/6150' in url:
        # Extract the part after 6150/
        idx = url.find('6150/')
        part = url[idx + 5:]
        return f'https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/{part}'
        
    # If it's Wayback relative /web/20xxxxxx/
    if url.startswith('/web/'):
        return 'https://web.archive.org' + url
        
    # If it's absolute web link to other sites
    if url.startswith(('http://', 'https://')):
        return url
        
    # If it starts with a slash, it's relative to wayback domain
    if url.startswith('/'):
        return 'https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150' + url
        
    # If it's a local renovated page (ends with .html and does not contain wayback)
    if url.endswith('.html') and not url.startswith('http'):
        return url
        
    # Default: Relative to original website root
    return ARCHIVE_BASE + url

def process_file(filepath, current_dir):
    """Processes a single HTML file to interlink and fix assets."""
    print(f'Processing: {os.path.relpath(filepath, BASE)}...', end=' ')
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f'[ERROR READING: {e}]')
        return

    # A. Fix all href="..." attributes
    def href_repl(m):
        quote = m.group(1)
        url = m.group(2)
        fixed = fix_url(url, current_dir)
        return f'href={quote}{fixed}{quote}'
    
    content = re.sub(r'href=(["\'])(.*?)\1', href_repl, content, flags=re.IGNORECASE)

    # B. Fix all src="..." attributes (ensure they point to wayback with im_ for images)
    def src_repl(m):
        quote = m.group(1)
        url = m.group(2)
        fixed = fix_url(url, current_dir)
        # Use Wayback image-specific modifier (im_) if it's an image or background
        if 'web.archive.org' in fixed and '/web/20' in fixed:
            # Inject im_ if not already present
            fixed = re.sub(r'(/web/\d+)([^i\d])', r'\1im_\2', fixed)
        return f'src={quote}{fixed}{quote}'
        
    content = re.sub(r'src=(["\'])(.*?)\1', src_repl, content, flags=re.IGNORECASE)

    # C. Fix all inline styles background-image:url(...)
    def style_url_repl(m):
        prefix = m.group(1)
        quote = m.group(2) or ''
        url = m.group(3)
        suffix = m.group(4)
        fixed = fix_url(url, current_dir)
        # Inject im_ for background images
        if 'web.archive.org' in fixed and '/web/20' in fixed:
            fixed = re.sub(r'(/web/\d+)([^i\d])', r'\1im_\2', fixed)
        return f'{prefix}{quote}{fixed}{quote}{suffix}'
        
    # Match url('path') or url("path") or url(path)
    content = re.sub(r'(url\(\s*)(["\']?)(.*?)\2(\s*\))', style_url_repl, content, flags=re.IGNORECASE)

    # D. Inject custom gallery CSS
    if '</style>' in content:
        # Check if already injected
        if 'MODERN PREVENTATIVE GALLERY OVERRIDES' not in content:
            content = content.replace('</style>', GALLERY_CSS + '\n  </style>', 1)

    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print('[OK]')
    except Exception as e:
        print(f'[ERROR WRITING: {e}]')

def main():
    print('=== Kru Pu Website Post-Processor ===')
    print(f'Working Workspace: {BASE}')
    
    count = 0
    # Walk through pages/ directory
    pages_dir = os.path.join(BASE, 'pages')
    if not os.path.exists(pages_dir):
        print(f'Error: Pages directory {pages_dir} not found!')
        return
        
    for root, dirs, files in os.walk(pages_dir):
        # Determine relative category path, e.g., 'pages/html' or 'pages/cpp'
        rel_root = os.path.relpath(root, BASE)
        
        for file in files:
            if file.endswith('.html'):
                file_path = os.path.join(root, file)
                process_file(file_path, rel_root)
                count += 1
                
    print(f'\n=== POST-PROCESSING COMPLETE ===')
    print(f'Total HTML files processed: {count}')

if __name__ == '__main__':
    main()
