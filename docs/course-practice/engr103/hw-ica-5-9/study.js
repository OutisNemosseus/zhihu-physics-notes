'use strict';
const prefix='engr103-reverse-v1:';
function read(key){try{return localStorage.getItem(prefix+key)}catch{return null}}
function save(key,value){try{localStorage.setItem(prefix+key,value);return true}catch{return false}}
function filter(week){document.querySelectorAll('.week').forEach(s=>s.hidden=week!=='all'&&s.dataset.week!==week);document.querySelectorAll('[data-filter]').forEach(b=>{b.classList.toggle('active',b.dataset.filter===week);b.setAttribute('aria-current',b.dataset.filter===week?'true':'false')});}
function route(){const match=location.hash.match(/(?:week|ica)([5-9])/);filter(match?match[1]:'5');if(location.hash){setTimeout(()=>document.getElementById(location.hash.slice(1))?.scrollIntoView(),0)}}
document.querySelectorAll('[data-filter]').forEach(b=>b.addEventListener('click',e=>{if(b.dataset.filter==='all'){e.preventDefault();filter('all');history.replaceState(null,'',location.pathname+'#all')}else{filter(b.dataset.filter)}}));
document.querySelectorAll('[data-jump]').forEach(a=>a.addEventListener('click',()=>filter(a.dataset.jump)));
window.addEventListener('hashchange',()=>{if(location.hash==='#all')filter('all');else route()});
if(location.hash==='#all')filter('all');else route();
function progress(){document.querySelector('#progress').textContent=`${document.querySelectorAll('[data-done]:checked').length} / 18 已练习`}
document.querySelectorAll('[data-done]').forEach(box=>{box.checked=read('done:'+box.dataset.done)==='1';box.addEventListener('change',()=>{save('done:'+box.dataset.done,box.checked?'1':'0');progress()})});progress();
document.querySelectorAll('[data-draft]').forEach(t=>{t.value=read('draft:'+t.dataset.draft)||'';t.addEventListener('input',()=>{const ok=save('draft:'+t.dataset.draft,t.value);t.closest('details').querySelector('.saved').textContent=ok?'草稿已保存在本浏览器':'浏览器未允许保存，请下载草稿'})});
document.querySelectorAll('.download-draft').forEach(b=>b.addEventListener('click',()=>{const t=document.querySelector(`[data-draft="${b.dataset.key}"]`);const url=URL.createObjectURL(new Blob([t.value],{type:'text/x-python;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='My_'+b.dataset.key+'.py';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}));
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{const content=b.parentElement.querySelector('code').textContent;try{await navigator.clipboard.writeText(content);b.textContent='已复制'}catch{b.textContent='请选中代码复制'}setTimeout(()=>b.textContent='复制代码',1600)}));

// Vite publishes the editor and its shared styles with content-based filenames.
async function loadStudyEditors() {
  const base = new URL('../../../assets/python-editor/', document.baseURI);
  const response = await fetch(new URL('manifest.json', base));
  if (!response.ok) throw new Error('Editor manifest unavailable');
  const manifest = await response.json();
  const entry = manifest['study-editors.js'];
  const styles = new Set();
  function collect(chunk) {
    for (const css of chunk.css || []) styles.add(css);
    for (const key of chunk.imports || []) collect(manifest[key]);
  }
  collect(entry);
  await Promise.all([...styles].map(file => new Promise((resolve, reject) => {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = new URL(file, base);
    link.onload = resolve;
    link.onerror = reject;
    document.head.append(link);
  })));
  await import(new URL(entry.file, base));
}
loadStudyEditors().catch(console.error);
