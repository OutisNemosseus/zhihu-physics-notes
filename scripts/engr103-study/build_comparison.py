from pathlib import Path
from html import escape as E
from difflib import SequenceMatcher
from lxml import html
import re
HERE=Path(__file__).resolve().parent
SITE=HERE.parents[1]/'docs/course-practice/engr103/ica-hw-5-9'
DEST=SITE.parent/'ica-hw-changes-5-9'
base='../ica-hw-5-9/'
blocks={}
for line in (HERE/'comparison-blocks.txt').read_text().splitlines():
 if ' ' not in line:key=line;blocks[key]=[];continue
 a,b,rest=line.split(' ',2);title,why=rest.split(' | ');blocks[key].append((int(a),int(b),title,why))
provenance = {}
for record in (HERE/'comparison-provenance.txt').read_text().splitlines():
 if '|' not in record:
  key = record
  provenance[key] = {}
 else:
  start, refs, kind, note = record.split('|', 3)
  provenance[key][int(start)] = (refs.split(), kind, note)

def source_note(key, start, pdf):
 if start == 1:
  refs, kind, note = [], '文件信息', '姓名、日期、作业编号与来源说明由参考程序填写。常规导入随示例使用；本段的课件页码不代表整份 HW 出自该页。'
  if key == '6_1':
   refs = ['L05:34']
   note += ' 第 5 行同时导入 FuncAnimation 和 PillowWriter，可直接对应 L05 第 34 页的导入语句。'
 else:
  refs, kind, note = provenance[key][start]
 links = []
 for ref in refs:
  if ref == 'HW':
   href = pdf
   label = 'HW 原题 · p.' + pdf.split('#page=')[1]
  else:
   lecture, page = ref.split(':')
   href = f'pdf/{lecture}.pdf#page={page}'
   label = f'{lecture} · p.{page}'
  links.append(f'<a href="{base+href}" target="_blank" rel="noopener">{label}</a>')
 return '<aside class="attribution"><strong>'+E(kind)+'</strong><p>'+E(note)+'</p>'+' '.join(links)+'</aside>'

source=html.parse(str(SITE/'index.html'))
out=['''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ICA → HW 5–9 · 逐段代码对比</title><link rel="stylesheet" href="../ica-hw-5-9/study.css"><link rel="stylesheet" href="compare.css"></head><body><div class="top"><a href="../../../">Zhihu Physics Notes</a><span>ENGR 103 · 代码对比</span></div><main><section class="hero"><p class="eyebrow">ENGR 103 · 第 5–9 组</p><h1>ICA → HW <span>逐段对比</span></h1><p class="intro">按题看哪些行要改、为什么改。行号对应两份可直接运行的 .py 文件。红色底纹标出 ICA 原行，绿色底纹标出 HW 新行，无底色标记的代码原样保留。两栏使用 Monaco 与 basedpyright Python 语义着色。课件编号后的 p. 是 PDF 页码；说明中另标的行数是该页示例的代码行号。</p><div class="links"><a href="../hw-requirements-5-9/">逐条看 HW 原题条件与代码</a><a href="../ica-hw-5-9/">回到原题与运行图</a></div></section><nav class="weeknav" aria-label="选择作业组">''']
out.extend(f'<a data-weeklink="{w}" href="#week{w}">第 {w} 组</a>' for w in range(5,10));out.append('</nav>')
def column(code,start,changed,label):
 lines=''.join('<div class="line '+('changed' if j in changed else '')+'"><span aria-hidden="true">'+str(start+j)+'</span><code>'+E(s)+'</code></div>' for j,s in enumerate(code))
 return '<div class="pane"><div class="file">'+label+(' · L'+str(start)+'–'+str(start+len(code)-1) if code else '')+'</div><div class="listing" '+(f'data-side="{"ica" if label.startswith("ICA") else "hw"}" data-source-start="{start}" aria-label="{label} 第 {start} 行起" ' if code else '')+'tabindex="0">'+(lines or '<p class="empty">这一侧没有对应代码</p>')+'</div></div>'
