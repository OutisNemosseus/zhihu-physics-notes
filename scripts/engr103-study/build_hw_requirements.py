from pathlib import Path
from html import escape as E
from lxml import html
from urllib.parse import unquote
import re
HERE=Path(__file__).resolve().parent
SITE=HERE.parents[1]/'docs/course-practice/engr103/ica-hw-5-9'
DEST=SITE.parent/'hw-requirements-5-9'
BASE='../ica-hw-5-9/'
data={}
for line in (HERE/'hw-requirements.txt').read_text().splitlines():
 if '|' not in line:
  key=line;data[key]=[]
 else:data[key].append(line.split('|'))
original=html.parse(str(SITE/'index.html'))
out=['''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>HW 5–9 · 逐条题意与代码</title><link rel="stylesheet" href="../ica-hw-5-9/study.css"><link rel="stylesheet" href="../ica-hw-changes-5-9/compare.css"><style>.req{padding:1.05rem 1.4rem;border-top:1px solid var(--line);display:grid;grid-template-columns:minmax(15rem,2fr) minmax(0,3fr);gap:1rem}.req h3{font-size:1rem;margin:0}.req p{margin:.4rem 0}.req .file{background:#edf4f3}.req .listing{max-width:100%}.req .pane{overflow:hidden;border:1px solid var(--line);border-radius:4px;margin:.3rem 0}.req .label{font-size:.85rem;color:#526a71}.req .line code{white-space:pre}.req code{font-variant-ligatures:none}.exercise-links{padding:0 1.4rem 1rem}.topics{padding:.75rem 0}@media(max-width:760px){.req{grid-template-columns:1fr;gap:.35rem;padding:.9rem}}</style></head><body><div class="top"><a href="../../../">Zhihu Physics Notes</a><span>ENGR 103 · Python</span></div><main><section class="hero"><p class="eyebrow">ENGR 103 · 作业原题</p><h1>HW 5–9 <span>逐条题意与代码</span></h1><p class="intro">左侧按 PDF 顺序列出英文条件和中文解释，右侧显示实现该条件的 Python 原行。复合要求拆开列；行号与下载的完整 .py 一致。</p></section><nav class="weeknav" aria-label="选择作业组">''']
out.extend(f'<a href="#week{w}" data-weeklink="{w}">第 {w} 组</a>' for w in range(5,10));out.append('</nav>')
def snippet(lines,a,b,k):
 assert 1<=a<=b<=len(lines),(k,a,b)
 code=''.join(f'<div class="line"><span aria-hidden="true">{n}</span><code>{E(lines[n-1])}</code></div>' for n in range(a,b+1))
 label=f'HW {k.replace("_",".")} · L{a}'+(f'–{b}' if a!=b else '')
 return f'<div class="pane"><div class="file">{label}</div><div class="listing" data-side="hw" data-source-start="{a}" aria-label="{label}">'+code+'</div></div>'
for w in range(5,10):
 keys=[k for k in sorted(data) if int(k[0])==w]
 out.append(f'<section class="week" id="week{w}"><div class="weekhead"><h2>第 {w} 组</h2></div><div class="topics">')
 for k in keys:
  card=original.xpath(f'//article[@id="hw{k}"]')[0]
  title=card.xpath('./header//h2')[0].text
  out.append(f'<a href="#hw{k}">HW {k.replace("_",".")} · {title}</a>')
 out.append('</div>')
 for k in keys:
  card=original.xpath(f'//article[@id="hw{k}"]')[0];pdf=card.xpath('.//div[@class="column hw"]//a[contains(@href,"pdf/HW")]/@href')[0];p=pdf.split('=')[-1]
  filename=f'Su_Tong_HW{k}.py';path=f'code/HW{w}/{filename}';src=(SITE/path).read_text();lines=src.splitlines();title=card.xpath('./header//h2')[0].text
  out.append(f'<article class="pair" id="hw{k}"><template data-full-source>{E(src)}</template><header><div><span class="eyebrow">HW {k.replace("_",".")} · PDF p.{p}</span><h2>{title}</h2></div></header><div class="links exercise-links"><a href="{BASE+pdf}" target="_blank">老师原题与示例图 · p.{p}</a><a href="{BASE+path}" download>下载完整 .py</a><a href="../ica-hw-changes-5-9/#hw{k}">ICA 改动与课件出处</a></div>')
  out.append(f'<section class="req"><div><h3>Write a Python program / Turn in your Python file</h3><p>题面要求将 Python 文件按 LastName_FirstName_HW 命名，并提交 .py；PDF 首页写的是 Moodle。</p></div><div><span class="label">文件要求</span><p><code>{filename}</code></p></div></section>')
  for idx,(spec,en,cn,*extra) in enumerate(data[k],1):
   out.append(f'<section class="req" id="hw{k}-r{idx}"><div><h3>{E(en)}</h3><p>{E(cn)}</p></div><div>')
   if spec=='ref':
    for ref in extra[0].split():
     if ref.startswith('https://'):link=ref;label='原题所列参考资料'
     else:
      lec,page=ref.split(':');link=f'{BASE}pdf/{lec}.pdf#page={page}';label=f'{lec} · PDF p.{page}'
     out.append(f'<a href="{link}" target="_blank" rel="noopener">{label}</a> ')
   else:
    for part in spec.split(','):
     nums=list(map(int,part.split('-')));out.append(snippet(lines,nums[0],nums[-1],k))
   out.append('</div></section>')
  out.append('</article>')
 out.append('</section>')
out.append('''</main><script>function route(){const el=document.getElementById(location.hash.slice(1));const active=el?.closest(".week")||document.getElementById("week5");document.querySelectorAll(".week").forEach(w=>w.hidden=w!==active);document.querySelectorAll("[data-weeklink]").forEach(a=>{a.classList.toggle("active",a.hash==="#"+active.id);a.setAttribute("aria-current",a.hash==="#"+active.id?"true":"false")});if(el)requestAnimationFrame(()=>el.scrollIntoView())}route();addEventListener("hashchange",route)</script><script src="../ica-hw-changes-5-9/compare-loader.js"></script></body></html>''')
DEST.mkdir(exist_ok=True)
(DEST/'index.html').write_text(''.join(out))
