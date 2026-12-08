'use strict';
const $=id=>document.getElementById(id), KEY='lbcc-dec06-laplace-sort-v1', ABC='ABCDEFGHIJKLMNOPQRSTUVWXYZ';
let saved={};try{saved=JSON.parse(localStorage.getItem(KEY))||{}}catch{}
let records=saved.records&&typeof saved.records==='object'?saved.records:{},current=0,group=0,mode='all',drag=null;
const node=(tag,text)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;return e};
function formula(text){const e=node('div');e.className='formula';e.innerHTML=DATA.math[text]||'';if(!e.innerHTML)e.textContent=text;return e}
function rich(text){const f=document.createDocumentFragment();text.split(/\$([^$]+)\$/g).forEach((p,i)=>f.append(i%2?formula(p):document.createTextNode(p)));return f}
function dependencies(q){
 const n=q.steps.length, t=q.steps.map(s=>s.title), edges=[];
 const add=(a,b)=>edges.push([a,b]), chain=()=>{for(let i=1;i<n;i++)add(i-1,i)};
 if(q.steps.slice(0,-1).every(s=>s.focus)){for(let i=0;i<n-1;i++)add(i,n-1)}
 else if(t[0].startsWith('代入初值')&&t[2].startsWith('右端')){for(let i=0;i<3;i++)add(i,3);for(let i=4;i<n;i++)add(i-1,i)}
 else if(q.group===2){const combine=n-2;for(let i=0;i<combine;i++){add(i,combine);if(t[i].startsWith('使用延迟'))add(i-1,i)}add(combine,n-1)}
 else if(q.group===3){add(0,2);add(1,2);add(0,3);add(2,4);add(3,4)}
 else if(t[0].startsWith('分母配方')){add(0,2);add(1,2)}
 else if(t[0].startsWith('识别斜坡')){add(0,1);add(1,3);add(2,3)}
 else if(t[0].startsWith('从冲激之前')){add(0,2);add(1,2);for(let i=3;i<n;i++)add(2,i)}
 else if(t[0].startsWith('冲激的变换')){add(0,1);add(1,2);add(2,4);add(3,4)}
 else if(t[0].startsWith('把矩形输入')){add(0,1);add(1,2);add(2,4);add(3,4)}
 else chain();
 return edges;
}
function validOrder(q,order){return order.length===q.steps.length&&new Set(order).size===order.length&&order.every(i=>Number.isInteger(i)&&i>=0&&i<q.steps.length)&&dependencies(q).every(([a,b])=>order.indexOf(a)<order.indexOf(b))}
function graph(K,label){const fig=node('figure'),cap=node('figcaption','Graph '+label),ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 400 250');svg.setAttribute('role','img');svg.setAttribute('aria-label',`Graph ${label}：冲激前为 cos(t)，冲激后振幅 ${Math.abs(K-1)}，${K===1?'保持为零':K>1?'先上升':'先下降'}`);const limit=Math.max(1.2,Math.abs(K-1)*1.18),X=v=>40+v/6.5*340,Y=v=>125-v/limit*100;function el(tag,attrs,text){const e=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,v));if(text)e.textContent=text;svg.append(e);return e}for(let i=0;i<=6;i++){el('line',{x1:X(i),x2:X(i),y1:20,y2:225,stroke:'#e1e8e5'});el('text',{x:X(i),y:242,'font-size':11,'text-anchor':'middle'},String(i))}for(let i=-2;i<=2;i++){const val=i*limit/2;el('line',{x1:40,x2:380,y1:Y(val),y2:Y(val),stroke:'#e1e8e5'});el('text',{x:35,y:Y(val)+4,'font-size':10,'text-anchor':'end'},val.toFixed(1))}el('line',{x1:40,x2:380,y1:125,y2:125,stroke:'#45665b'});el('line',{x1:X(Math.PI/2),x2:X(Math.PI/2),y1:20,y2:225,stroke:'#c3852a','stroke-dasharray':'4 4'});let d='';for(let j=0;j<=350;j++){const a=j/350*6.3,v=a<Math.PI/2?Math.cos(a):(K-1)*Math.sin(a-Math.PI/2);d+=(j?'L':'M')+X(a).toFixed(2)+' '+Y(v).toFixed(2)}el('path',{d,fill:'none',stroke:'#2867b2','stroke-width':2.3});fig.append(cap,svg);return fig}

const item=()=>DATA.bank[current];
const letters=order=>order.map(i=>ABC[i]).join('');
function permutation(a,n){return Array.isArray(a)&&a.length===n&&new Set(a).size===n&&a.every(i=>Number.isInteger(i)&&i>=0&&i<n)}
function record(q=item()){
 const n=q.steps.length;let r=records[q.id];
 if(!r||!permutation(r.cards,n)||!permutation(r.order,n)){
 const cards=Array.from({length:n},(_,i)=>i);
 for(let i=n-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[cards[i],cards[j]]=[cards[j],cards[i]]}
 if(validOrder(q,cards)){const edge=dependencies(q)[0];if(edge){const a=cards.indexOf(edge[0]),b=cards.indexOf(edge[1]);[cards[a],cards[b]]=[cards[b],cards[a]]}}
 r=records[q.id]={cards,order:Array.from({length:n},(_,i)=>i),submitted:false,done:false,mistakes:0};
 }
 return r;
}
function save(){try{localStorage.setItem(KEY,JSON.stringify({records,current}));$('storage').textContent=''}catch{$('storage').textContent='无法保存到浏览器；本次仍可继续作答。'}}
function eligible(q){const r=records[q.id];return(!group||q.group===group)&&(mode==='all'||mode==='todo'&&!r?.done||mode==='wrong'&&r?.mistakes>0)}
function queue(){return DATA.bank.map((q,i)=>eligible(q)?i:-1).filter(i=>i>=0)}
function navigation(){const done=DATA.bank.filter(q=>records[q.id]?.done).length,wrong=DATA.bank.filter(q=>records[q.id]?.mistakes>0).length;$('stats').textContent='已掌握 '+done+'/'+DATA.bank.length+' 题 · 曾答错 '+wrong+' 题';$('progress').max=DATA.bank.length;$('progress').value=done;$('nav').replaceChildren();DATA.bank.forEach((q,i)=>{if(!eligible(q))return;const b=node('button',q.group+'.'+q.number+(records[q.id]?.done?' ✓':''));b.setAttribute('aria-label',DATA.groups[q.group-1]+'，第 '+q.number+' 题');b.setAttribute('aria-current',String(i===current));b.onclick=()=>show(i);$('nav').append(b)})}
function parseOrder(text,n){const cleaned=text.toUpperCase().replace(/[\s,，、;；>\-→]+/g,'');const a=Array.from(cleaned,c=>ABC.indexOf(c));return permutation(a,n)?a:null}
function clearResult(r){r.submitted=false;r.done=false;$('feedback').replaceChildren();$('solution').open=false}
function setOrder(order){const r=record();if(order.join()!==r.order.join()){r.order=order;clearResult(r)}$('sequence').value=letters(r.order).toLowerCase();$('sequence').removeAttribute('aria-invalid');$('input-status').textContent='';save();drawCards();navigation()}
function moveCard(from,to){const a=record().order.slice();if(from<0||to<0||from>=a.length||to>=a.length||from===to)return;const v=a.splice(from,1)[0];a.splice(to,0,v);setOrder(a)}
function drawCards(){
 const r=record(),q=item(),list=$('options');list.replaceChildren();
 r.order.forEach((letter,pos)=>{
 const st=q.steps[r.cards[letter]],card=node('div');card.className='sort-card';card.dataset.pos=String(pos);
 const handle=node('button','⠿');handle.type='button';handle.className='drag-handle';handle.setAttribute('aria-label','拖动卡片 '+ABC[letter]);handle.title='按住并拖动';handle.onpointerdown=e=>{if(e.button!==0)return;e.preventDefault();handle.setPointerCapture(e.pointerId);drag={from:pos,to:pos,pointer:e.pointerId,handle,card};card.classList.add('dragging')};
 handle.onpointermove=e=>{if(!drag||drag.pointer!==e.pointerId)return;const target=document.elementFromPoint(e.clientX,e.clientY)?.closest('.sort-card');if(target&&list.contains(target)){drag.to=Number(target.dataset.pos);list.querySelectorAll('.drop-target').forEach(el=>el.classList.remove('drop-target'));target.classList.add('drop-target')}if(e.clientY<65)window.scrollBy(0,-12);else if(e.clientY>window.innerHeight-65)window.scrollBy(0,12)};
 const finish=(e,commit)=>{if(!drag||drag.pointer!==e.pointerId)return;const {from,to}=drag;drag=null;card.classList.remove('dragging');list.querySelectorAll('.drop-target').forEach(el=>el.classList.remove('drop-target'));if(commit)moveCard(from,to)};
 handle.onpointerup=e=>finish(e,true);handle.onpointercancel=e=>finish(e,false);handle.onlostpointercapture=e=>finish(e,false);
 const content=node('div');content.className='sort-content';const label=node('span',ABC[letter]);label.className='letter';const heading=node('strong',st.title);const top=node('div');top.className='sort-heading';top.append(label,heading);content.append(top);if(st.focus){const focus=node('div','处理对象：');focus.className='small';focus.append(formula(st.focus));content.append(focus)}if(st.displayLatex&&window.katex){const eq=node('div');eq.className='formula';window.katex.render(st.displayLatex,eq,{displayMode:true,throwOnError:false});content.append(eq)}else if(st.displayLatex){content.append(node('div',st.displayLatex))}else{content.append(formula(st.options[0]));}
 const controls=node('div');controls.className='sort-arrows';for(const [delta,symbol] of [[-1,'↑'],[1,'↓']]){const b=node('button',symbol);b.type='button';b.disabled=pos+delta<0||pos+delta>=r.order.length;b.setAttribute('aria-label',(delta<0?'上移 ':'下移 ')+ABC[letter]);b.onclick=()=>{moveCard(pos,pos+delta);const moved=list.children[pos+delta];moved?.querySelectorAll('.sort-arrows button')[delta<0?0:1]?.focus()};controls.append(b)}
 card.append(handle,content,controls);list.append(card)
 });
}
function feedback(){const q=item(),r=record(),f=$('feedback');f.replaceChildren();f.className='';if(!r.submitted)return;const actual=r.order.map(i=>r.cards[i]),ok=validOrder(q,actual);f.className=ok?'':'bad';f.append(node('strong',ok?'正确！解题顺序成立。':'顺序还不正确。'));if(!ok){const positions=new Map(actual.map((v,i)=>[v,i]));const violations=dependencies(q).filter(([a,b])=>positions.get(a)>positions.get(b));f.append(node('p','存在 '+violations.length+' 处前置步骤依赖错误。可调整后重新提交，或展开下方完整解析。'))}else{f.append(node('p','独立步骤允许互换，不必与参考顺序完全一致。'))}
 const details=node('details');details.append(node('summary','查看参考顺序与逐步解析'));const canonical=q.steps.map((_,i)=>r.cards.indexOf(i));details.append(node('p','一种正确顺序：'+letters(canonical)));const expanded=window.DelayedSolutions?.render(q)||window.AllWorkedSolutions?.render(q);if(expanded){details.append(node('p','下面将原有排序卡片的内容进一步拆解为完整数学推导。'),expanded);f.append(details);return}q.steps.forEach((st,i)=>{const section=node('section');section.className='proof-step';section.append(node('h3',(i+1)+'. '+ABC[canonical[i]]+' · '+st.title),formula(st.options[0]));const p=node('p');p.append(rich(st.explain));section.append(p);details.append(section)});f.append(details)
}
function proof(){const q=item(),r=record();$('proof').replaceChildren();$('proof').append(node('p','参考顺序：'+letters(q.steps.map((_,i)=>r.cards.indexOf(i)))));const expanded=window.DelayedSolutions?.render(q)||window.AllWorkedSolutions?.render(q);if(expanded){$('proof').append(node('p','以下完整推导可能将原排序步骤细分，便于理解。'),expanded);return}q.steps.forEach((st,i)=>{const section=node('section');section.className='proof-step';section.append(node('h3','Step '+(i+1)+' · '+st.title),formula(st.options[0]));const p=node('p');p.append(rich(st.explain));section.append(p);$('proof').append(section)});if(q.answer)$('proof').append(formula(q.answer))}
function show(q,hash=true){current=Math.max(0,Math.min(DATA.bank.length-1,q));const it=item(),r=record();$('exercise').hidden=false;$('empty').hidden=true;$('topic').textContent=DATA.groups[it.group-1];$('title').textContent='原题 '+it.number+' · '+it.title;$('prompt').replaceChildren(rich(it.prompt));$('note').textContent=it.note||'';$('graphs').replaceChildren();(it.graph||[]).forEach((K,i)=>$('graphs').append(graph(K,'abcd'[i])));$('question').textContent='将 '+it.steps.length+' 张解题卡片排成合理顺序';$('sequence').value=letters(r.order).toLowerCase();$('sequence').placeholder=ABC.slice(0,r.order.length).toLowerCase();$('sequence').removeAttribute('aria-invalid');$('input-status').textContent='';$('solution').open=false;drawCards();proof();feedback();navigation();save();if(hash)history.replaceState(null,'','#'+it.id+'-step-1');const list=queue(),idx=list.indexOf(current);$('prev').disabled=idx<=0;$('next').textContent=idx===list.length-1?'返回本组第一题 ↺':'下一题 →'}
function filter(){group=Number($('group').value);mode=$('mode').value;const list=queue();if(list.length)show(list[0]);else{$('exercise').hidden=true;$('empty').hidden=false;navigation()}}
function submit(){const r=record(),q=item(),a=parseOrder($('sequence').value,r.cards.length);if(!a){$('sequence').setAttribute('aria-invalid','true');$('input-status').textContent='请输入每个字母恰好一次：'+ABC.slice(0,r.cards.length);$('sequence').focus();return}setOrder(a);if(r.submitted){feedback();return}r.submitted=true;r.done=validOrder(q,r.order.map(i=>r.cards[i]));if(!r.done)r.mistakes++;save();feedback();navigation()}
$('sequence').oninput=()=>{const r=record(),a=parseOrder($('sequence').value,r.cards.length);if(a){const changed=a.join()!==r.order.join();if(changed){r.order=a;clearResult(r);save();drawCards();navigation()}$('sequence').removeAttribute('aria-invalid');$('input-status').textContent=''}else{$('sequence').removeAttribute('aria-invalid');$('input-status').textContent='输入完整字母后，卡片会自动同步。';$('feedback').replaceChildren()}};
$('sequence').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();submit()}};
$('group').onchange=filter;$('mode').onchange=filter;DATA.groups.forEach((g,i)=>$('group').append(new Option(g,String(i+1))));$('count').textContent=DATA.total+' 张步骤卡';
$('submit').onclick=submit;$('retry').onclick=()=>{const r=record();r.order=r.cards.map((_,i)=>i);clearResult(r);show(current,false)};
function move(delta){const list=queue();if(!list.length){filter();return}const idx=list.indexOf(current),target=idx<0?(delta>0?list.find(i=>i>current)??list[0]:list.slice().reverse().find(i=>i<current)??list.at(-1)):list[(idx+delta+list.length)%list.length];show(target)}
$('next').onclick=()=>move(1);$('prev').onclick=()=>move(-1);$('reset').onclick=()=>{if(confirm('清空全部 52 题的排序练习记录？')){records={};save();filter()}};
function route(){const m=/^#(G[1-6]Q\d{2})(?:-step-\d+)?$/.exec(location.hash);if(!m)return false;const q=DATA.bank.findIndex(q=>q.id===m[1]);if(q<0)return false;show(q,false);return true}
window.addEventListener('hashchange',route);if(!route())show(Number.isInteger(saved.current)?saved.current:0);
