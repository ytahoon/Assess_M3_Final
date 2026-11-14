"""Assess M3: exhaustive primary journeys and important recovery scenarios.
Run: python test_regression.py
Requires Python Playwright + Chromium; no network calls or real pupil data.
"""
from __future__ import annotations
from pathlib import Path
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas
from PIL import Image
import json, tempfile, time, traceback, os
ROOT=Path(__file__).resolve().parent
KEY='ASSESS_M3_HEURISTICS_COMPLETE_V1'
checks=[]
errors=[]

POLY="""() => {window.__saved = {};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>window.__saved[k]??null,setItem:(k,v)=>window.__saved[k]=String(v),removeItem:k=>delete window.__saved[k],clear:()=>window.__saved={}}});}"""
def build(browser, viewport=None, saved=None):
 page=browser.new_page(viewport=viewport or {'width':1440,'height':960},device_scale_factor=1)
 page.on('pageerror',lambda err:errors.append(str(err)))
 page.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body><div id="app"></div></body></html>')
 page.evaluate(POLY)
 if saved:page.evaluate('(stored)=>window.__saved=stored',saved)
 page.add_style_tag(content=(ROOT/'styles.css').read_text())
 page.add_script_tag(content=(ROOT/'app.js').read_text())
 return page

def run(name,func):
 only=os.environ.get('QA_ONLY','');
 if only and only.lower() not in name.lower():return
 try:func(); checks.append((name,'PASS',''));print('PASS',name,flush=True)
 except Exception as ex:
  checks.append((name,'FAIL',str(ex)[:250]));print('FAIL',name,str(ex)[:400],flush=True);traceback.print_exc(limit=2)

def act(page,key):
 loc=page.locator(f'[data-act="{key}"]').first;loc.click(timeout=3500)

def role(page,key):page.locator(f'[data-role="{key}"]').dispatch_event('click')
def nav(page,key):page.locator(f'[data-nav="{key}"]').dispatch_event('click')
def select(page,person):page.locator('#case-switch').select_option(person)
def stage(page,text):assert text.lower() in page.locator('main h1').first.inner_text().lower(),(text,page.locator('main h1').first.inner_text())
def reset(page):
 act(page,'reset');act(page,'confirm-reset');assert page.locator('#case-switch').input_value()=='omar'
def bulk_ocr(page,ack=True):
 act(page,'approve-ocr');assert page.locator('.modal').count()==1
 if ack:page.locator('#ocr-bulk-ack').check();act(page,'confirm-all-ocr')
def bulk_marks(page,ack=True):
 act(page,'accept-all-grades');assert page.locator('.modal').count()==1
 if ack:page.locator('#bulk-ack').check();act(page,'confirm-all-grades')
def complete_review(page,person='omar',gap='confirm',alert='monitor',bulk=True):
 role(page,'teacher') if page.locator('[data-role="teacher"].on').count()==0 else None
 select(page,person)
 act(page,'continue');stage(page,'Verify')
 bulk_ocr(page);stage(page,'Review AI')
 if bulk:bulk_marks(page)
 else:
  for i in range(1,7):
   page.locator(f'[data-q="{i}"]').first.click();act(page,'keep-grade')
  act(page,'approve-grades')
 stage(page,'Learning evidence')
 act(page,'gap-'+gap);act(page,'alert-'+alert);act(page,'approve-gaps')
 stage(page,'Approve feedback');act(page,'publish')
 stage(page,'Results successfully published')

