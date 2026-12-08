(function(){
"use strict";
const R=String.raw,P=Math.PI,E=Math.exp,C=Math.cos,S=Math.sin;
const M=latex=>({latex}),T=(...pairs)=>({table:pairs}),F=(flow,labels)=>({flow,labels}),st=(title,...lines)=>({title,lines});
const frac=(a,b)=>R`\frac{`+a+"}{"+b+"}",exp=x=>"e^{"+x+"}",sg=n=>n<0?"-":"+",cf=(n,x)=>n===1?x:n===-1?"-"+x:String(n)+x,add=(x,n)=>n===0?x:x+sg(n)+Math.abs(n),signed=(n,x)=>n===0?"":sg(n)+cf(Math.abs(n),x),poly=(a,b)=>add("s^2"+signed(a,"s"),b),L=x=>R`\mathcal L\{`+x+R`\}`,I=x=>R`\mathcal L^{-1}\left\{`+x+R`\right\}`,box=x=>R`\boxed{`+x+"}",cases=rows=>R`\begin{cases}`+rows.map(x=>x.join("&")).join(R`\\`)+R`\end{cases}`,align=(...lines)=>R`\begin{aligned}`+lines.join(R`\\`)+R`\end{aligned}`,u=c=>"u(t-"+c+")",shift=c=>"(t-"+c+")";
const A1=R`\mathcal L\{af+bg\}=aF+bG`,A3=R`\mathcal L\{u(t-c)g(t-c)\}=e^{-cs}G(s)`,A2a=R`\mathcal L\{y'\}=sY-y(0)`,A2b=R`\mathcal L\{y''\}=s^2Y-sy(0)-y'(0)`;
const basic={one:R`\mathcal L\{1\}=\frac1s`,power:R`\mathcal L\{t^n\}=\frac{n!}{s^{n+1}}`,exp:R`\mathcal L\{e^{at}\}=\frac1{s-a}`,ep:R`\mathcal L\{t^ne^{at}\}=\frac{n!}{(s-a)^{n+1}}`,sin:R`\mathcal L\{\sin(\omega t)\}=\frac{\omega}{s^2+\omega^2}`,cos:R`\mathcal L\{\cos(\omega t)\}=\frac{s}{s^2+\omega^2}`,delta:R`\mathcal L\{\delta(t-c)\}=e^{-cs}`};
const data={};
function def(id,steps,plot){if(data[id])throw Error(id);data[id]={steps,plot}}
const curve=(f,end=5,desc="最终时域函数 y(t) / f(t) 的图像。")=>({segments:[[0,end,f]],cuts:[],desc});
const segmented=(segments,cuts,desc)=>({segments,cuts,desc});
const terms={
"G1Q01":[[R`\frac{s}{s^2+4}`,R`\frac{s}{s^2+2^2}`,R`\cos(2t)`,"cos","分子为 s，分母频率为 2。"],[R`\frac2{s-8}`,R`2\cdot\frac1{s-8}`,R`2e^{8t}`,"exp","指数系数为 +8，外部系数 2 保留。"],[R`\frac{24}{s^5}`,R`\frac{4!}{s^{4+1}}`,R`t^4`,"power","5=n+1，故 n=4，4!=24。"]],
"G1Q02":[[R`\frac{5s}{s^2+16}`,R`5\frac{s}{s^2+4^2}`,R`5\cos(4t)`,"cos","频率为 4，余弦系数 5。"],[R`\frac{21}{s^2+49}`,R`3\frac7{s^2+7^2}`,R`3\sin(7t)`,"sin","分子须为频率 7，21=3×7。"],[R`\frac{120}{s^5}`,R`5\frac{4!}{s^{4+1}}`,R`5t^4`,"power","120=5×24，故系数为 5。"]],
"G1Q10":[[R`\frac{10}{s+2}`,R`10\frac1{s-(-2)}`,R`10e^{-2t}`,"exp","s+2 对应指数 −2。"],[R`\frac9s`,R`9\frac1s`,"9","one","常数 1 的变换为 1/s。"],[R`\frac3{s^5}`,R`\frac18\frac{4!}{s^5}`,R`\frac{t^4}{8}`,"power","3/24=1/8。"]],
"G4Q01":[[R`-\frac3{s^2+9}`,R`-\frac3{s^2+3^2}`,R`-\sin(3t)`,"sin","频率 3，前面的负号保留。"],[R`-\frac{24}{(s-6)^5}`,R`-\frac{4!}{(s-6)^{4+1}}`,R`-t^4e^{6t}`,"ep","n=4，指数系数 6，4!=24。"],[R`-\frac{96}{s^5}`,R`-4\frac{4!}{s^5}`,R`-4t^4`,"power","−96/24=−4。"]],
"G4Q04":[[R`-\frac{3s}{s^2+16}`,R`-3\frac{s}{s^2+4^2}`,R`-3\cos(4t)`,"cos","分子为 s，频率 4。"],[R`-\frac{10}{s^2+25}`,R`-2\frac5{s^2+5^2}`,R`-2\sin(5t)`,"sin","频率 5，−10/5=−2。"],[R`-\frac{12}{(s-8)^4}`,R`-2\frac{3!}{(s-8)^{3+1}}`,R`-2t^3e^{8t}`,"ep","n=3，3!=6，所以系数 −2。"]]
};
const termGraphs={
G1Q01:[t=>C(2*t)+2*E(8*t)+t**4,.8],G1Q02:[t=>5*C(4*t)+3*S(7*t)+5*t**4,2],G1Q10:[t=>10*E(-2*t)+9+t**4/8,4],G4Q01:[t=>-S(3*t)-t**4*E(6*t)-4*t**4,1.1],G4Q04:[t=>-3*C(4*t)-2*S(5*t)-2*t**3*E(8*t),.8]};
for(const [id,ts] of Object.entries(terms)){
const steps=[st("使用 A1 线性性拆分","原式由三个分式相加组成，分别逆变换，保留原来的正负号。",M(A1),M("f(t)="+ts.map(x=>I(x[0])).join("+")))];
ts.forEach((x,i)=>steps.push(st("第 "+(i+1)+" 项：匹配公式",x[4],M(basic[x[3]]),M(x[0]+"="+x[1]),M(I(x[0])+"="+x[2]))));
steps.push(st("合并完整答案","将三项相加。下表对应每一项的原式与时域结果。",T(...ts.map(x=>[x[0],x[2]])),M(box("f(t)="+ts.map(x=>x[2]).join("+").replace(/\+\-/g,"-")))));
def(id,steps,curve(...termGraphs[id]));
}
def("G1Q04",[st("识别幂函数形式","分母为 s 的四次方，优先查幂函数公式。",M(basic.power)),st("确定 n 并计算阶乘",M("n+1=4\\quad\\Rightarrow\\quad n=3"),M("3!=3\\cdot2\\cdot1=6")),st("查表逆变换","分子恰好等于 3!，不需要再乘额外系数。",M(R`\frac6{s^4}=\frac{3!}{s^{3+1}}`),M(box("f(t)=t^3")))],curve(t=>t**3,3));
const pf=[
["G1Q03","1","s^2-9",[3,-3],["1/6","-1/6"],R`\frac{e^{3t}-e^{-3t}}6`,t=>(E(3*t)-E(-3*t))/6,1.5],
["G1Q05","-s-7","s^2+5s+4",[-1,-4],["-2","1"],R`-2e^{-t}+e^{-4t}`,t=>-2*E(-t)+E(-4*t),5],
["G1Q06","-2s-16","s^2+8s+15",[-3,-5],["-5","3"],R`-5e^{-3t}+3e^{-5t}`,t=>-5*E(-3*t)+3*E(-5*t),3],
["G1Q14","s","(s-6)(s+4)(s+10)",[6,-4,-10],["3/80","1/15","-5/48"],R`\frac3{80}e^{6t}+\frac1{15}e^{-4t}-\frac5{48}e^{-10t}`,t=>3*E(6*t)/80+E(-4*t)/15-5*E(-10*t)/48,1]];
function factor(r){return r===0?"s":"(s"+(r>0?"-":"+")+Math.abs(r)+")"}
function rat(q){const v=String(q),m=/^(-?)(\d+)\/(\d+)$/.exec(v);return m?m[1]+frac(m[2],m[3]):v}
function numAt(N,r){return N==="1"?1:N==="s"?r:N==="-s-7"?-r-7:N==="-2s-16"?-2*r-16:1}
function cover(N,roots,vals,valuesOverride){
const letters="ABC",D=roots.map(factor).join(""),decomp=roots.map((r,i)=>frac(letters[i],factor(r))).join("+");
const rhs=roots.map((r,i)=>letters[i]+roots.filter((_,j)=>j!==i).map(factor).join("")).join("+");
const rows=roots.map((r,i)=>{const factors=roots.filter((_,j)=>j!==i).map(x=>r-x);return M(letters[i]+"="+frac(valuesOverride?valuesOverride[i]:numAt(N,r),factors.map(v=>"("+v+")").join(""))+"="+rat(vals[i]))});
const numeric=roots.map((r,i)=>frac(rat(vals[i]),factor(r))).join("+");
return [st("部分分式：设未知系数","每个不同的一次因子对应一个常数分子。",M(frac(N,D)+"="+decomp),"两边乘公分母，消掉所有分母。",M(N+"="+rhs)),st("Cover-up method：逐个代根","每次令一个因子为零，其他未知系数对应的项消失。",...rows,"代回原分式：",M(frac(N,D)+"="+numeric))];
}
for(const [id,N,D,roots,vals,answer,f,end] of pf){
def(id,[st("分母因式分解","先把分母化为不同的一次因子的乘积，找出每个根。",M(D+"="+roots.map(factor).join("")),M("s="+roots.join(R`,\quad `))),...cover(N,roots,vals),st("查表并合并","每项均匹配指数函数公式。",M(basic.exp),T(...roots.map((r,i)=>[frac(rat(vals[i]),factor(r)),rat(vals[i])+exp(cf(r,"t"))])),M(box("f(t)="+answer)))],curve(f,end));
}
const quads=[["G1Q07",3,3,5,3,t=>E(-3*t)*(5*C(3*t)-4*S(3*t))],["G1Q08",4,2,1,14,t=>E(-4*t)*(C(2*t)+5*S(2*t))],["G1Q12",0,9,5,-2,t=>5*C(9*t)-2*S(9*t)/9]];
function qSteps(a,w,m,n){
const B=n-m*a,A=a===0?"s":"s+"+a,D="("+A+")^2+"+w*w,N=add(cf(m,"s"),n),pol=poly(2*a,a*a+w*w),en=a===0?"":exp("-"+a+"t"),cos=en+R`\cos(`+w+"t)",sin=en+R`\sin(`+w+"t)",sc=Math.abs(B)%w===0?String(Math.abs(B)/w):frac(Math.abs(B),w),sv=(sc==="1"?"":sc)+R`\sin(`+w+"t)",cv=cf(m,R`\cos(`+w+"t)");
const res=en?en+R`\left[`+cv+sg(B)+sv+R`\right]`:cv+sg(B)+sv;
return [st("分母配方","一次项系数的一半为 "+a+"，余下常数是频率平方。",M(align(pol+"&=s^2"+signed(2*a,"s")+"+"+a*a+"+"+w*w,"&="+D)),M("a="+a+R`,\quad\omega=`+w)),st("分子凑项","分母中的 s+a 必须与余弦公式的分子匹配。",M("B="+n+"-("+m+")("+a+")="+B),M(align(N+"&="+cf(m,"("+A+")")+sg(B)+Math.abs(B),"&="+box(cf(m,"("+A+")")+sg(B)+Math.abs(B)))),M("F(s)="+frac(cf(m,"("+A+")"),D)+sg(B)+frac(Math.abs(B),D))),st("查公式表","正弦公式的分子必须为频率 "+w+"，因此第二项的系数为 B/ω。",T([frac(A,D),cos],[frac(w,D),sin]),M(frac(B,D)+"="+frac(B,w)+R`\cdot`+frac(w,D)),M(box("f(t)="+res)))];
}
for(const [id,a,w,m,n,f] of quads)def(id,qSteps(a,w,m,n),curve(f,a?3:2));
const ode=[
["G1Q09",-3,-5,-1,0,"0","0"],
["G1Q11",-4,-3,-2,2,"0","0"],
["G1Q13",-5,4,-2,2,R`2\sin(3t)`,R`\frac6{s^2+9}`],
["G1Q15",-5,1,-1,1,R`-2\sin(4t)`,R`-\frac8{s^2+16}`],
["G4Q02",5,-2,-2,2,"0","0"],
["G4Q03",2,1,-1,0,R`-4\sin(3t)`,R`-\frac{12}{s^2+9}`],
["G4Q05",-1,5,-1,1,R`-2\sin(2t)`,R`-\frac4{s^2+4}`],
["G4Q06",1,-3,-1,1,"0","0"],
["G6Q01",5,-4,-2,1,R`2\sin(4t)`,R`\frac8{s^2+16}`],
["G6Q02",0,-4,2,0,"0","0"],
["G6Q03",2,26,1,-2,"0","0"],
["G6Q05",-2,5,0,0,R`-30e^{2t}`,R`-\frac{30}{s-2}`]
];
const forceGraphs={G1Q13:t=>2*S(3*t),G1Q15:t=>-2*S(4*t),G4Q03:t=>-4*S(3*t),G4Q05:t=>-2*S(2*t),G6Q01:t=>2*S(4*t)};
for(const [id,a,b,y0,v0,h,H] of ode){
const d1=add("sY",-y0),d2=add("s^2Y"+signed(-y0,"s"),-v0),D=poly(a,b),constN=v0+a*y0,initial=(y0===0?"":cf(y0,"s"))+(constN===0?"":(y0===0?String(constN):sg(constN)+Math.abs(constN))),rhs=(H==="0"?"":H)+(initial?(H==="0"?"":initial[0]==="-"?"":"+")+initial:""),Y=frac(rhs||"0",D);
const steps=[
st("写出 A2 微分公式并代入初值","不要在求导变换时漏掉初值。",M("y(0)="+y0+R`,\quad y'(0)=`+v0),M(A2a),M(L("y'")+"="+d1),M(A2b),M(L("y''")+"="+d2)),
st("变换右端输入",h==="0"?"右端为零。":"使用公式表，再保留外部常数及符号。",...(h==="0"?[]:[M(id==="G6Q05"?basic.exp:basic.sin)]),M(L(h)+"="+H)),
st("对整个微分方程使用 A1","把上两步结果代入方程，先不要相除。",M("("+d2+")"+(a===0?"":sg(a)+cf(Math.abs(a),"("+d1+")"))+(b===0?"":sg(b)+cf(Math.abs(b),"Y"))+"="+H)),
st("收集 Y(s) 并移项","将所有 Y 项放左侧，初值相关项移至右侧。",M("("+D+")Y-"+ "("+ (initial||"0")+")="+H),M("("+D+")Y="+(rhs||"0"))),
st("相除求 Y(s)","除以 Y 的系数。",M(box("Y(s)="+Y)))
];
let graph=curve(forceGraphs[id]||(()=>0),4,"右端输入 h(t) 的图像（题目只要求 Y(s)，不把输入误作系统响应）。");
if(id==="G6Q02"){
steps.push(st("逆变换：因式分解与 Cover-up",M(R`Y=\frac{2s}{(s-2)(s+2)}=\frac A{s-2}+\frac B{s+2}`),M(R`2s=A(s+2)+B(s-2)`),M(R`s=2:\ 4=4A\Rightarrow A=1`),M(R`s=-2:\ -4=-4B\Rightarrow B=1`),T([R`\frac1{s-2}`,R`e^{2t}`],[R`\frac1{s+2}`,R`e^{-2t}`]),M(box(R`y(t)=e^{2t}+e^{-2t}`))));graph=curve(t=>E(2*t)+E(-2*t),2,"最终响应，满足 y(0)=2、y′(0)=0。");
}
if(id==="G6Q03"){steps.push(st("逆变换：配方与分子凑项",M(R`s^2+2s+26=(s+1)^2+25`),M(R`s=(s+1)-1`),M(R`Y=\frac{s+1}{(s+1)^2+25}-\frac15\frac5{(s+1)^2+25}`),T([R`\frac{s+1}{(s+1)^2+25}`,R`e^{-t}\cos(5t)`],[R`\frac5{(s+1)^2+25}`,R`e^{-t}\sin(5t)`]),M(box(R`y(t)=e^{-t}\left[\cos(5t)-\frac15\sin(5t)\right]`))));graph=curve(t=>E(-t)*(C(5*t)-S(5*t)/5),5,"最终衰减振荡响应。");}
if(id==="G6Q05"){steps.push(st("逆变换：部分分式及配方",M(R`Y=\frac{-30}{(s-2)[(s-1)^2+4]}`),M(R`Y=\frac A{s-2}+\frac{B(s-1)+C}{(s-1)^2+4}`),M(R`-30=A[(s-1)^2+4]+[B(s-1)+C](s-2)`),M(R`s=2:\ -30=5A\Rightarrow A=-6`),M(R`0=A+B,\quad0=-B+C`),M(R`B=6,\quad C=6`),M(R`Y=-\frac6{s-2}+\frac{6(s-1)}{(s-1)^2+4}+\frac6{(s-1)^2+4}`),T([R`\frac1{s-2}`,R`e^{2t}`],[R`\frac{s-1}{(s-1)^2+4}`,R`e^t\cos(2t)`],[R`\frac2{(s-1)^2+4}`,R`e^t\sin(2t)`]),M(box(R`y(t)=e^t[6\cos(2t)+3\sin(2t)]-6e^{2t}`))));graph=curve(t=>E(t)*(6*C(2*t)+3*S(2*t))-6*E(2*t),2,"最终响应，零初值。");}
def(id,steps,graph);
}
const sw=[
["G2Q01","t",R`\frac1{s^2}`,[[1,"1","t","1","1-t","-x",R`-\frac1{s^2}`,t=>1]],t=>t,4],
["G2Q02","2t-1",R`\frac2{s^2}-\frac1s`,[[1,"1","2t-1","t","1-t","-x",R`-\frac1{s^2}`,t=>t]],t=>2*t-1,4],
["G2Q03","1",R`\frac1s`,[[1,"1","1","t+2","t+1","x+2",R`\frac1{s^2}+\frac2s`,t=>t+2]],()=>1,4],
["G2Q04","t-1",R`\frac1{s^2}-\frac1s`,[[2,"2","t-1","4","5-t","3-x",R`\frac3s-\frac1{s^2}`,()=>4]],t=>t-1,5],
["G2Q05","t^2",R`\frac2{s^3}`,[[1,"1","t^2","0","-t^2","-x^2-2x-1",R`-\frac2{s^3}-\frac2{s^2}-\frac1s`,()=>0]],t=>t*t,4],
["G2Q06","0","0",[[2,"2","0","t^2+3t","t^2+3t","x^2+7x+10",R`\frac2{s^3}+\frac7{s^2}+\frac{10}s`,t=>t*t+3*t]],()=>0,5],
["G2Q07",R`e^{-t}`,R`\frac1{s+1}`,[[1,"1",R`e^{-t}`,R`e^{-2t}`,R`e^{-2t}-e^{-t}`,R`e^{-2}e^{-2x}-e^{-1}e^{-x}`,R`\frac{e^{-2}}{s+2}-\frac{e^{-1}}{s+1}`,t=>E(-2*t)]],t=>E(-t),4],
["G2Q08","-t",R`-\frac1{s^2}`,[[2,"2","-t","t-4","2t-4","2x",R`\frac2{s^2}`,t=>t-4],[3,"3","t-4","1","5-t","2-x",R`\frac2s-\frac1{s^2}`,()=>1]],t=>-t,6],
["G2Q09",R`\sin t`,R`\frac1{s^2+1}`,[[P/2,R`\pi/2`,R`\sin t`,R`2\sin t`,R`\sin t`,R`\cos x`,R`\frac{s}{s^2+1}`,t=>2*S(t)],[P,R`\pi`,R`2\sin t`,R`\cos t`,R`\cos t-2\sin t`,R`2\sin x-\cos x`,R`\frac{2-s}{s^2+1}`,t=>C(t)]],t=>S(t),2*P]];
for(const [id,g,G,changes,f,end] of sw){
const steps=[st("确定初始段","将最早一段视为一直延续的基础函数，之后再用开关修正。",M("g_0(t)="+g),M("F_0(s)="+G))];
let total=g==="0"?"": "("+g+")u(t)",lap=G==="0"?"":G;
for(const [c,cl,old,next,diff,x,H,fn] of changes){
const cx=cl===R`\pi/2`?R`\frac{\pi}{2}`:cl;
steps.push(st("切换点 t="+cl.replace(/\\pi/g,"π")+"：计算变化量","新段减去旧段，而不是直接将新段相加；否则旧段仍会保留。",M("d(t)=("+next+")-("+old+")="+diff),"令 x=t−c，即 t=x+c；先代入再化简。",M("x=t-"+cx+R`,\quad t=x+`+cx),M("d(x+"+cx+")="+x),M("d(t)u(t-"+cx+")=u(t-"+cx+")\\left["+x.replace(/x/g,"(t-"+cx+")")+R`\right]`),M(A3),M(L(x.replace(/x/g,"t"))+"="+H),M("F_{\\rm correction}(s)="+exp("-("+cx+")s")+"\\left("+H+"\\right)")));
total+=(total?"+":"")+"("+diff+")"+u(cx);lap+=(lap?"+":"")+exp("-("+cx+")s")+R`\left(`+H+R`\right)`;
}
steps.push(st("合并各开关并求 Laplace 变换","A1 线性相加。开关打开之前对应项为零，打开之后正好补上新旧段之差。",M(box("f(t)="+total)),T([R`1`,R`1/s`],[R`t`,R`1/s^2`],[R`t^2`,R`2/s^3`]),M(box("F(s)="+lap))));
const seg=[[0,changes[0][0],f],...changes.map((x,i)=>[x[0],changes[i+1]?.[0]??end,x[7]])];
def(id,steps,segmented(seg,changes.map(x=>[x[0],x[1].replace(/\\pi/g,"π")]),"原始分段函数：虚线为切换点；跳跃处不连接两段。"));
}
for(const [id,k,a,b] of [["G5Q01",4,3,4],["G5Q02",2,4,7]]){
const rhs=frac(k+exp("-"+a+"s")+"-"+k+exp("-"+b+"s"),"s^2");
def(id,[st("识别右端两个斜坡","基础斜坡为 t；两个斜坡的开启时间不同。",M(basic.power),M(R`\mathcal L\{t\}=\frac1{s^2}`),M(A3)),st("分别变换两个开关项",M(L(k+shift(a)+u(a))+"="+frac(k+exp("-"+a+"s"),"s^2")),M(L("-"+k+shift(b)+u(b))+"=-"+frac(k+exp("-"+b+"s"),"s^2")),M("H(s)="+rhs)),st("对左侧使用 A2","零初值使导数变换没有额外项。",M(A2b),M("y(0)=y'(0)=0"),M("(s^2+25)Y="+rhs)),st("相除求 Y(s)",M(box("Y(s)="+frac(k+exp("-"+a+"s")+"-"+k+exp("-"+b+"s"),"s^2(s^2+25)"))))],segmented([[0,a,()=>0],[a,b,t=>k*(t-a)],[b,b+3,()=>k*(b-a)]],[[a,String(a)],[b,String(b)]],"右端斜坡输入 H(t)；题目只要求 Y(s)。"));
}
for(const [id,a,b,c,vals] of [["G5Q03",2,3,8,["1/6","-1/2","1/3"]],["G5Q04",1,3,7,["1/3","-1/2","1/6"]],["G6Q06",1,3,9,["1/3","-1/2","1/6"]]]){
const D="s"+factor(a)+factor(b),base=vals.map((v,i)=>rat(v)+(i===0?"":exp(cf([0,a,b][i],"t")))).join("+").replace(/\+\-/g,"-"),del=vals.map((v,i)=>rat(v)+(i===0?"":exp(cf([0,a,b][i],shift(c))))).join("+").replace(/\+\-/g,"-");
const value=v=>{const p=v.split("/").map(Number);return p[0]/(p[1]||1)},f=t=>value(vals[0])+value(vals[1])*E(a*t)+value(vals[2])*E(b*t);
def(id,[st("矩形输入的 Laplace 变换","输入为从 t=0 开始，到切换点关闭的单位阶跃差。",M(A3),M(L("u(t)-"+u(c))+"="+frac("1-"+exp("-"+c+"s"),"s"))),st("A2 零初值并解出 Y",M(A2b),M("y(0)=y'(0)=0"),M("("+poly(-(a+b),a*b)+")Y="+frac("1-"+exp("-"+c+"s"),"s")),M("Y="+frac("1-"+exp("-"+c+"s"),D))),st("分离延迟与基础传递函数",M("Y=(1-"+exp("-"+c+"s")+")G(s)"),M("G(s)="+frac("1",D))),...cover("1",[0,a,b],vals,[1,1,1]),st("查表求基础响应",M(basic.exp),T(...[0,a,b].map((r,i)=>[frac(rat(vals[i]),factor(r)),rat(vals[i])+(r?exp(cf(r,"t")):"")])),M("f(t)="+base)),st("A3：关闭时刻减去延迟响应",M(A3),F([base,del,"y(t)=u(t)\\left["+base+"\\right]-"+u(c)+"\\left["+del+"\\right]"],["t → t − "+c,"乘开关并相减"]),M(box("g(t)="+del)),M("y(t)="+cases([["f(t)","0\\le t<"+c],["f(t)-g(t)","t\\ge "+c]])))],segmented([[0,c,f],[c,c+1,t=>f(t)-f(t-c)]],[[c,String(c)]],"系统响应：关闭输入并不等于关闭系统，之后仍有自然响应。"));
}
def("G5Q05",[st("识别 Dirac delta 冲激","δ(t−4) 是 t=4 的单位冲激，而不是单位阶跃。",M(basic.delta)),st("代入冲激发生时刻","利用筛选性质，积分只取 t=4 的值。",M(R`\int_0^\infty e^{-st}\delta(t-4)\,dt=e^{-4s}`),M(box(R`\mathcal L\{\delta(t-4)\}=e^{-4s}`)))],{impulse:[4,1],desc:"单位冲激：箭头表示面积 1，不是普通函数的高度。"});
for(const [id,w,c] of [["G5Q06",5,4],["G6Q07",4,2]]){
const post=frac(R`\sin(`+w+shift(c)+")",w);
def(id,[st("右端冲激变换","冲激在指定时刻发生。",M(basic.delta),M(L(R`\delta(t-`+c+")")+"="+exp("-"+c+"s"))),st("A2：零初值求 Y",M(A2b),M("(s^2+"+w*w+")Y="+exp("-"+c+"s")),M("Y="+frac(exp("-"+c+"s"),"s^2+"+w*w))),st("查表求未延迟响应","分子需要凑出频率 "+w+"。",M(basic.sin),M(frac("1","s^2+"+w*w)+"="+frac("1",w)+frac(w,"s^2+"+w*w)),M("g(t)="+frac(R`\sin(`+w+"t)",w))),st("A3 延迟",M(A3),F([frac(R`\sin(`+w+"t)",w),post,u(c)+post],["t → t − "+c,"乘单位阶跃函数"])),st("分段函数",M("0\\le t<"+c+":\\quad "+u(c)+"=0"),M("t\\ge "+c+":\\quad "+u(c)+"=1"),M(box("y(t)="+cases([["0","0\\le t<"+c],[post,"t\\ge "+c]]))))],segmented([[0,c,()=>0],[c,c+3,t=>S(w*(t-c))/w]],[[c,String(c)]],"冲激前为零；冲激后为正弦振荡。y 连续，y′ 跳变 1。"));
}
for(const [id,a,w,k,c,d] of [["G5Q07",2,2,1,1,2],["G6Q08",2,1,2,2,5]]){
const b=a*a+w*w,D="(s+"+a+")^2+"+w*w,coef0=k===1?frac(1,b):frac(k,b),ar=a===w?"":frac(a,w),fexpr=x=>coef0+R`\left[1-`+exp("-"+a+x)+R`\left(\cos(`+cf(w,x)+")"+"+"+ar+R`\sin(`+cf(w,x)+R`)\right)\right]`,f=t=>k/b*(1-E(-a*t)*(C(w*t)+a/w*S(w*t)));
def(id,[st("矩形输入变换","开始时刻 c，结束时刻 d。",M(A3),M("H(s)="+frac(k+"("+exp("-"+c+"s")+"-"+exp("-"+d+"s")+")","s"))),st("零初值下求 Y(s)",M(A2a),M(A2b),M("("+poly(2*a,b)+")Y=H(s)"),M("Y="+frac(k+"("+exp("-"+c+"s")+"-"+exp("-"+d+"s")+")","s("+poly(2*a,b)+")"))),st("基础阶跃响应：配方与部分分式","先把两个延迟指数去掉，求 G(s)。",M("G(s)="+frac(k,"s["+D+"]")),M("G(s)="+frac("A","s")+"+"+frac("B(s+"+a+")+C",D)),M(k+"=A["+D+"]+s[B(s+"+a+")+C]"),M("s=0:\\quad "+k+"="+b+"A\\Rightarrow A="+coef0),M("A+B=0,\\quad "+(2*a)+"A+"+a+"B+C=0"),M("B=-"+coef0+",\\quad C=-"+a+coef0),M("G(s)="+coef0+R`\left[\frac1s-`+frac("s+"+a,D)+"-"+ar+frac(w,D)+R`\right]`)),st("查表逆变换",T([R`1/s`,"1"],[frac("s+"+a,D),exp("-"+a+"t")+R`\cos(`+w+"t)"],[frac(w,D),exp("-"+a+"t")+R`\sin(`+w+"t)"]),M("g(t)="+fexpr("t"))),st("应用 A3 并代入指定区间","题目只要求第一个开关已开启、第二个尚未开启的时间段。",M("y(t)="+u(c)+"g(t-"+c+")-"+u(d)+"g(t-"+d+")"),M(c+"\\le t<"+d+":\\quad "+u(c)+"=1,\\quad "+u(d)+"=0"),M(box("y(t)="+fexpr(shift(c)))) )],segmented([[0,c,()=>0],[c,d,t=>f(t-c)],[d,d+3,t=>f(t-c)-f(t-d)]],[[c,String(c)],[d,String(d)]],"完整响应图像；题目所求为两个虚线之间的区间。"));
}
for(const [id,ks,letters] of [["G5Q08",[.7,9,1,4],["d","a","c","b"]],["G6Q04",[1,.2,9,2],["c","a","d","b"]]]){
def(id,[st("从冲激前曲线读初值","图上 t=0 的值为 1，初始斜率为 0。原题没有另外给初值，故由曲线确定。",M("y(0)=1,\\quad y'(0)=0"),M(R`y(t)=\cos t,\quad 0\le t<\pi/2`)),st("对方程变换并求 Y",M(A2b),M(R`(s^2+1)Y-s=Ke^{-\pi s/2}`),M(R`Y=\frac{s}{s^2+1}+\frac{Ke^{-\pi s/2}}{s^2+1}`)),st("查表并应用 A3",T([R`\frac{s}{s^2+1}`,R`\cos t`],[R`\frac1{s^2+1}`,R`\sin t`]),M(R`y(t)=\cos t+Ku(t-\pi/2)\sin(t-\pi/2)`)),st("化简冲激后的函数","由于 cos(t)=−sin(t−π/2)，可合并两个正弦项。",M(R`y(t)=(K-1)\sin(t-\pi/2),\quad t\ge\pi/2`),M(R`y'((\pi/2)^+)-y'((\pi/2)^-)=K`)),st("逐一计算振幅与匹配","K−1 的绝对值决定振幅，符号决定冲激之后最初向上还是向下；K=1 时完全为零。",...ks.map((k,i)=>M("K="+k+":\\quad K-1="+Number((k-1).toFixed(8))+"\\quad\\Longrightarrow\\quad\\text{Graph "+letters[i]+"}")),M(box("\\text{"+ks.map((k,i)=>k+" → "+letters[i]).join(", ")+"}")))],{multi:ks.map((k,i)=>({label:"Graph "+letters[i]+" · K="+k,segments:[[0,P/2,t=>C(t)],[P/2,2*P,t=>(k-1)*S(t-P/2)]],cuts:[[P/2,"π/2"]],desc:"冲激后的振幅为 "+Math.abs(k-1)}))});
}
function node(tag,text){const el=document.createElement(tag);if(text!==undefined)el.textContent=text;return el}
function math(latex){const el=node("div");el.className="delayed-equation";el.dataset.latex=latex;try{if(window.katex){window.katex.render(latex,el,{displayMode:true,throwOnError:false,strict:false});return el}}catch{}el.textContent="\\["+latex+"\\]";return el}
function renderStep(s,i){const el=node("section");el.className="proof-step delayed-step";el.append(node("h3","Step "+(i+1)+" · "+s.title));for(const l of s.lines){if(typeof l==="string")el.append(node("p",l));else if(l.table){const table=node("table");table.className="delayed-formula-table";const head=node("thead"),hr=node("tr");hr.append(node("th","Laplace 域"),node("th","时间域"));head.append(hr);table.append(head);const tb=node("tbody");l.table.forEach(pair=>{const tr=node("tr");pair.forEach(v=>{const td=node("td");td.append(math(v));tr.append(td)});tb.append(tr)});table.append(tb);el.append(table)}else if(l.flow){const b=node("div");b.className="delayed-flow";l.flow.forEach((v,j)=>{if(j){const ar=node("div","↓ "+l.labels[j-1]);ar.className="delayed-arrow";b.append(ar)}b.append(math(v))});el.append(b)}else el.append(math(l.latex))}return el}
function plot(p){if(p.multi){const b=node("div");p.multi.forEach(x=>b.append(plot(x)));return b}const fig=node("figure"),svg=document.createElementNS("http://www.w3.org/2000/svg","svg"),W=680,H=300,L=58,Rt=24,Tp=30,B=45;svg.setAttribute("viewBox","0 0 "+W+" "+H);svg.setAttribute("role","img");svg.setAttribute("aria-label",p.desc);
const imp=p.impulse,end=imp?imp[0]+2:p.segments.at(-1)[1],vals=imp?[0,imp[1]]:p.segments.flatMap(([a,b,f])=>Array.from({length:301},(_,i)=>f(a+(b-a)*i/300))),lo=Math.min(0,...vals),hi=Math.max(0,...vals),span=Math.max(hi-lo,1),ymin=lo-.16*span,ymax=hi+.18*span;
const X=t=>L+t/end*(W-L-Rt),Y=y=>Tp+(ymax-y)/(ymax-ymin)*(H-Tp-B);
function el(tag,attrs,text){const e=document.createElementNS("http://www.w3.org/2000/svg",tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,String(v)));if(text!==undefined)e.textContent=text;svg.append(e);return e}
const unit=10**Math.floor(Math.log10(span/4)),tick=unit*([1,2,5,10].find(x=>x*unit>=span/5)||10);
for(let v=Math.ceil(ymin/tick)*tick;v<=ymax+1e-9;v+=tick){el("line",{x1:L,x2:W-Rt,y1:Y(v),y2:Y(v),stroke:"#dce6e2"});el("text",{x:L-7,y:Y(v)+4,"text-anchor":"end","font-size":12,fill:"#405b53"},String(+v.toPrecision(4)))}
const cuts=imp?[[imp[0],String(imp[0])]]:p.cuts;
for(let j=0;j<=5;j++){const t=end*j/5;if(cuts.some(c=>Math.abs(c[0]-t)<end*.05))continue;el("line",{x1:X(t),x2:X(t),y1:Tp,y2:H-B,stroke:"#e8eeeb"});el("text",{x:X(t),y:H-B+20,"text-anchor":"middle","font-size":12,fill:"#405b53"},String(+t.toFixed(2)))}
el("line",{x1:L,x2:W-Rt,y1:Y(0),y2:Y(0),stroke:"#536c64","stroke-width":1.3});el("line",{x1:L,x2:L,y1:Tp,y2:H-B,stroke:"#536c64","stroke-width":1.3});el("text",{x:14,y:18,"font-size":13,fill:"#18332f"},imp?"δ(t−c)":"函数值");el("text",{x:W-16,y:H-12,"font-size":14,fill:"#18332f"},"t");
cuts.forEach(([c,label])=>{el("line",{x1:X(c),x2:X(c),y1:Tp,y2:H-B,stroke:"#ba7a26","stroke-dasharray":"5 5"});el("text",{x:X(c),y:H-B+20,"text-anchor":"middle","font-size":13,fill:"#9a6119"},label)});
if(imp){const x=X(imp[0]),y=Y(imp[1]);el("line",{x1:x,x2:x,y1:Y(0),y2:y,stroke:"#147d72","stroke-width":3});el("path",{d:"M"+(x-7)+" "+(y+12)+" L"+x+" "+y+" L"+(x+7)+" "+(y+12),stroke:"#147d72","stroke-width":3,fill:"none"});el("text",{x:x+12,y:y+12,"font-size":13,fill:"#147d72"},"面积 = 1")}else{p.segments.forEach(([a,b,f])=>{let d="";for(let i=0;i<=350;i++){const t=a+(b-a)*i/350;d+=(i?"L":"M")+X(t).toFixed(2)+" "+Y(f(t)).toFixed(2)}el("path",{d,fill:"none",stroke:"#147d72","stroke-width":3,"stroke-linejoin":"round"})});p.segments.slice(1).forEach(([t,b,f],i)=>{const l=p.segments[i][2](t),r=f(t);if(Math.abs(l-r)>1e-8)el("circle",{cx:X(t),cy:Y(l),r:4.5,fill:"white",stroke:"#147d72","stroke-width":2});el("circle",{cx:X(t),cy:Y(r),r:4,fill:"#147d72"})})}
fig.className="delayed-plot";fig.append(node("figcaption",p.label||"函数图像 / 输入示意图"),svg,node("p",p.desc));return fig}
function render(q){const d=data[q.id];if(!d)return null;const b=node("div");b.className="delayed-solution";d.steps.forEach((s,i)=>b.append(renderStep(s,i)));if(d.plot)b.append(plot(d.plot));return b}
window.AllWorkedSolutions={render,ids:Object.keys(data)};
})();
