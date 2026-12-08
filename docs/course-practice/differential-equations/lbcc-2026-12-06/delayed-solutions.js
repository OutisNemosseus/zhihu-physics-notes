(function(){
"use strict";
const P=Math.PI,S=String.raw,M=latex=>({latex}),step=(title,...lines)=>({title,lines});
const A3=S`\mathcal L^{-1}\{e^{-cs}G(s)\}=u(t-c)g(t-c)`;
const cases=rows=>S`\boxed{f(t)=\begin{cases}`+rows.map(([v,c])=>v+"&"+c).join(S`\\`)+S`\end{cases}}`;
const zero=c=>S`0\le t<`+c,after=c=>S`t\ge `+c,split=(c,g)=>cases([["0",zero(c)],[g,after(c)]]);
const off=c=>S`u(t-`+c+S`)=0\quad\Rightarrow\quad f(t)=0`,on=(c,g)=>S`u(t-`+c+S`)=1\quad\Rightarrow\quad f(t)=`+g;
const singles=[
["3",3,S`\frac1{s^2}`,"t",S`\mathcal L\{t\}=\frac1{s^2}`,"t-3",z=>z,7,"切换前为零，之后以斜率 1 线性增长。"],
null,
["1",1,S`\frac1{s+2}`,S`e^{-2t}`,S`\mathcal L\{e^{at}\}=\frac1{s-a}`,S`e^{-2(t-1)}`,z=>Math.exp(-2*z),5,"t=1 时从 0 跳到 1，随后指数衰减。"],
["1",1,S`\frac{s}{s^2+\pi^2}`,S`\cos(\pi t)`,S`\mathcal L\{\cos(\omega t)\}=\frac{s}{s^2+\omega^2}`,S`\cos(\pi(t-1))`,z=>Math.cos(P*z),6,"t=1 时从 0 跳到 1，随后以周期 2 振荡。"]
];
const params=[[1,1,2,3,"1",1],[2,2,1,5,"2",2],[3,1,-1,4,"3",3],[1,2,3,-2,S`\pi`,P],[2,3,-2,5,"1",1],[3,2,2,1,"2",2],[4,1,-3,2,S`\pi/2`,P/2],[2,2,3,1,S`2\pi`,2*P],[1,3,-1,-4,"3",3],[3,3,-2,-1,S`\pi`,P]];
const sign=n=>n<0?"-":"+",add=(x,n)=>n===0?x:x+sign(n)+Math.abs(n),coef=(n,x)=>n===1?x:n===-1?"-"+x:String(n)+x,frac=(n,d)=>S`\frac{`+n+"}{"+d+"}",exp=x=>"e^{"+x+"}",trig=(name,w,x)=>"\\"+name+"("+coef(w,x)+")";
function quad(p){
const [a,w,m,n,c,time]=p,B=n-m*a,N=add(coef(m,"s"),n),D="(s+"+a+")^2+"+w*w,poly="s^2+"+2*a+"s+"+(a*a+w*w);
const ratio=(num,den)=>num%den===0?String(num/den):frac(num,den);
const sc=Math.abs(B)===w?"":ratio(Math.abs(B),w),signedSin=x=>coef(B<0?-1:1,sc+trig("sin",w,x)),inside=x=>signedSin(x)+sign(m)+coef(Math.abs(m),trig("cos",w,x));
const g=x=>exp(coef(-a,x))+S`\left[`+inside(x)+S`\right]`;
const base=g("t"),post=g("(t-"+c+")"),U="u(t-"+c+")",delay=exp("-"+(c===S`\pi/2`?S`\frac{\pi}{2}`:c)+"s");
const decomp=frac(coef(m,"(s+"+a+")"),D)+sign(B)+frac(Math.abs(B),D),original="F(s)="+delay+frac(N,poly);
const cosS=frac("s+"+a,D),sinS=frac(w,D),cosT=exp("-"+a+"t")+trig("cos",w,"t"),sinT=exp("-"+a+"t")+trig("sin",w,"t");
const before=step("写成分段函数","第一段：当 "+c.replace(/\\pi/g,"π")+" 之前，单位阶跃函数等于零。",M(zero(c)),M(off(c)),"第二段：开关打开之后，保留延迟后的函数。",M(after(c)),M("u(t-"+c+")=1"),"因此最终答案：",M(split(c,post)),"在切换瞬间，指数等于 1、正弦等于 0、余弦等于 1，故 f(c)="+m+"。");
const complete=[
step("分母配方","这道题先处理分母的二次多项式。一次项系数的一半为 "+a+"，因此补成完全平方。",M(S`\begin{aligned}`+poly+"&=s^2+"+2*a+"s+"+a*a+"+"+w*w+S`\\&=`+D+S`\end{aligned}`),"所以：",M("F(s)="+delay+frac(N,D))),
step("分子凑成 s+"+a,"因为分母中出现了 s+"+a+"，所以分子也要凑出 s+"+a+"。在原来的 "+coef(m,"s")+" 中加入再减去 "+m+"×"+a+"，保持等式不变。",M(S`\begin{aligned}`+N+"&="+(n===0?"":String(n))+ (m<0?"-":n===0?"":"+")+coef(Math.abs(m),"(s+"+a+")")+sign(-m*a)+Math.abs(m*a)+S`\\&=\boxed{`+coef(m,"(s+"+a+")")+sign(B)+Math.abs(B)+"}"+S`\end{aligned}`),"于是：",M("F(s)="+delay+S`\left[`+decomp+S`\right]`)),
step("暂时忽略延迟项，查公式表","先不考虑延迟指数，只求有理式的逆变换。",{table:[[cosS,cosT],[sinS,sinT]]},"第一项系数为 "+m+"。第二项的分子必须凑成频率 "+w+"，所以正弦系数为 "+B+"/"+w+"。",M(frac(B,D)+"="+ratio(B,w)+S`\cdot`+sinS),"因此：",M(S`\begin{aligned}g(t)&=`+coef(m,cosT)+sign(B)+sc+sinT+S`\\&=\boxed{`+base+"}"+S`\end{aligned}`)),
step("使用 A3 延迟定理",M(S`e^{-as}G(s)\xrightarrow{\mathcal L^{-1}}u(t-a)g(t-a)`),M("a="+c),"把上一步答案中的每一个 t 都替换成 t−c（包括指数、正弦和余弦中的 t），然后乘以单位阶跃函数。",{flow:[base,post,U+post],labels:["t → t − "+c.replace(/\\pi/g,"π"),"乘以阶跃函数"]}),
before
];
const quizSteps=[
step("识别延迟量","将延迟指数提出。",M(original),M("G(s)="+frac(N,poly)+S`,\qquad c=`+c)),
complete[0],complete[1],
step("拆分为正弦项和余弦项","A1：利用线性性，两个分式共用同一个分母。",M("G(s)="+decomp),M(frac(B,D)+"="+ratio(B,w)+S`\cdot`+sinS)),
complete[2],complete[3],before
];
return {steps:complete,quizSteps,segments:[[0,time,()=>0],[time,time+Math.max(3,2*P/w),t=>Math.exp(-a*(t-time))*(m*Math.cos(w*(t-time))+B/w*Math.sin(w*(t-time)))]],cuts:[[time,c.replace(/\\pi/g,"π")]],desc:"开关打开前为零；空心点为左极限，实心点为切换后的函数值，随后指数衰减振荡。"};
}
function single(o){const [c,time,G,g,formula,post,f,end,desc]=o;return {steps:[
step("识别延迟量","把指数延迟与基础变换分开。",M("F(s)="+exp("-"+c+"s")+"G(s)"),M("G(s)="+G+S`,\quad c=`+c)),
step("查表求基础函数","根据分母、分子选择对应的公式。",M(formula),M(S`g(t)=\mathcal L^{-1}\left\{`+G+S`\right\}=`+g)),
step("使用 A3：先平移，再乘阶跃函数","必须先得到完整的阶跃函数表达式，不能直接写分段结果。",M(A3),{flow:["g(t)="+g,"g(t-"+c+")="+post,"f(t)=u(t-"+c+")"+post],labels:["t → t − "+c,"乘以阶跃函数 u(t − "+c+")"]}),
step("分别代入阶跃函数的 0 和 1","从上一步完整的 f(t) 出发，分别代入两种开关状态。",M(zero(c)),M("u(t-"+c+")=0"),M("f(t)=0\\cdot\\left["+post+"\\right]=0"),M(after(c)),M("u(t-"+c+")=1"),M("f(t)=1\\cdot\\left["+post+"\\right]="+post)),
step("最终分段函数","将上一步的两种情况合并。",M(split(c,post)))
],segments:[[0,time,()=>0],[time,end,t=>f(t-time)]],cuts:[[time,c]],desc};}
function ramp(){return {steps:[
step("拆分两个延迟项","A1：两个指数对应两个切换点。",M(S`F(s)=\frac{e^{-s}}{s^2}-\frac{e^{-3s}}{s^2}`),M(S`c_1=1,\quad c_2=3`)),
step("查表求基础函数","两项共享基础函数。",M(S`\mathcal L\{t\}=\frac1{s^2}`),M(S`g(t)=\mathcal L^{-1}\left\{\frac1{s^2}\right\}=t`)),
step("分别使用 A3","保留两个开关及第二项前的减号。",M(A3),M(S`f(t)=u(t-1)(t-1)-u(t-3)(t-3)`)),
step("前两个区间","两个开关均关闭时为零；第一个打开后开始增长。",M(S`0\le t<1:\quad f(t)=0(t-1)-0(t-3)=0`),M(S`1\le t<3:\quad f(t)=1(t-1)-0(t-3)=t-1`)),
step("最后区间与完整答案","两个开关均打开时 t 抵消。",M(S`t\ge3:\quad f(t)=(t-1)-(t-3)=2`),M(cases([["0",S`0\le t<1`],["t-1",S`1\le t<3`],["2",S`t\ge3`]])))
],segments:[[0,1,()=>0],[1,3,t=>t-1],[3,6,()=>2]],cuts:[[1,"1"],[3,"3"]],desc:"t=1 开始增长，t=3 后两条斜坡相减恒为 2。"};}
function sine(){return {steps:[
step("拆分两项","第一项不延迟，第二项延迟一个周期。",M(S`F(s)=\frac1{s^2+1}-\frac{e^{-2\pi s}}{s^2+1}`),M(S`c=2\pi`)),
step("查表求基础函数","正弦公式取频率为 1。",M(S`\mathcal L\{\sin(\omega t)\}=\frac{\omega}{s^2+\omega^2}`),M(S`g(t)=\mathcal L^{-1}\left\{\frac1{s^2+1}\right\}=\sin t`)),
step("使用 A3","只有第二项乘阶跃函数。",M(A3),M(S`f(t)=\sin t-u(t-2\pi)\sin(t-2\pi)`)),
step("开关之前","第二项为零，保留第一项。",M(S`0\le t<2\pi:\quad u(t-2\pi)=0`),M(S`f(t)=\sin t-0=\sin t`)),
step("开关之后与最终答案","正弦周期为 2π，所以两项完全抵消。",M(S`t\ge2\pi:\quad u(t-2\pi)=1`),M(S`\begin{aligned}f(t)&=\sin t-\sin(t-2\pi)\\&=\sin t-\sin t=0\end{aligned}`),M(cases([[S`\sin t`,S`0\le t<2\pi`],["0",S`t\ge2\pi`]])))
],segments:[[0,2*P,t=>Math.sin(t)],[2*P,3*P,()=>0]],cuts:[[2*P,"2π"]],desc:"一个完整正弦周期之后，两项抵消为零。"};}
function originalSix(){
const d=quad([2,1,-2,1,S`\pi`,P]);
d.steps=[
step("分母配方","这道题比前面多了两个步骤：分母配方、分子凑项，最后再使用 A3 延迟定理。",M(S`\begin{aligned}s^2+4s+5&=s^2+4s+4+1\\&=(s+2)^2+1\end{aligned}`),"所以：",M(S`F(s)=e^{-\pi s}\frac{1-2s}{(s+2)^2+1}`)),
step("分子凑成 s+2","因为分母中出现了 s+2，所以分子也要凑出 s+2。",M(S`\begin{aligned}1-2s&=1-2(s+2)+4\\&=\boxed{-2(s+2)+5}\end{aligned}`),"于是：",M(S`F(s)=e^{-\pi s}\left[\frac{-2(s+2)}{(s+2)^2+1}+\frac{5}{(s+2)^2+1}\right]`)),
step("暂时忽略延迟项，查公式表","先不考虑延迟因子，只处理方括号里的有理式。",{table:[[S`\frac{s+2}{(s+2)^2+1}`,S`e^{-2t}\cos t`],[S`\frac{1}{(s+2)^2+1}`,S`e^{-2t}\sin t`]]},"因此：",M(S`\begin{aligned}g(t)&=-2e^{-2t}\cos t+5e^{-2t}\sin t\\&=\boxed{e^{-2t}(5\sin t-2\cos t)}\end{aligned}`)),
step("使用 A3 延迟定理",M(S`e^{-as}G(s)\xrightarrow{\mathcal L^{-1}}u(t-a)g(t-a)`),"这里的延迟量为：",M(S`a=\pi`),"把上一步答案中的每一个 t 都替换成 t−π，然后乘以 u(t−π)。",{flow:[S`e^{-2t}(5\sin t-2\cos t)`,S`e^{-2(t-\pi)}[5\sin(t-\pi)-2\cos(t-\pi)]`,S`u(t-\pi)e^{-2(t-\pi)}[5\sin(t-\pi)-2\cos(t-\pi)]`],labels:["t → t − π","乘以阶跃函数"]}),
step("写成分段函数","第一段：",M(S`0\le t<\pi`),M(S`u(t-\pi)=0\quad\Rightarrow\quad f(t)=0`),"第二段：",M(S`t\ge\pi`),M(S`u(t-\pi)=1`),"因此最终答案：",M(S`\boxed{f(t)=\begin{cases}0,&0\le t<\pi\\e^{-2(t-\pi)}[5\sin(t-\pi)-2\cos(t-\pi)],&t\ge\pi\end{cases}}`),"注意：指数中的 t 也必须替换成 t−π。图像在 t=π 时从 0 跳到 −2，随后指数衰减振荡。")
];return d;
}
function solution(q,practice){if(practice)return params[q.number-1]?quad(params[q.number-1]):null;if(q.group!==3)return null;if(q.number===2)return ramp();if(q.number===5)return sine();if(q.number===6)return originalSix();return singles[q.number-1]?single(singles[q.number-1]):null;}
function node(tag,text){const x=document.createElement(tag);if(text!==undefined)x.textContent=text;return x}
function renderMath(latex){const x=node("div");x.className="delayed-equation";x.dataset.latex=latex;try{if(window.katex){window.katex.render(latex,x,{displayMode:true,throwOnError:false,strict:false});return x;}}catch{}x.textContent="\\["+latex+"\\]";return x}
function renderStep(s,i){
 const x=node("section");x.className="proof-step delayed-step";x.append(node("h3","Step "+(i+1)+" · "+s.title));
 s.lines.forEach(l=>{
 if(typeof l==="string"){x.append(node("p",l));return}
 if(l.table){const table=node("table");table.className="delayed-formula-table";const head=node("thead"),h=node("tr");h.append(node("th","Laplace 域"),node("th","时间域"));head.append(h);table.append(head);const body=node("tbody");l.table.forEach(pair=>{const row=node("tr");pair.forEach(v=>{const td=node("td");td.append(renderMath(v));row.append(td)});body.append(row)});table.append(body);x.append(table);return}
 if(l.flow){const box=node("div");box.className="delayed-flow";l.flow.forEach((v,j)=>{if(j){const arrow=node("div","↓  "+l.labels[j-1]);arrow.className="delayed-arrow";box.append(arrow)}box.append(renderMath(v))});x.append(box);return}
 x.append(renderMath(l.latex));
 });return x;
}
function plot(p){
const fig=node("figure"),ns="http://www.w3.org/2000/svg",svg=document.createElementNS(ns,"svg"),W=680,H=310,L=58,R=25,T=30,B=45;
svg.setAttribute("viewBox","0 0 "+W+" "+H);svg.setAttribute("role","img");svg.setAttribute("aria-label",p.desc);
const end=p.segments.at(-1)[1],vals=p.segments.flatMap(([a,b,f])=>Array.from({length:301},(_,i)=>f(a+(b-a)*i/300)));
let ymin=Math.min(0,...vals),ymax=Math.max(0,...vals),span=Math.max(ymax-ymin,1);ymin-=.16*span;ymax+=.18*span;
const X=t=>L+t/end*(W-L-R),Y=v=>T+(ymax-v)/(ymax-ymin)*(H-T-B);
function el(tag,attrs,text){const e=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,String(v)));if(text!==undefined)e.textContent=text;svg.append(e);return e}
const unit=Math.pow(10,Math.floor(Math.log10(span/4))),tick=unit*([1,2,5,10].find(x=>x*unit>=span/5)||10);
for(let v=Math.ceil(ymin/tick)*tick;v<=ymax+1e-9;v+=tick){const vv=Math.abs(v)<1e-9?0:v;el("line",{x1:L,x2:W-R,y1:Y(vv),y2:Y(vv),stroke:"#dce6e2"});el("text",{x:L-8,y:Y(vv)+4,"text-anchor":"end","font-size":12,fill:"#405b53"},String(+vv.toFixed(3)))}
for(let t=0;t<=end;t+=end>8?2:1){if(p.cuts.some(c=>Math.abs(c[0]-t)<end*.055))continue;el("line",{x1:X(t),x2:X(t),y1:T,y2:H-B,stroke:"#e8eeeb"});el("text",{x:X(t),y:H-B+20,"text-anchor":"middle","font-size":12,fill:"#405b53"},String(t))}
el("line",{x1:L,x2:W-R,y1:Y(0),y2:Y(0),stroke:"#536c64","stroke-width":1.3});el("line",{x1:L,x2:L,y1:T,y2:H-B,stroke:"#536c64","stroke-width":1.3});
el("text",{x:20,y:18,"font-size":14,fill:"#18332f"},"f(t)");el("text",{x:W-15,y:H-12,"font-size":14,fill:"#18332f"},"t");
p.cuts.forEach(([t,label])=>{el("line",{x1:X(t),x2:X(t),y1:T,y2:H-B,stroke:"#ba7a26","stroke-dasharray":"5 5"});el("text",{x:X(t),y:H-B+21,"text-anchor":"middle","font-size":13,fill:"#9a6119"},label);el("text",{x:X(t),y:19,"text-anchor":"middle","font-size":12,fill:"#9a6119"},"切换点")});
p.segments.forEach(([a,b,f])=>{let d="";for(let i=0;i<=350;i++){const t=a+(b-a)*i/350;d+=(i?"L":"M")+X(t).toFixed(2)+" "+Y(f(t)).toFixed(2)}el("path",{d,fill:"none",stroke:"#147d72","stroke-width":3,"stroke-linejoin":"round"})});
p.segments.slice(1).forEach(([t,b,f],i)=>{const l=p.segments[i][2](t),r=f(t);if(Math.abs(l-r)>1e-8)el("circle",{cx:X(t),cy:Y(l),r:4.8,fill:"#fff",stroke:"#147d72","stroke-width":2});el("circle",{cx:X(t),cy:Y(r),r:4.5,fill:"#147d72"})});
fig.className="delayed-plot";fig.append(node("figcaption","最终分段函数图像"),svg,node("p",p.desc));return fig;
}
function render(q,practice=false){const d=solution(q,practice);if(!d)return null;const x=node("div");x.className="delayed-solution";d.steps.forEach((s,i)=>x.append(renderStep(s,i)));x.append(plot(d));return x}
function feedback(q,i){const d=solution(q,true);if(!d)return null;const x=node("div");x.append(renderStep((d.quizSteps||d.steps)[i],i));if(i===(d.quizSteps||d.steps).length-1)x.append(plot(d));return x}
window.DelayedSolutions={render,feedback};
})();