with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 fresh=lambda **kw:build(browser,**kw)

 def t_basics():
  page=fresh();assert 'Good morning, Omar' in page.locator('h1').first.inner_text();
  assert '68%' in page.locator('main').inner_text()
  assert page.locator('#case-switch option').count()==2
  assert page.locator('[data-act="capture-page"]').count()==0
  assert page.get_by_text('Take Photos',exact=False).count()==0
  nav(page,'practice');stage(page,'Your next small challenge');assert 'Not started' in page.locator('main').inner_text()
  page.close()
 run('Initial student dashboard; approved history; practice Not Started; no camera',t_basics)

 def t_upload_steps():
  page=fresh();act(page,'open-upload');assert 'Step 1 of 3' in page.locator('main').inner_text()
  assert page.locator('#exam-picker').count()==1 and page.locator('#upload-files').count()==0
  act(page,'upload-next');assert page.locator('#upload-files').count()==1 and page.locator('#exam-picker').count()==0
  assert page.locator('[data-act="upload-next"]').first.is_disabled()
  act(page,'sample-upload');assert not page.locator('[data-act="upload-next"]').first.is_disabled()
  act(page,'upload-next');assert 'Step 3 of 3' in page.locator('main').inner_text()
  assert page.locator('[data-act="submit-upload"]').count()==1
  act(page,'upload-prev');assert page.locator('#upload-files').count()==1
  act(page,'upload-prev');assert page.locator('#exam-picker').count()==1
  page.close()
 run('Three-step wizard isolates controls and supports safe back navigation',t_upload_steps)

 def t_file_validation():
  page=fresh();act(page,'open-upload');act(page,'upload-next')
  page.locator('#upload-files').set_input_files({'name':'malware.exe','mimeType':'application/octet-stream','buffer':b'This is a test file'})
  assert 'cannot be opened' in page.locator('main').inner_text()
  assert page.locator('[data-act="upload-next"]').first.is_disabled()
  page.locator('#upload-files').set_input_files({'name':'huge.jpg','mimeType':'image/jpeg','buffer':b'x'*(10*1024*1024+4)})
  assert 'over 10 MB' in page.locator('main').inner_text()
  page.close()
 run('Unsupported type and oversized file show actionable errors',t_file_validation)

 def t_real_files():
  with tempfile.TemporaryDirectory() as tmp:
   jpg1=Path(tmp)/'page1.png';jpg2=Path(tmp)/'page2.png';Image.new('RGB',(170,220),'white').save(jpg1);Image.new('RGB',(170,220),'white').save(jpg2)
   pdf=Path(tmp)/'two_pages.pdf';c=canvas.Canvas(str(pdf));c.drawString(70,750,'Page 1 synthetic');c.showPage();c.drawString(70,750,'Page 2 synthetic');c.save()
   page=fresh();act(page,'open-upload');act(page,'upload-next');page.locator('#upload-files').set_input_files([str(jpg1),str(jpg2)])
   assert '2 of 2 pages' in page.locator('main').inner_text()
   act(page,'preview-draft');assert page.locator('.modal img.image-preview').count()==1
   page.locator('.modal button[data-act="close-modal"]').click();act(page,'upload-next');act(page,'submit-upload')
   assert 'My examinations' in page.locator('h1').first.inner_text()
   # another upload with PDF
   act(page,'open-upload');act(page,'upload-next');page.locator('#upload-files').set_input_files(str(pdf));
   assert '2 of 2 pages' in page.locator('main').inner_text()
   act(page,'preview-draft');assert page.locator('iframe.pdf-preview').count()==1
   page.close()
 run('Actual JPG/PNG selection, page previews and two-page PDF demo',t_real_files)

 def t_page_replace():
  page=fresh();act(page,'open-upload');act(page,'upload-next');act(page,'sample-upload')
  page.locator('[data-act="remove-page"][data-index="1"]').click();assert page.locator('[data-act="upload-next"]').is_disabled()
  page.locator('#replace-file').set_input_files({'name':'replacement.jpg','mimeType':'image/jpeg','buffer':b'fake jpeg'}) if False else None
  page.locator('[data-act="choose-page"][data-index="1"]').click();page.locator('#replace-file').set_input_files({'name':'replacement.jpg','mimeType':'image/jpeg','buffer':Image.new('RGB',(2,2)).tobytes()})
  assert not page.locator('[data-act="upload-next"]').is_disabled();page.close()
 run('Remove and replace individual page without losing other valid page',t_page_replace)

 def t_teacher_overview():
  page=fresh();role(page,'teacher');nav(page,'students');assert page.locator('table tbody tr').count()==5
  assert page.locator('[data-act="open-student-case"]').count()==2
  assert 'Omar Ahmed' in page.locator('table').inner_text() and 'Lina Hassan' in page.locator('table').inner_text()
  nav(page,'queue');page.locator('#queue-search').fill('lina');assert page.locator('table tbody tr').count()==1
  page.locator('#queue-search').fill('missingperson');assert page.get_by_text('No matching examinations').count()>0
  act(page,'clear-filters');assert page.locator('table tbody tr').count()==5
  page.close()
 run('All students overview + two live records + search/filter empty state',t_teacher_overview)

 def t_ocr_nav():
  page=fresh();role(page,'teacher');act(page,'continue')
  assert page.locator('[data-q="1"].active').count()>=1
  for i in range(1,6):
   assert page.locator('[data-q="%d"].active'%i).count()>=1
   act(page,'q-next')
  assert page.locator('[data-q="6"].active').count()>=1
  assert page.locator('[data-act="q-next"]').first.is_disabled()
  act(page,'q-prev');assert page.locator('[data-q="5"].active').count()>=1
  page.close()
 run('Six questions navigable consecutively without skipping or overrunning',t_ocr_nav)

 def t_ocr_individual():
  page=fresh();role(page,'teacher');act(page,'continue');act(page,'verify-ocr')
  assert page.locator('[data-q="1"].done').count()==1 and page.locator('[data-q="2"].active').count()==1
  # Teacher may keep as-is despite math answer being incorrect.
  page.locator('#ocr-text').fill('1/2 < 3/4');act(page,'verify-ocr')
  assert page.locator('[data-q="3"].active').count()==1
  page.close()
 run('OCR verifies sequentially; teacher may accept transcription without forced match',t_ocr_individual)

 def t_bulk_gating():
  page=fresh();role(page,'teacher');act(page,'continue');act(page,'approve-ocr');assert page.locator('.modal').count()==1
  act(page,'confirm-all-ocr');assert page.locator('.bulk-ack-error').count()==1
  assert page.locator('#ocr-bulk-ack').count()==1
  page.locator('#ocr-bulk-ack').check();act(page,'confirm-all-ocr');stage(page,'Review AI')
  assert page.get_by_text('Run AI Grading').count()==0
  act(page,'accept-all-grades');act(page,'confirm-all-grades');assert page.locator('.bulk-ack-error').count()==1
  page.locator('#bulk-ack').check();act(page,'confirm-all-grades');stage(page,'Learning evidence');page.close()
 run('Bulk OCR and grades require explicit teacher acknowledgment; auto grading',t_bulk_gating)

 def t_grade_override():
  page=fresh();role(page,'teacher');act(page,'continue');bulk_ocr(page)
  page.locator('[data-q="2"]').first.click();page.locator('#mark').select_option('2');act(page,'verify-grade')
  assert '80%' in page.locator('main').inner_text()
  act(page,'undo-grade');assert '72%' in page.locator('main').inner_text()
  page.locator('[data-q="2"]').first.click();page.locator('#mark').select_option('2');act(page,'verify-grade')
  for i in [1,3,4,5,6]:page.locator(f'[data-q="{i}"]').first.click();act(page,'keep-grade')
  act(page,'approve-grades');assert '2 dated errors' in page.locator('main').inner_text()
  assert page.locator('[data-act="evidence"]').count()>=2
  page.close()
 run('Grade override and undo; confirmed Q2 error removed from evidence count',t_grade_override)

 def t_gap_decisions():
  page=fresh();role(page,'teacher');act(page,'continue');bulk_ocr(page);bulk_marks(page)
  assert page.locator('[data-act="approve-gaps"]').first.is_disabled()
  act(page,'evidence');assert page.locator('.modal.evidence-modal').count()==1
  act(page,'next-evidence');page.locator('.modal button[data-act="close-modal"]').click()
  act(page,'gap-reject');act(page,'alert-dismiss');assert not page.locator('[data-act="approve-gaps"]').first.is_disabled()
  act(page,'approve-gaps');stage(page,'Approve feedback');page.close()
 run('Evidence modal + independent gap rejection/alert dismissal gate',t_gap_decisions)

 def t_publish_privacy():
  page=fresh();role(page,'teacher');act(page,'continue');bulk_ocr(page);bulk_marks(page)
  role(page,'student');nav(page,'progress');assert '72%' not in page.locator('main').inner_text()
  role(page,'teacher');act(page,'continue');act(page,'gap-confirm');act(page,'alert-monitor');act(page,'approve-gaps')
  page.locator('#feedback').fill('Omar did well. Try five fraction diagrams.');act(page,'save-feedback-draft')
  role(page,'student');nav(page,'progress');assert 'Omar did well.' not in page.locator('main').inner_text()
  role(page,'teacher');act(page,'continue');act(page,'publish')
  act(page,'show-results');assert 'TEACHER / STUDENT RESULT RECORD' in page.locator('main').inner_text().upper()
  assert page.locator('#case-switch').input_value()=='omar'
  act(page,'open-reports');assert 'Weekly performance — Omar Ahmed' in page.locator('h1').first.inner_text()
  role(page,'student');nav(page,'progress');assert 'Omar did well.' in page.locator('main').inner_text()
  page.close()
 run('Publication privacy, draft isolation, teacher-only result, student-specific report',t_publish_privacy)

 def t_independent():
  page=fresh();nav(page,'practice');act(page,'start-practice');page.locator('[data-act="practice-choice"][data-question="1"][data-choice="1"]').click()
  select(page,'lina');nav(page,'practice');assert 'Not started' in page.locator('main').inner_text()
  complete_review(page,'lina');role(page,'student');nav(page,'progress')
  assert '72%' in page.locator('main').inner_text()
  select(page,'omar');nav(page,'progress');assert '68%' in page.locator('main').inner_text()
  nav(page,'practice');assert '1/5 answered' in page.locator('main').inner_text()
  page.close()
 run('Independent student practice, results, OCR/grades/alerts and publication',t_independent)

 def t_history_reload():
  page=fresh();complete_review(page,'omar');role(page,'student');nav(page,'exams')
  assert page.locator('[data-act="archived-result"]').count()>=2
  act(page,'open-upload');act(page,'upload-next');act(page,'sample-upload');act(page,'upload-next');act(page,'submit-upload')
  nav(page,'progress');assert '72%' in page.locator('main').inner_text()
  storage=page.evaluate('window.__saved');page2=build(browser,saved=storage)
  nav(page2,'progress');assert '72%' in page2.locator('main').inner_text()
  nav(page2,'exams');assert page2.locator('[data-act="archived-result"]').count()>=3
  page.close();page2.close()
 run('Published history survives a new upload and simulated browser reload',t_history_reload)

 def t_reset_everything():
  page=fresh();nav(page,'practice');act(page,'start-practice');act(page,'practice-choice')
  select(page,'lina');nav(page,'practice');act(page,'start-practice');act(page,'practice-choice')
  role(page,'teacher');act(page,'continue');bulk_ocr(page);bulk_marks(page);act(page,'gap-confirm');act(page,'alert-monitor')
  reset(page);nav(page,'practice');assert 'Not started' in page.locator('main').inner_text();assert page.locator('[data-act="practice-choice"]').count()==0
  select(page,'lina');nav(page,'practice');assert 'Not started' in page.locator('main').inner_text()
  role(page,'teacher');act(page,'continue');stage(page,'Verify');assert '0/6 verified' in page.locator('main').inner_text()
  select(page,'omar');act(page,'continue');stage(page,'Verify');assert '0/6 verified' in page.locator('main').inner_text()
  page.close()
 run('Reset restores both students: zero answers, no approvals or decisions',t_reset_everything)

 def t_reset_after_two_publications():
  page=fresh();complete_review(page,'omar');complete_review(page,'lina')
  role(page,'student');select(page,'lina');nav(page,'practice');act(page,'start-practice')
  page.locator('[data-act="practice-choice"][data-question="1"]').first.click()
  assert '1/5 answered' in page.locator('main').inner_text()
  role(page,'teacher');nav(page,'queue');page.locator('#queue-search').fill('lina')
  reset(page)
  assert page.locator('#case-switch').input_value()=='omar'
  nav(page,'practice');assert 'Not started' in page.locator('main').inner_text()
  nav(page,'progress');assert '68%' in page.locator('main').inner_text() and '72%' not in page.locator('main').inner_text()
  select(page,'lina');nav(page,'practice');assert 'Not started' in page.locator('main').inner_text()
  nav(page,'progress');assert '72%' in page.locator('main').inner_text()
  role(page,'teacher');nav(page,'queue');assert 'Lina Hassan' in page.locator('main').inner_text()
  assert page.locator('#queue-search').input_value()==''
  nav(page,'dashboard');act(page,'continue');stage(page,'Verify');assert '0/6 verified' in page.locator('main').inner_text()
  page.close()
 run('Reset after BOTH students publish clears approvals, practice, filters and returns seed history',t_reset_after_two_publications)

 def t_both_teacher_reports():
  page=fresh();complete_review(page,'omar');complete_review(page,'lina')
  role(page,'teacher');nav(page,'reports')
  assert 'Lina Hassan' in page.locator('main h1').first.inner_text()
  select(page,'omar');nav(page,'reports')
  assert 'Omar Ahmed' in page.locator('main h1').first.inner_text()
  nav(page,'students')
  assert page.locator('[data-act="open-student-case"]').count()==2
  page.close()
 run('Two published assessments retain correct pupil names in teacher reports and overview',t_both_teacher_reports)

 def t_student_identity_and_no_leak():
  page=fresh();select(page,'lina')
  assert 'Lina' in page.locator('main h1').first.inner_text()
  nav(page,'progress')
  assert 'Omar!' not in page.locator('main').inner_text()
  assert '72%' in page.locator('main').inner_text()
  role(page,'teacher');act(page,'continue');bulk_ocr(page);bulk_marks(page)
  role(page,'student');nav(page,'progress')
  assert 'Lina' in page.locator('main').inner_text()
  assert 'AI-proposed' not in page.locator('main').inner_text()
  select(page,'omar');nav(page,'progress')
  assert '68%' in page.locator('main').inner_text()
  page.close()
 run('Student identity and hidden teacher-only changes remain isolated across pupils',t_student_identity_and_no_leak)

 def t_toasts():
  page=fresh();act(page,'open-upload');act(page,'upload-next');act(page,'sample-upload');assert page.locator('.toast').count()==1
  page.wait_for_timeout(4750);assert page.locator('.toast').count()==0
  page.close()
 run('Transient notification disappears before five seconds',t_toasts)

 def t_language():
  page=fresh();act(page,'open-upload');page.locator('#exam-picker').select_option('grade5');page.locator('#language').select_option('German');act(page,'upload-next');act(page,'sample-upload');act(page,'upload-next');act(page,'submit-upload')
  role(page,'teacher');act(page,'continue');assert 'Nenne die Kraft' in page.locator('main').inner_text();bulk_ocr(page);bulk_marks(page)
  act(page,'gap-confirm');act(page,'alert-monitor');act(page,'approve-gaps');act(page,'publish');role(page,'student');nav(page,'practice')
  act(page,'start-practice');assert 'Schwerkraft' in page.locator('main').inner_text();assert 'Ja' in page.locator('main').inner_text()
  page.close()
 run('Grade 5 German questions, localized source, feedback and practice choices',t_language)

 def t_keyboard():
  page=fresh();role(page,'teacher');act(page,'continue');page.keyboard.press('Alt+n');assert page.locator('[data-q="2"].active').count()==1
  page.keyboard.press('Alt+p');assert page.locator('[data-q="1"].active').count()==1
  act(page,'approve-ocr');assert page.locator('.modal').count()==1
  page.keyboard.press('Escape');assert page.locator('.modal').count()==0
  page.close()
 run('Question keyboard shortcuts and Escape dialog behavior',t_keyboard)

 def t_rescan():
  page=fresh();role(page,'teacher');act(page,'continue');page.locator('[data-q="4"]').first.click();act(page,'request-rescan');assert page.locator('[data-act="approve-ocr"]').first.is_disabled();
  assert 'rescan' in page.locator('.toast').inner_text().lower()
  role(page,'student');nav(page,'messages');assert 'Page 2' in page.locator('main').inner_text()
  act(page,'open-rescan');assert page.locator('[data-act="resubmit"]').first.is_disabled()
  act(page,'sample-rescan');assert not page.locator('[data-act="resubmit"]').first.is_disabled()
  act(page,'resubmit');role(page,'teacher');act(page,'continue');assert 'rescan' not in page.locator('h1').first.inner_text().lower()
  page.close()
 run('Blocked OCR during rescan; student replaces only requested page; teacher resumes',t_rescan)

 def t_responsive():
  for w,h in [(390,844),(768,950),(1440,960)]:
   print('RESP START',w,flush=True)
   page=fresh(viewport={'width':w,'height':h});
   for screen in ['dashboard','upload','practice','progress']:
    print('RESP screen',w,screen,flush=True)
    if screen=='upload':page.locator('main [data-act="open-upload"]').first.dispatch_event('click')
    else:nav(page,screen)
    overflow=page.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    assert overflow<=2,(w,screen,overflow)
   role(page,'teacher')
   for screen in ['dashboard','queue','students','reports']:
    print('RESP teacher screen',w,screen,flush=True)
    nav(page,screen)
    overflow=page.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    assert overflow<=2,(w,screen,overflow)
   page.close()
 run('Desktop, tablet and mobile layouts: no horizontal page overflow in main screens',t_responsive)

 def t_errors():assert not errors,errors
 run('No uncaught browser JavaScript errors',t_errors)
 browser.close()

passed=sum(x[1]=='PASS' for x in checks)
report={'passed':passed,'total':len(checks),'failed':[{'name':n,'detail':d} for n,st,d in checks if st=='FAIL'],'results':[{'name':n,'status':st,'detail':d} for n,st,d in checks],'uncaught_errors':errors}
(ROOT/'test-results.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
print(f'RESULT: {passed}/{len(checks)} checks PASS. {len(errors)} browser JS errors')
raise SystemExit(0 if passed==len(checks) else 1)