for w in range(5,10):
 out.append(f'<section class="week" id="week{w}"><div class="weekhead"><h2>第 {w} 组</h2></div><div class="topics">')
 keys=[k for k in blocks if k[0]==str(w)]
 for k in keys:
  title=source.xpath(f'//article[@id="hw{k}"]/header/div/h2')[0].text
  out.append(f'<a href="#hw{k}">HW {k.replace("_",".")} · {title}</a>')
 out.append('</div>')
 if w in [5,6]:out.append('<p class="muted">'+('ICA 5.2 练习跨文件导入函数。原页将 HW 5.2、5.3 都与 ICA 5.3 配对。' if w==5 else 'ICA 6.4 组合两个长度换算函数，是本组补充练习，没有单独配对的 HW。')+'</p>')
 for k in keys:
  card=source.xpath(f'//article[@id="hw{k}"]')[0];hl=k.replace('_','.');ic=card.xpath('.//header//span')[0].text.split(' ↔ ')[0];hw='HW '+hl
  ica_file=card.xpath('.//div[@class="column ica"]//a[@download]/@href')[0]
  i=(SITE/ica_file).read_text().splitlines();h=(SITE/f'code/HW{w}/Su_Tong_HW{k}.py').read_text().splitlines()
  stages=[(1,1,'文件说明与导入','文件说明标记本题编号和目的。导入项取决于下面实际使用的函数；课件页码用于查找对应示例。')]+blocks[k]+[(len(i)+1,len(h)+1,'','')]
  pdf=card.xpath('.//div[@class="column hw"]//a[contains(@href,"pdf/HW")]/@href')[0]
  icaurl=card.xpath('.//div[@class="column ica"]//a[@download]/@href')[0]
  title=card.xpath('.//header//h2')[0].text
  out.append(f'<article class="pair" id="hw{k}"><header><div><span class="eyebrow">{ic} → {hw}</span><h2>{title}</h2></div></header><div class="links resources"><a href="{base+pdf}">老师 HW 原题</a><a href="{base+icaurl}" download>ICA .py</a><a href="{base}code/HW{w}/Su_Tong_HW{k}.py" download>HW .py</a><a href="{base}#hw{k}">运行结果与课件页码</a></div>')
  for idx,((a,b,title,why),(ea,eb,_,__)) in enumerate(zip(stages,stages[1:])):
   assert 1<=a<=ea<=len(i)+1 and 1<=b<=eb<=len(h)+1
   ia,ha=i[a-1:ea-1],h[b-1:eb-1];lc=set();rc=set()
   for tag,x,y,v,z in SequenceMatcher(None,ia,ha,autojunk=False).get_opcodes():
    if tag!='equal':lc.update(range(x,y));rc.update(range(v,z))
   out.append(f'<details class="block"'+(' open' if idx else '')+f'><summary>{title}</summary><p>{why}</p>{source_note(k,a,pdf)}<div class="diff">'+column(ia,a,lc,ic)+column(ha,b,rc,hw)+'</div></details>')
  out.append('</article>')
 out.append('</section>')
out.append('''<footer><a href="#week5">回到第 5 组</a></footer></main><script>
function route() {
 const target = document.getElementById(location.hash.slice(1));
 const week = target?.closest(".week") || document.getElementById("week5");
 document.querySelectorAll(".week").forEach(el => el.hidden = el !== week);
 document.querySelectorAll("[data-weeklink]").forEach(a => {const active = a.hash === "#" + week.id; a.classList.toggle("active",active); a.setAttribute("aria-current",active ? "true" : "false");});
 if(target) requestAnimationFrame(() => target.scrollIntoView());
}
route(); window.addEventListener("hashchange",route);
</script><script src="compare-loader.js"></script></body></html>''')
(DEST/'index.html').write_text(''.join(out))
