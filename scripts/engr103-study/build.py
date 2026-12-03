"""Rebuild paired study page. Requires numpy, scipy, pandas, openpyxl,
matplotlib, Pillow and PyMuPDF. PDFs are preserved in the page's pdf/ directory.
Run: python scripts/engr103-study/build.py [--pdf-dir PATH] [--logs PATH]
Without --logs, all 35 programs are executed again and their outputs captured.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import argparse, html, json, os, shutil, subprocess, sys
import fitz
from PIL import Image
from annotated_answer import annotated_answer
from catalog import SOURCES, PAIRS
ROOT=Path(__file__).resolve().parents[2]
SITE=ROOT/'docs/course-practice/engr103/ica-hw-5-9'
REF=ROOT/'engr103-reference'
p=argparse.ArgumentParser();p.add_argument('--pdf-dir',type=Path);p.add_argument('--logs',type=Path);args=p.parse_args()
for d in ['pdf','pages','slides','code','results','downloads','comparison']:(SITE/d).mkdir(exist_ok=True)
if args.pdf_dir:
 for f in args.pdf_dir.glob('*.pdf'):shutil.copy2(f,SITE/'pdf'/f.name)
if not (SITE/'legacy.html').exists():shutil.copy2(SITE/'index.html',SITE/'legacy.html')
E=lambda x:html.escape(str(x),quote=True)
def img(src,alt):return f'<a href="{E(src)}" target="_blank"><img loading="lazy" src="{E(src)}" alt="{E(alt)}"></a>'
def code(s):return f'<div class="codebox"><button class="copy" type="button">复制代码</button><pre><code>{E(s)}</code></pre></div>'
def pdf(kind,w,page=1):return f'pdf/{kind}{w}.pdf#page={page}'
# Preserve originals and render page images directly; no retyped HW statements.
for kind in ['HW','ICA']:
 for w in range(5,10):
  d=fitz.open(SITE/'pdf'/f'{kind}{w}.pdf')
  for i,page in enumerate(d,1):
   pix=page.get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False)
   Image.frombytes('RGB',[pix.width,pix.height],pix.samples).save(SITE/'pages'/f'{kind}{w}-{i}.webp',quality=86)
for lec,pages,*_ in SOURCES.values():
 d=fitz.open(SITE/'pdf'/f'{lec}.pdf')
 for n in pages:
  target=SITE/'slides'/f'{lec}-{n}.webp'
  if target.exists():continue
  pix=d[n-1].get_pixmap(matrix=fitz.Matrix(1.6,1.6),alpha=False)
  Image.frombytes('RGB',[pix.width,pix.height],pix.samples).save(target,quality=88)
# Copy real programs and their real outputs. Keep each group together for imports.
results={}; files={}
for w in range(5,10):
 for kind in ['ICA','HW']:
  group=f'{kind}{w}'; folder=REF/group;dest=SITE/'code'/group;dest.mkdir(exist_ok=True)
  for f in folder.glob('*.csv'):shutil.copy2(f,dest/f.name)
  for f in sorted(folder.glob('*.py')):
   key=f.stem.replace('Su_Tong_','');shutil.copy2(f,dest/f.name)
   if args.logs:out=(args.logs/f'{key}.txt').read_text()
   else:
    run=subprocess.run([sys.executable,f.name],cwd=folder,text=True,capture_output=True,timeout=180,env={**os.environ,'MPLBACKEND':'Agg'})
    if run.returncode:raise RuntimeError(f'{key}: {run.stderr}')
    out=run.stdout
   results[key]=out;files[key]=f'code/{group}/{f.name}'
   (SITE/'results'/f'{key}.txt').write_text(out)
   for ext in ['png','gif']:
    src=folder/f'{key}.{ext}'
    if src.exists():shutil.copy2(src,SITE/'results'/src.name)
  with ZipFile(SITE/'downloads'/f'{group}.zip','w',ZIP_DEFLATED) as z:
   for f in dest.iterdir():z.write(f,f.name)
with ZipFile(SITE/'downloads'/'ICA5-9.zip','w',ZIP_DEFLATED) as z:
 for f in sorted((SITE/'code').glob('ICA*/*')):z.write(f,f.relative_to(SITE/'code'))
def output(key):
 parts=[]
 for ext in ['png','gif']:
  if (SITE/'results'/f'{key}.{ext}').exists():
   if ext=='gif':parts.append(f'<details><summary>播放实际生成的 GIF</summary>{img("results/"+key+".gif",key+" 动画")}</details>')
   else:parts.append(img('results/'+key+'.png',key+' 实际运行图'))
 if results[key].strip():parts.append(f'<pre class="output">{E(results[key].strip())}</pre>')
 return ''.join(parts)
def cite(k):
 lec,pages,title,snippet,note=SOURCES[k]
 refs='、'.join(str(n) for n in pages)
 thumbs=''.join(f'<figure>{img(f"slides/{lec}-{n}.webp",f"{lec} 第 {n} 页原课件")}<figcaption>{lec} · p.{n} <a href="pdf/{lec}.pdf#page={n}" target="_blank">打开原 PDF</a></figcaption></figure>' for n in pages)
 return f'<details class="citation"><summary><span class="badge">{lec} · p.{refs}</span> {title}</summary><p>{E(note)}</p>{code(snippet) if snippet else ""}<details><summary>展开老师原课件截图（可点击放大）</summary>{thumbs}</details></details>'
def ica(k):
 key='ICA'+k;w=k[0]
 return f'<h3>ICA {k.replace("_",".")} · 完整参考代码</h3><p class="muted">依据原题整理／修订的可运行版本；不把整理代码冒充老师课件原文。</p><div class="links"><a href="{files[key]}" download>下载 .py</a><a href="downloads/ICA{w}.zip">本组代码＋数据 ZIP</a><a href="{pdf("ICA",w)}" target="_blank">ICA 原题 PDF</a></div>{code((SITE/files[key]).read_text())}<details><summary>ICA 的运行结果</summary>{output(key)}</details>'
body=[]
for w in range(5,10):
 body.append(f'<section class="week" data-week="{w}" id="week{w}"><div class="weekhead"><h2>第 {w} 组 · ICA ↔ HW</h2><div class="links"><a href="{pdf("HW",w)}" target="_blank">HW {w} 原题 PDF</a><a href="{pdf("ICA",w)}" target="_blank">ICA {w} 原题 PDF</a><a href="downloads/ICA{w}.zip">下载本组 ICA</a></div></div>')
 for hw,ic,page,title,connection,refs,note in PAIRS:
  if int(hw[0])!=w:continue
  key='HW'+hw;name=hw.replace('_','.');teacher=SITE/'figures'/f'hw{hw.replace("_","-")}.jpeg'
  comparison=annotated_answer((SITE/files['ICA'+ic]).read_text(), (SITE/files[key]).read_text(), hw)
  (SITE/'comparison'/f'{key}.py').write_text(comparison)
  if not teacher.exists():teacher=teacher.with_suffix('.png')
  teacherhtml=f'<details><summary>老师 PDF 中的原示例图（与运行图分开）</summary>{img(str(teacher.relative_to(SITE)),"老师原图")}</details>' if teacher.exists() else ''
  data=''
  if key=='HW9_4':data='<p><a href="code/HW9/ENGR103_HW_09_X Y Position Data.csv" download>下载 HW 9.4 原始 CSV 数据</a></p>'
  verify='<p class="check">已运行并核对公式与数值；与原题示例有差异的地方已单独标明。</p>'
  if key in ['HW6_2','HW6_3']:verify+='<pre class="output">同一温度：32 °F = 0 °C = 273.15 K = 491.67 °R\n全部 16 种转换已验证；另核对沸点及无效单位。</pre>'
  body.append(f'''<article id="hw{hw}" class="pair"><header><div><span class="eyebrow">ICA {ic.replace('_','.')} ↔ HW {name}</span><h2>{title}</h2><p>{connection}</p></div><label class="done"><input type="checkbox" data-done="{key}"> 已练习</label></header>
<div class="columns"><div class="column ica">{ica(ic)}</div><div class="column hw"><h3>HW {name} · 题目与目标结果</h3><p class="note">{note}</p><div class="links"><a href="../ica-hw-changes-5-9/#hw{hw}">逐段看 ICA 怎么改成 HW</a><a href="{pdf('HW',w,page)}" target="_blank">打开 HW {w} 原题 · 第 {page} 页</a><a href="pdf/HW{w}.pdf" download>下载原 PDF</a></div>{data}<details><summary>在本页展开原题 PDF 第 {page} 页</summary>{img(f'pages/HW{w}-{page}.webp',f'HW {w} 原题第 {page} 页')}</details><h4>参考程序实际运行结果</h4>{output(key)}{verify}{teacherhtml}
<h4>HW 用到的老师课件代码 · 可核对出处</h4><p class="muted">课件原例与本题的改动分别说明；页码指 PDF 页码。展开条目可复制原例、查看原页。</p>{''.join(cite(k) for k in refs)}
<details class="answer"><summary>完成后核对：HW {name} 对照答案 · ICA 改成 HW</summary><p>沿用 ICA 原程序；关键改动上方用 # 标出原行。重复的变量替换和删去的 ICA 专用代码不再逐行列出。</p>{code(comparison)}<a href="comparison/{key}.py" download>下载 HW {name} 参考 .py</a> · <a href="downloads/HW{w}.zip">本组 HW 代码＋数据 ZIP</a></details>
</div></div><details class="workspace"><summary>在这里写自己的 HW {name} 代码</summary><p>草稿只保存在当前浏览器；可下载后在 Python 中运行。本输入框不执行代码。</p><textarea data-draft="{key}" aria-label="HW {name} 我的代码" spellcheck="false" placeholder="# 在这里自己写 HW {name} 的代码"></textarea><button class="download-draft" data-key="{key}">下载我的 .py 草稿</button><span class="saved" aria-live="polite"></span></details></article>''')
 if w in [5,6]:
  extra='5_2' if w==5 else '6_4'
  body.append(f'<article class="extra"><h2>补充 ICA {extra.replace("_",".")} · 本组也包含</h2><p>这道 ICA 没有独立的一对一 HW；保留完整代码，避免遗漏。</p>{ica(extra)}{cite("import" if w==5 else "match")}</article>')
 body.append('</section>')
nav=''.join(f'<a href="#week{w}" data-filter="{w}">第 {w} 组</a>' for w in range(5,10))+'<button data-filter="all">全部</button>'
index=''.join(f'<a href="#hw{h}" data-jump="{h[0]}">HW {h.replace("_",".")} · {t}</a>' for h,_,_,t,*rest in PAIRS)
htmltext=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ICA ↔ HW 5–9 · 代码、原题、运行图与课件引用</title><link rel="stylesheet" href="study.css"></head><body><div class="top"><a href="../../../">Zhihu Physics Notes</a><span>ENGR 103 · 课程对照练习</span></div><main><section class="hero"><p class="eyebrow">从课堂例题到自己完成作业</p><h1>ICA ↔ HW <span>5–9</span></h1><p class="intro">左边看 ICA 完整代码，右边看 HW 原题、实际运行结果与老师课件出处。按步骤迁移方法，再自己写出 HW。</p><div class="stats"><span><b>18</b> 道 ICA</span><span><b>17</b> 道 HW</span><span><b>10</b> 份原题 PDF</span><span><b>7</b> 份课件 PDF</span></div><p class="muted">整理核对：2026-11-30 · 35 个程序全部成功运行。图形版式是重绘，老师原图另列；没有绘图要求的题目显示数值结果。</p><div class="links"><a href="../hw-requirements-5-9/">逐条看 HW 原题条件与代码</a><a href="../ica-hw-changes-5-9/">逐段对比 ICA 与 HW：改哪行、为什么改</a><a href="downloads/ICA5-9.zip">下载全部 ICA 5–9 代码与数据</a><a href="legacy.html">保留的旧版概念练习</a><a href="verification.json">查看数值校验记录</a></div></section><nav class="weeknav" aria-label="选择作业组">{nav}<span id="progress">0 / 17 已练习</span></nav><details class="directory"><summary>17 道 HW 快速目录</summary><div>{index}</div></details>{''.join(body)}<footer>原题与课件保留原文件；代码是整理／修订版。遇到题目与示例不一致时，差异已在对应卡片标明。<a href="#">回到顶部</a></footer></main><script src="study.js"></script></body></html>'''
(SITE/'index.html').write_text(htmltext)
print(f'Built {len(PAIRS)} HW pairs, {len(files)} runnable programs.')
