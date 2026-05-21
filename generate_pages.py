import os

BASE = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot'
BASE_URL = 'https://web.archive.org/web/20190106195251/http://jsbg.joseph.ac.th/6150/index.php?option=com_content&view=article&'

pages = [
  # HTML
  ('pages/html','pretest.html','Pretest ทดสอบก่อนเรียน','ภาษา HTML','🌐','#7c3aed','id=165&Itemid=195'),
  ('pages/html','01-html-basics.html','01 ภาษา HTML พื้นฐาน','ภาษา HTML','🌐','#7c3aed','id=157&Itemid=189'),
  ('pages/html','02-colors.html','02 การเติมสีสันให้เอกสาร','ภาษา HTML','🌐','#7c3aed','id=159&Itemid=190'),
  ('pages/html','03-fonts.html','03 รูปแบบของตัวอักษร','ภาษา HTML','🌐','#7c3aed','id=160&Itemid=191'),
  ('pages/html','04-layout.html','04 การจัดรูปแบบโฮมเพจ','ภาษา HTML','🌐','#7c3aed','id=161&Itemid=192'),
  ('pages/html','05-images.html','05 การใส่รูปภาพลงในเว็บเพจ','ภาษา HTML','🌐','#7c3aed','id=162&Itemid=193'),
  ('pages/html','06-links.html','06 การเชื่อมโยงข้อมูล Link','ภาษา HTML','🌐','#7c3aed','id=163&Itemid=194'),
  ('pages/html','07-multimedia.html','07 Multimedia','ภาษา HTML','🌐','#7c3aed','id=167&Itemid=196'),
  ('pages/html','08-table.html','08 การสร้างตาราง','ภาษา HTML','🌐','#7c3aed','id=168&Itemid=197'),
  ('pages/html','09-list.html','09 การใช้ List','ภาษา HTML','🌐','#7c3aed','id=171&Itemid=201'),
  ('pages/html','10-div.html','10 Div and Layout','ภาษา HTML','🌐','#7c3aed','id=170&Itemid=200'),
  ('pages/html','11-css.html','11 CSS Styling','ภาษา HTML','🌐','#7c3aed','id=169&Itemid=199'),
  # C++
  ('pages/cpp','ch1-algorithm.html','บทที่ 1 Algorithm และการเขียนโปรแกรม','ภาษา C/C++','💻','#10b981','id=95&Itemid=95'),
  ('pages/cpp','history.html','ประวัติภาษา C, C++','ภาษา C/C++','💻','#10b981','id=48&Itemid=57'),
  ('pages/cpp','advantages.html','ข้อดีของภาษา C และ C++','ภาษา C/C++','💻','#10b981','id=49&Itemid=58'),
  ('pages/cpp','datatypes.html','ชนิดข้อมูล และ ตัวแปร','ภาษา C/C++','💻','#10b981','id=97&Itemid=99'),
  ('pages/cpp','operators.html','ตัวดำเนินการ Operator','ภาษา C/C++','💻','#10b981','id=130&Itemid=138'),
  ('pages/cpp','increment.html','ตัวดำเนินการเพิ่ม-ลด','ภาษา C/C++','💻','#10b981','id=105&Itemid=106'),
  ('pages/cpp','comparison.html','เครื่องหมายเปรียบเทียบ-ตรรกะ','ภาษา C/C++','💻','#10b981','id=55&Itemid=64'),
  ('pages/cpp','ch2-programming.html','บทที่ 2 การเขียนโปรแกรมภาษา C++','ภาษา C/C++','💻','#10b981','id=93&Itemid=29'),
  ('pages/cpp','dev-steps.html','ขั้นตอนพัฒนาโปรแกรม C++','ภาษา C/C++','💻','#10b981','id=50&Itemid=59'),
  ('pages/cpp','structure.html','โครงสร้างของโปรแกรม C++','ภาษา C/C++','💻','#10b981','id=51&Itemid=60'),
  ('pages/cpp','identifier.html','Identifier ใน C++','ภาษา C/C++','💻','#10b981','id=47&Itemid=61'),
  ('pages/cpp','variables.html','การประกาศตัวแปร','ภาษา C/C++','💻','#10b981','id=53&Itemid=62'),
  ('pages/cpp','io.html','การแสดงผลและการรับข้อมูล','ภาษา C/C++','💻','#10b981','id=46&Itemid=65'),
  ('pages/cpp','ch3-decision.html','บทที่ 3 โครงสร้างการตัดสินใจ','ภาษา C/C++','💻','#10b981','id=23&Itemid=30'),
  ('pages/cpp','if-else.html','คำสั่ง if, if else','ภาษา C/C++','💻','#10b981','id=22&Itemid=31'),
  ('pages/cpp','nested-if.html','คำสั่ง nested if','ภาษา C/C++','💻','#10b981','id=131&Itemid=139'),
  ('pages/cpp','switch.html','คำสั่ง switch case','ภาษา C/C++','💻','#10b981','id=132&Itemid=140'),
  ('pages/cpp','for.html','คำสั่ง for','ภาษา C/C++','💻','#10b981','id=133&Itemid=141'),
  ('pages/cpp','while.html','คำสั่ง while','ภาษา C/C++','💻','#10b981','id=106&Itemid=107'),
  ('pages/cpp','do-while.html','คำสั่ง do while','ภาษา C/C++','💻','#10b981','id=111&Itemid=143'),
  ('pages/cpp','break-continue.html','คำสั่ง break continue','ภาษา C/C++','💻','#10b981','id=135&Itemid=144'),
  ('pages/cpp','function.html','Function','ภาษา C/C++','💻','#10b981','id=112&Itemid=146'),
  ('pages/cpp','array.html','Array 1 มิติ','ภาษา C/C++','💻','#10b981','id=33&Itemid=41'),
  ('pages/cpp','bubble-sort.html','Bubble Sort','ภาษา C/C++','💻','#10b981','id=85&Itemid=89'),
  ('pages/cpp','pointer.html','Pointer','ภาษา C/C++','💻','#10b981','id=70&Itemid=74'),
  # Flash
  ('pages/flash','basics.html','พื้นฐาน Flash','Flash Animation','🎨','#f59e0b','id=80&Itemid=83'),
  ('pages/flash','motion-tween.html','Motion Tween','Flash Animation','🎨','#f59e0b','id=65&Itemid=66'),
  ('pages/flash','shape-tween.html','Shape Tween','Flash Animation','🎨','#f59e0b','id=66&Itemid=67'),
  ('pages/flash','popup.html','Pop Up','Flash Animation','🎨','#f59e0b','id=67&Itemid=68'),
  ('pages/flash','mouse-event.html','Mouse Event','Flash Animation','🎨','#f59e0b','id=68&Itemid=72'),
  ('pages/flash','frame-by-frame.html','Frame by Frame','Flash Animation','🎨','#f59e0b','id=72&Itemid=77'),
  ('pages/flash','draw-face.html','วาดหน้าคนจากวงกลมและเส้นตรง','Flash Animation','🎨','#f59e0b','id=79&Itemid=82'),
  ('pages/flash','action-script-rect.html','สร้างสี่เหลี่ยมด้วย Action Script','Flash Animation','🎨','#f59e0b','id=81&Itemid=85'),
  ('pages/flash','timer.html','การใช้งาน Timer','Flash Animation','🎨','#f59e0b','id=82&Itemid=86'),
  ('pages/flash','m6-semester2.html','แบบเรียน ม.6 ภาคเรียนที่ 2','Flash Animation','🎨','#f59e0b','id=127&Itemid=131'),
  # Joomla
  ('pages/joomla','worksheet1.html','ใบงานที่ 1','Web CMS Joomla','🔧','#db2777','id=31&Itemid=96'),
  ('pages/joomla','youtube.html','การใส่ไฟล์วิดีโอ YouTube','Web CMS Joomla','🔧','#db2777','id=38&Itemid=44'),
  ('pages/joomla','extension.html','Extension ใน Joomla','Web CMS Joomla','🔧','#db2777','id=21&Itemid=52'),
  ('pages/joomla','breadcrumb.html','แสดงเส้นทางเดินของเว็บ','Web CMS Joomla','🔧','#db2777','id=36&Itemid=45'),
  ('pages/joomla','search.html','การสร้าง Search','Web CMS Joomla','🔧','#db2777','id=35&Itemid=46'),
  ('pages/joomla','menu.html','การสร้าง Menu','Web CMS Joomla','🔧','#db2777','id=107&Itemid=108'),
  ('pages/joomla','favicon.html','การสร้าง Favicon','Web CMS Joomla','🔧','#db2777','id=117&Itemid=117'),
  # Digital Media
  ('pages/media','digital-media.html','Digital Media สื่อดิจิตอล','สื่อดิจิตอล','📺','#06b6d4','id=144&Itemid=157'),
  ('pages/media','infographic.html','Infographic','สื่อดิจิตอล','📺','#06b6d4','id=146&Itemid=160'),
  ('pages/media','assignments.html','ตามงาน','สื่อดิจิตอล','📺','#06b6d4','id=150&Itemid=173'),
  ('pages/media','elearning.html','สื่อ E-Learning','สื่อดิจิตอล','📺','#06b6d4','id=155&Itemid=187'),
  ('pages/media','quiz.html','แบบทดสอบ Online','สื่อดิจิตอล','📺','#06b6d4','id=154&Itemid=184'),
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

TEMPLATE = '''<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | ครูวรายุภัสร์ ปานอำพันธ์</title>
  <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    *{{box-sizing:border-box;margin:0;padding:0}}
    body{{font-family:'Sarabun',sans-serif;background:#0a0a0f;color:#f1f5f9;min-height:100vh;display:flex;flex-direction:column}}
    .topbar{{background:rgba(15,15,26,0.98);border-bottom:1px solid rgba(255,255,255,0.08);padding:12px 32px;display:flex;align-items:center;gap:16px;position:sticky;top:0;z-index:100;backdrop-filter:blur(20px)}}
    .back-btn{{display:flex;align-items:center;gap:8px;color:#a78bfa;text-decoration:none;font-size:14px;font-weight:600;padding:8px 16px;background:rgba(124,58,237,0.1);border:1px solid rgba(124,58,237,0.2);border-radius:100px;transition:all 0.3s ease;white-space:nowrap}}
    .back-btn:hover{{background:rgba(124,58,237,0.25);transform:translateX(-2px)}}
    .breadcrumb{{font-size:13px;color:#475569;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}
    .breadcrumb span{{color:{color}}}
    .page-header{{padding:32px 40px 24px;border-bottom:1px solid rgba(255,255,255,0.08);background:linear-gradient(135deg,rgba(0,0,0,0.2),rgba(124,58,237,0.05))}}
    .page-icon{{font-size:32px;margin-bottom:10px}}
    .page-cat{{font-size:11px;color:#64748b;font-weight:700;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:6px}}
    .page-title{{font-size:clamp(1.3rem,3vw,1.8rem);font-weight:800;color:#f1f5f9}}
    .toolbar{{padding:20px 40px;display:flex;gap:12px;flex-wrap:wrap;align-items:center;border-bottom:1px solid rgba(255,255,255,0.06)}}
    .tool-btn{{display:flex;align-items:center;gap:8px;padding:9px 18px;background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);border-radius:100px;font-size:13px;color:#94a3b8;text-decoration:none;transition:all 0.3s ease;white-space:nowrap}}
    .tool-btn:hover{{background:rgba(124,58,237,0.15);border-color:rgba(124,58,237,0.4);color:#a78bfa}}
    .frame-container{{flex:1;padding:24px 40px;display:flex;flex-direction:column;gap:16px}}
    .notice{{background:rgba(124,58,237,0.08);border:1px solid rgba(124,58,237,0.2);border-radius:12px;padding:16px 20px;font-size:13px;color:#94a3b8;display:flex;align-items:flex-start;gap:10px}}
    .notice-icon{{font-size:18px;flex-shrink:0}}
    .frame-wrap{{border-radius:16px;overflow:hidden;border:1px solid rgba(255,255,255,0.08);background:#fff}}
    iframe{{width:100%;height:700px;border:none;display:block}}
    @media(max-width:600px){{.topbar,.toolbar,.frame-container,.page-header{{padding-left:16px;padding-right:16px}}}}
  </style>
</head>
<body>
  <div class="topbar">
    <a class="back-btn" href="{back}index.html">&#8592; กลับหน้าหลัก</a>
    <div class="breadcrumb">{cat} &rsaquo; <span>{title}</span></div>
  </div>
  <div class="page-header">
    <div class="page-icon">{icon}</div>
    <div class="page-cat">{cat}</div>
    <h1 class="page-title">{title}</h1>
  </div>
  <div class="toolbar">
    <a class="tool-btn" href="{archive_url}" target="_blank">&#8599; เปิดหน้าต้นฉบับ (Wayback Machine)</a>
    <span style="color:#475569;font-size:13px">&#128205; บันทึกต้นฉบับปี 2562 จาก jsbg.joseph.ac.th/6150</span>
  </div>
  <div class="frame-container">
    <div class="notice">
      <span class="notice-icon">&#8505;&#65039;</span>
      <span>เนื้อหาด้านล่างโหลดจาก <strong>Wayback Machine (Internet Archive)</strong> — หน้าต้นฉบับของครูวรายุภัสร์ ปานอำพันธ์ บันทึกเมื่อ 6 มกราคม 2562&nbsp;&nbsp;หากโหลดช้าหรือไม่ได้ ให้กดปุ่ม &ldquo;เปิดหน้าต้นฉบับ&rdquo; ด้านบน</span>
    </div>
    <div class="frame-wrap">
      <iframe src="{archive_url}" title="{title}" loading="lazy"></iframe>
    </div>
  </div>
</body>
</html>'''

count = 0
for (rel_dir, fname, title, cat, icon, color, params) in pages:
    full_dir = os.path.join(BASE, rel_dir)
    os.makedirs(full_dir, exist_ok=True)
    archive_url = BASE_URL + params
    depth = rel_dir.count('/') + 1
    back = '../' * depth
    html = TEMPLATE.format(
        title=title, cat=cat, icon=icon, color=color,
        back=back, archive_url=archive_url
    )
    out_path = os.path.join(full_dir, fname)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    count += 1
    print(f'OK: {rel_dir}/{fname}')

print(f'\nDone! {count} pages created.')
