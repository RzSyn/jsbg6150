import os

html_file = r'c:\Users\ASUA\OneDrive\Documents\มิสปู Reboot\index.html'
with open(html_file, 'r', encoding='utf-8') as f:
    html = f.read()

# Define the new 10 cards HTML
new_cards = '''
          <!-- 1. แบบเรียน ม.3 -->
          <div class="course-card card-html reveal" role="article" aria-labelledby="card-m3-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-m3')">›</div>
            <div class="card-icon icon-html">🌐</div>
            <h3 class="card-title" id="card-m3-title">แบบเรียน ม.3</h3>
            <p class="card-desc">Pretest, HTML, CSS, ใส่รูปภาพ, สร้างตาราง, และ Link</p>
            <div class="card-topics">
              <span class="topic-tag">HTML</span><span class="topic-tag">CSS</span>
            </div>
            <div class="course-detail" id="detail-m3">
              <div class="detail-grid">
                <a class="detail-item" href="pages/html/pretest.html"><span class="detail-num">Pre</span> Pretest</a>
                <a class="detail-item" href="pages/html/01-html-basics.html"><span class="detail-num">01</span> ภาษา HTML</a>
                <a class="detail-item" href="pages/html/02-colors.html"><span class="detail-num">02</span> การเติมสีสันให้เอกสาร</a>
                <a class="detail-item" href="pages/html/03-fonts.html"><span class="detail-num">03</span> รูปแบบของตัวอักษร</a>
                <a class="detail-item" href="pages/html/04-layout.html"><span class="detail-num">04</span> การจัดรูปแบบโฮมเพจ</a>
                <a class="detail-item" href="pages/html/05-images.html"><span class="detail-num">05</span> การใส่รูปภาพลงในเว็บเพจ</a>
                <a class="detail-item" href="pages/html/06-links.html"><span class="detail-num">06</span> การเชื่อมโยงข้อมูล Link</a>
                <a class="detail-item" href="pages/html/07-multimedia.html"><span class="detail-num">07</span> multimedia</a>
                <a class="detail-item" href="pages/html/08-table.html"><span class="detail-num">08</span> การสร้างตาราง</a>
                <a class="detail-item" href="pages/html/09-list.html"><span class="detail-num">09</span> การใช้ List</a>
                <a class="detail-item" href="pages/html/10-div.html"><span class="detail-num">10</span> div</a>
                <a class="detail-item" href="pages/html/11-css.html"><span class="detail-num">11</span> css</a>
              </div>
            </div>
          </div>

          <!-- 2. แบบเรียน ม.5 เทอม1 -->
          <div class="course-card card-cpp reveal reveal-delay-1" role="article" aria-labelledby="card-m5t1-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-m5t1')">›</div>
            <div class="card-icon icon-cpp">💻</div>
            <h3 class="card-title" id="card-m5t1-title">แบบเรียน ม.5 เทอม1</h3>
            <p class="card-desc">Algorithm, การเขียนโปรแกรม, โครงสร้าง C/C++, และคำสั่งเงื่อนไขต่างๆ</p>
            <div class="card-topics">
              <span class="topic-tag">C++</span><span class="topic-tag">Algorithm</span><span class="topic-tag">Condition</span>
            </div>
            <div class="course-detail" id="detail-m5t1">
              <div class="detail-grid">
                <a class="detail-item" href="pages/cpp/ch1-algorithm.html"><span class="detail-num" style="font-size:9px">บ1</span> Algorithm และการเขียนโปรแกรม</a>
                <a class="detail-item" href="pages/cpp/history.html"><span class="detail-num" style="font-size:9px">ปร</span> ประวัติภาษา C , C++</a>
                <a class="detail-item" href="pages/cpp/advantages.html"><span class="detail-num" style="font-size:9px">ข้อ</span> ข้อดีของภาษา C และ C++</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">hs</span> history</a>
                <a class="detail-item" href="pages/cpp/datatypes.html"><span class="detail-num" style="font-size:9px">ชน</span> ชนิดข้อมูล &amp; ตัวแปร</a>
                <a class="detail-item" href="pages/cpp/operators.html"><span class="detail-num" style="font-size:9px">Op</span> ตัวดำเนินการ Operator</a>
                <a class="detail-item" href="pages/cpp/increment.html"><span class="detail-num" style="font-size:9px">++</span> ตัวดำเนินการเพิ่ม/ลด</a>
                <a class="detail-item" href="pages/cpp/comparison.html"><span class="detail-num" style="font-size:9px">==</span> เครื่องหมายเปรียบเทียบ/ตรรกะ</a>
                <a class="detail-item" href="pages/cpp/ch2-programming.html"><span class="detail-num" style="font-size:9px">บ2</span> การเขียนโปรแกรมภาษา C</a>
                <a class="detail-item" href="pages/cpp/dev-steps.html"><span class="detail-num" style="font-size:9px">ขต</span> ขั้นตอนพัฒนาโปรแกรม C++</a>
                <a class="detail-item" href="pages/cpp/structure.html"><span class="detail-num" style="font-size:9px">คส</span> โครงสร้างของโปรแกรม C++</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">ฝก</span> แบบฝึกหัด โครงสร้างภาษาซี</a>
                <a class="detail-item" href="pages/cpp/datatypes.html"><span class="detail-num" style="font-size:9px">ชด</span> ชนิดของข้อมูลและตัวแปร</a>
                <a class="detail-item" href="pages/cpp/identifier.html"><span class="detail-num" style="font-size:9px">id</span> identifier ใน C++</a>
                <a class="detail-item" href="pages/cpp/variables.html"><span class="detail-num" style="font-size:9px">ปค</span> การประกาศตัวแปร</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">ค่</span> วิธีการกำหนดค่าให้แก่ตัวแปร</a>
                <a class="detail-item" href="pages/cpp/io.html"><span class="detail-num" style="font-size:9px">io</span> การแสดงผลและการรับข้อมูล</a>
                <a class="detail-item" href="pages/cpp/ch3-decision.html"><span class="detail-num" style="font-size:9px">บ3</span> โครงสร้างการตัดสินใจ</a>
                <a class="detail-item" href="pages/cpp/if-else.html"><span class="detail-num" style="font-size:9px">if</span> คำสั่ง if , if else</a>
                <a class="detail-item" href="pages/cpp/nested-if.html"><span class="detail-num" style="font-size:9px">nf</span> คำสั่ง nested if</a>
                <a class="detail-item" href="pages/cpp/switch.html"><span class="detail-num" style="font-size:9px">sw</span> คำสั่ง swich case</a>
                <a class="detail-item" href="pages/cpp/for.html"><span class="detail-num" style="font-size:9px">fo</span> คำสั่ง for</a>
                <a class="detail-item" href="pages/cpp/while.html"><span class="detail-num" style="font-size:9px">wh</span> คำสั่ง while</a>
                <a class="detail-item" href="pages/cpp/do-while.html"><span class="detail-num" style="font-size:9px">dw</span> คำสั่ง do while</a>
                <a class="detail-item" href="pages/cpp/break-continue.html"><span class="detail-num" style="font-size:9px">br</span> คำสั่ง berak continue</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">จท</span> การแก้โจทย์ปัญหา</a>
                <a class="detail-item" href="pages/cpp/function.html"><span class="detail-num" style="font-size:9px">fn</span> Function</a>
                <a class="detail-item" href="pages/cpp/array.html"><span class="detail-num" style="font-size:9px">ar</span> array 1 มิติ</a>
                <a class="detail-item" href="pages/about.html"><span class="detail-num" style="font-size:9px">ab</span> about us</a>
                <a class="detail-item" href="pages/media/infographic.html"><span class="detail-num" style="font-size:9px">ig</span> infographic</a>
              </div>
            </div>
          </div>

          <!-- 3. แบบเรียน ม.5 เทอม2 -->
          <div class="course-card card-cpp reveal reveal-delay-2" role="article" aria-labelledby="card-m5t2-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-m5t2')">›</div>
            <div class="card-icon icon-cpp">⌨️</div>
            <h3 class="card-title" id="card-m5t2-title">แบบเรียน ม.5 เทอม2</h3>
            <p class="card-desc">Loop ทำซ้ำ, Array, Bubble Sort, และ Pointer</p>
            <div class="card-topics">
              <span class="topic-tag">Loop</span><span class="topic-tag">Array</span><span class="topic-tag">Pointer</span>
            </div>
            <div class="course-detail" id="detail-m5t2">
              <div class="detail-grid">
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">หก</span> หลักการเขียนโปรแกรม</a>
                <a class="detail-item" href="pages/cpp/io.html"><span class="detail-num" style="font-size:9px">ผl</span> รูปแบบการแสดงผลใน C++</a>
                <a class="detail-item" href="pages/cpp/io.html"><span class="detail-num" style="font-size:9px">io</span> การแสดงผลและการรับข้อมูล</a>
                <a class="detail-item" href="pages/cpp/pointer.html"><span class="detail-num" style="font-size:9px">pt</span> pointer</a>
                <a class="detail-item" href="pages/cpp/for.html"><span class="detail-num" style="font-size:9px">lp</span> loop ทำซ้ำ</a>
                <a class="detail-item" href="pages/cpp/array.html"><span class="detail-num" style="font-size:9px">ar</span> Array</a>
                <a class="detail-item" href="pages/cpp/bubble-sort.html"><span class="detail-num" style="font-size:9px">bs</span> Bubble Sort</a>
                <a class="detail-item" href="pages/cpp/do-while.html"><span class="detail-num" style="font-size:9px">dw</span> do while</a>
                <a class="detail-item" href="pages/cpp/function.html"><span class="detail-num" style="font-size:9px">fn</span> function ย่อย</a>
              </div>
            </div>
          </div>

          <!-- 4. แบบเรียน ม.6 joomla -->
          <div class="course-card card-joomla reveal" role="article" aria-labelledby="card-m6joomla-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-m6joomla')">›</div>
            <div class="card-icon icon-joomla">🔧</div>
            <h3 class="card-title" id="card-m6joomla-title">แบบเรียน ม.6 joomla</h3>
            <p class="card-desc">การใช้ Extension ใน Joomla, สร้าง Menu, Search และ Favicon</p>
            <div class="card-topics">
              <span class="topic-tag">Joomla</span><span class="topic-tag">CMS</span>
            </div>
            <div class="course-detail" id="detail-m6joomla">
              <div class="detail-grid">
                <a class="detail-item" href="pages/joomla/worksheet1.html"><span class="detail-num" style="font-size:9px">ใบ</span> ใบงานที่ 1</a>
                <a class="detail-item" href="pages/joomla/youtube.html"><span class="detail-num" style="font-size:9px">yt</span> การใส่ไฟล์วิดีโอ youtube</a>
                <a class="detail-item" href="pages/joomla/extension.html"><span class="detail-num" style="font-size:9px">ex</span> Extension ใน joomla</a>
                <a class="detail-item" href="pages/joomla/breadcrumb.html"><span class="detail-num" style="font-size:9px">sh</span> show เส้นทางเดินของเวป</a>
                <a class="detail-item" href="pages/joomla/search.html"><span class="detail-num" style="font-size:9px">sc</span> การสร้าง search</a>
                <a class="detail-item" href="pages/joomla/menu.html"><span class="detail-num" style="font-size:9px">mn</span> การสร้าง menu</a>
                <a class="detail-item" href="pages/joomla/favicon.html"><span class="detail-num" style="font-size:9px">fv</span> การสร้าง favicon</a>
              </div>
            </div>
          </div>

          <!-- 5. แบบเรียน Flash -->
          <div class="course-card card-flash reveal reveal-delay-1" role="article" aria-labelledby="card-flash-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-flash')">›</div>
            <div class="card-icon icon-flash">🎨</div>
            <h3 class="card-title" id="card-flash-title">แบบเรียน Flash</h3>
            <p class="card-desc">Motion tween, Shape Tween, Pop up และ Action script</p>
            <div class="card-topics">
              <span class="topic-tag">Flash</span><span class="topic-tag">Animation</span>
            </div>
            <div class="course-detail" id="detail-flash">
              <div class="detail-grid">
                <a class="detail-item" href="pages/flash/motion-tween.html"><span class="detail-num" style="font-size:9px">mt</span> Motion tween</a>
                <a class="detail-item" href="pages/flash/shape-tween.html"><span class="detail-num" style="font-size:9px">st</span> Shape Tween</a>
                <a class="detail-item" href="pages/flash/popup.html"><span class="detail-num" style="font-size:9px">pu</span> pop up</a>
                <a class="detail-item" href="pages/flash/mouse-event.html"><span class="detail-num" style="font-size:9px">me</span> Mouse Event</a>
                <a class="detail-item" href="pages/flash/frame-by-frame.html"><span class="detail-num" style="font-size:9px">ff</span> fream by fream</a>
                <a class="detail-item" href="pages/flash/draw-face.html"><span class="detail-num" style="font-size:9px">วด</span> วาดหน้าคนจากวงกลมและเส้นตรง</a>
                <a class="detail-item" href="pages/flash/basics.html"><span class="detail-num" style="font-size:9px">พฐ</span> พื้นฐาน Flash</a>
                <a class="detail-item" href="pages/flash/action-script-rect.html"><span class="detail-num" style="font-size:9px">as</span> การสร้างสี่เหลี่ยมโดยใช้ action script</a>
                <a class="detail-item" href="pages/flash/timer.html"><span class="detail-num" style="font-size:9px">tm</span> การใช้งาน Timer</a>
                <a class="detail-item" href="pages/flash/m6-semester2.html"><span class="detail-num" style="font-size:9px">ม6</span> แบบเรียน ม.6 ภาคเรียนที่ 2</a>
              </div>
            </div>
          </div>

          <!-- 6. อบรมครู KM -->
          <div class="course-card card-media reveal reveal-delay-2" role="article" aria-labelledby="card-km-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-km')">›</div>
            <div class="card-icon icon-about">🧑‍🏫</div>
            <h3 class="card-title" id="card-km-title">อบรมครู KM</h3>
            <p class="card-desc">คู่มือและแบบสอบถามสำหรับการอบรม infographic และ edmodo</p>
            <div class="card-topics">
              <span class="topic-tag">KM</span><span class="topic-tag">อบรมครู</span>
            </div>
            <div class="course-detail" id="detail-km">
              <div class="detail-grid">
                <a class="detail-item" href="pages/media/infographic.html"><span class="detail-num" style="font-size:9px">ig</span> คู่มือการอบรม infographic</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">qn</span> แบบสอบถามความพึงพอใจการอบรม infographic</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">ed</span> คู่มือ edmodo</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">qne</span> แบบสอบถามการอบรม edmodo</a>
              </div>
            </div>
          </div>

          <!-- 7. สื่อดิจิตอล ( Digital media ) -->
          <div class="course-card card-media reveal" role="article" aria-labelledby="card-digital-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-digital')">›</div>
            <div class="card-icon icon-media">📺</div>
            <h3 class="card-title" id="card-digital-title">สื่อดิจิตอล ( Digital media )</h3>
            <p class="card-desc">Digital Media สื่อดิจิตอล, Infographic และสื่อ e-learning</p>
            <div class="card-topics">
              <span class="topic-tag">Digital</span><span class="topic-tag">Media</span>
            </div>
            <div class="course-detail" id="detail-digital">
              <div class="detail-grid">
                <a class="detail-item" href="pages/media/digital-media.html"><span class="detail-num" style="font-size:9px">dm</span> Digital Media สื่อดิจิตอล</a>
                <a class="detail-item" href="pages/media/infographic.html"><span class="detail-num" style="font-size:9px">ig</span> Infographic</a>
                <a class="detail-item" href="pages/media/assignments.html"><span class="detail-num" style="font-size:9px">ตง</span> ตามงาน</a>
                <a class="detail-item" href="pages/media/elearning.html"><span class="detail-num" style="font-size:9px">el</span> สื่อ e-learning</a>
              </div>
            </div>
          </div>

          <!-- 8. แบบทดสอบ Online -->
          <div class="course-card card-about reveal reveal-delay-1" role="article" aria-labelledby="card-test-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-test')">›</div>
            <div class="card-icon icon-html">📝</div>
            <h3 class="card-title" id="card-test-title">แบบทดสอบ Online</h3>
            <p class="card-desc">ทำแบบทดสอบออนไลน์เพื่อประเมินผลการเรียน</p>
            <div class="card-topics">
              <span class="topic-tag">Quiz</span><span class="topic-tag">Exam</span>
            </div>
            <div class="course-detail" id="detail-test">
              <div class="detail-grid">
                <a class="detail-item" href="pages/media/quiz.html"><span class="detail-num" style="font-size:9px">qz</span> แบบทดสอบ online</a>
              </div>
            </div>
          </div>

          <!-- 9. Main Menu -->
          <div class="course-card card-about reveal reveal-delay-2" role="article" aria-labelledby="card-main-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-main')">›</div>
            <div class="card-icon icon-joomla">📋</div>
            <h3 class="card-title" id="card-main-title">Main Menu</h3>
            <p class="card-desc">ผลงานครูดีเด่น, กิจกรรมเพื่อสังคม, โครงการขาเทียมพระราชทาน</p>
            <div class="card-topics">
              <span class="topic-tag">ผลงาน</span><span class="topic-tag">กิจกรรม</span>
            </div>
            <div class="course-detail" id="detail-main">
              <div class="detail-grid">
                <a class="detail-item" href="pages/activities/donate-aluminium.html"><span class="detail-num" style="font-size:9px">ขา</span> บริจาคอลูมิเนียม ทำขาเทียม</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">hm</span> home</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">พด</span> พระราชดำรัส</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">yt</span> youtube</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">พค</span> พูดคุย</a>
                <a class="detail-item" href="pages/activities/paint.html"><span class="detail-num" style="font-size:9px">pt</span> สอนวาดรูปด้วย Paint</a>
                <a class="detail-item" href="pages/activities/prosthetic-leg.html"><span class="detail-num" style="font-size:9px">ขท</span> โครงการขาเทียมพระราชทาน</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">ผง</span> ผลงานครู</a>
                <a class="detail-item" href="pages/activities/award-school.html"><span class="detail-num" style="font-size:9px">คร</span> ครูดีเด่นระดับโรงเรียน</a>
                <a class="detail-item" href="pages/activities/donate-hair.html"><span class="detail-num" style="font-size:9px">ผม</span> บริจาคเส้นผมเพื่อผู้ป่วยโรคมะเร็ง</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">คส</span> คำพ่อสอน</a>
                <a class="detail-item" href="pages/activities/project-eval.html"><span class="detail-num" style="font-size:9px">ปม</span> ประเมินโครงงาน</a>
                <a class="detail-item" href="pages/activities/netgen.html"><span class="detail-num" style="font-size:9px">ng</span> NetGen</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">sv</span> แจ้งย้าย server</a>
                <a class="detail-item" href="pages/activities/award-education.html"><span class="detail-num" style="font-size:9px">ฝก</span> ครูดีเด่นระดับฝ่ายการศึกษา</a>
                <a class="detail-item" href="pages/activities/mos.html"><span class="detail-num" style="font-size:9px">mo</span> MOS รอบ 2</a>
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">m3</span> ภาษา html ม.3 ภาคเรียนที่2</a>
                <a class="detail-item" href="#stem"><span class="detail-num" style="font-size:9px">st</span> stem</a>
              </div>
            </div>
          </div>

          <!-- 10. ROBOT TEAM -->
          <div class="course-card card-flash reveal reveal-delay-3" role="article" aria-labelledby="card-robot-title">
            <div class="card-arrow" tabindex="0" onclick="toggleDetail('detail-robot')">›</div>
            <div class="card-icon icon-cpp">🤖</div>
            <h3 class="card-title" id="card-robot-title">ROBOT TEAM</h3>
            <p class="card-desc">ทีมหุ่นยนต์โรงเรียนยอแซฟอุปถัมภ์</p>
            <div class="card-topics">
              <span class="topic-tag">Robot</span><span class="topic-tag">Innovation</span>
            </div>
            <div class="course-detail" id="detail-robot">
              <div class="detail-grid">
                <a class="detail-item" href="#"><span class="detail-num" style="font-size:9px">rb</span> Robot Team Info</a>
              </div>
            </div>
          </div>
'''

start_pattern = '<div class="courses-grid">'
end_pattern = '</div>\n      </div>\n    </section>\n\n    <!-- ===================== STEM EDUCATION'

start_idx = html.find(start_pattern)
end_idx = html.find(end_pattern)

if start_idx != -1 and end_idx != -1:
    new_html = html[:start_idx + len(start_pattern) + 1] + new_cards + html[end_idx:]
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("Replaced course cards with the 10 menus successfully.")
else:
    print("Could not find replacement boundaries.")
