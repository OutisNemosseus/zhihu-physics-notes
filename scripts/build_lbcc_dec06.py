"""Build the 52-question December 6 MTH256 practice bank from the observed assignments."""
import json, math, re
from pathlib import Path
import sympy as S
from latex2mathml.converter import convert
s,t,x=S.symbols('s t x', real=True)
Y=S.Symbol('Y(s)'); U=S.Function('u')
E=S.exp; sin=S.sin; cos=S.cos; pi=S.pi
R=S.Rational
bank=[]; checks=[]
groups=['Wk7-2 · Inverse Laplace Transforms with #31 and #32','Wk8-1 · L.T. with switches','Wk8-2 · Inverse LT with switches','Wk8-3 · Solve DE with LT','Wk8-4 · Solve DE with LT with switches','Wk9-1 · More LT and dirac delta']
def tex(v): return S.latex(S.sympify(v))
def st(title,good,bad,why):
    opts=[good]+list(bad)
    assert len(opts)==4 and len(set(opts))==4,(title,opts)
    return dict(title=title,options=opts,explain=why)
def exprstep(title,v,why,bad=None):
    v=S.sympify(v)
    pool=bad if bad is not None else [-v,v*2,v+1,v-1,v+2]
    chosen=[]
    for b in pool:
        b=S.sympify(b)
        if all(S.simplify(b-a)!=0 for a in [v]+chosen):chosen.append(b)
        if len(chosen)==3:break
    assert len(chosen)==3,(v,pool)
    checks.append((v,chosen))
    return st(title,tex(v),map(tex,chosen),why)
def add(g,n,title,prompt,steps,**kw):
    bank.append(dict(id=f'G{g}Q{n:02}',group=g,number=n,title=title,prompt=prompt,steps=steps,**kw))
def ilt(v):
    # Use a positive transform-time symbol so SymPy omits Heaviside(t).
    z=S.Symbol('z',positive=True)
    raw=S.inverse_laplace_transform(v,s,z).subs(z,t)
    raw=raw.replace(S.sinh,lambda v:(E(v)-E(-v))/2).replace(S.cosh,lambda v:(E(v)+E(-v))/2)
    return S.expand(raw)
def inverse(g,n,F,title='Inverse Laplace transform'):
    F=S.sympify(F); parts=S.Add.make_args(F); steps=[]
    if len(parts)>1:
        for k,p in enumerate(parts):
            ans=ilt(p)
            steps.append(exprstep('查表：单独还原当前这一项',ans,'只处理当前这一项：'+f'${tex(p)}$。幂函数用 n!/s^(n+1)，指数用 1/(s-a)，正弦分子必须有频率，余弦分子必须有 s。保留这一项原来的系数和正负号。'))
            steps[-1]['focus']=tex(p)
    else:
        den=S.denom(F); fact=S.factor(den); apart=S.apart(F,s)
        if fact!=S.expand(fact) and S.degree(den,s)>1 and all(S.degree(f,s)==1 for f,k in S.factor_list(den,s)[1]):
            steps.append(exprstep('先因式分解分母',fact,'把分母写成一次因子的乘积，确定部分分式有哪些项。', [den+1,den-1,-den]))
            steps.append(st('部分分式：消去分母并求系数',tex(apart),[tex(-apart),tex(2*apart),tex(apart+1)],'每个一次因子对应 A/(s-r)。乘回公分母后，代入各根 r，或比较 s 的系数。正确分解为下式；乘回原分母即可检查。'))
        elif S.degree(den,s)==2:
            a=S.expand(den).coeff(s,1)/2; b2=S.simplify(den-(s+a)**2)
            steps.append(st('分母配方',f'(s+({tex(a)}))^2+({tex(b2)})',[f'(s-({tex(a)}))^2+({tex(b2+1)})',tex(den+1),tex(-den)],'使用 s²+2as+c=(s+a)²+(c-a²)。平方后剩余的常数是频率的平方，不是频率本身。'))
            num=S.numer(F); A=S.expand(num).coeff(s,1); B=S.simplify(num-A*(s+a))
            steps.append(st('把分子凑成 s+a',f'({tex(A)})(s+({tex(a)}))+({tex(B)})',[tex(num+1),tex(-num) if num!=0 else '1',tex(num+2)],'余弦项需要分子 s+a。先提取 s 的系数 A，再用 B=原常数−Aa 补足剩余常数。'))
        else:
            steps.append(st('选择幂函数公式',r'\mathcal L^{-1}\{n!/s^{n+1}\}=t^n',[r'\mathcal L^{-1}\{1/s^{n+1}\}=n!t^n',r'\mathcal L^{-1}\{1/s^{n+1}\}=t^{n+1}',r'\mathcal L^{-1}\{n!/s^{n+1}\}=t^{n-1}'],'分母是 s^(n+1)，所以时间的幂次是 n。系数要除以 n!，不能直接照抄分子。'))
    ans=ilt(F)
    steps.append(exprstep('合并：写出完整的时域答案',ans,'线性性允许逐项逆变换后相加。若分母含 s+a，时域有 e^(−at)；正弦项常数分子要除以频率。'))
    assert S.simplify(S.laplace_transform(ans,t,s,noconds=True)-F)==0
    add(g,n,title,'Find the inverse Laplace transform. $F(s)='+tex(F)+'$.',steps)
def ode(g,n,a,b,y0,v0,force=0,full=False,answer=None):
    force=S.sympify(force); P=s*s+a*s+b; H=S.laplace_transform(force,t,s,noconds=True); init=s*y0+v0+a*y0; result=(H+init)/P
    steps=[exprstep("代入初值：L{y′}",s*Y-y0,'表 31：L{y′}=sY−y(0)。直接代入 y(0)，减去负数时变成加号。', [s*Y+y0+1,s*Y-v0-1,Y-y0]),exprstep("代入初值：L{y″}",s*s*Y-s*y0-v0,'表 32：L{y″}=s²Y−sy(0)−y′(0)。y(0) 前有 s，y′(0) 前没有 s。'),exprstep('右端输入的拉普拉斯变换',H,'对右端函数单独查表。零的变换为零；K sin(ωt) 的变换是 Kω/(s²+ω²)；K e^(at) 的变换是 K/(s−a)。'),exprstep('收集 Y：移到右边的总分子',H+init,'把 Y 的系数合并为 s²+as+b。初值项移到右边后为 sy(0)+y′(0)+a y(0)，再加输入变换。'),exprstep('相除：求 Y(s)',result,'用刚得到的右端除以整个 s²+as+b。分母乘在全部分子下面，不只除其中一项。')]
    if full:
        ans=S.sympify(answer) if answer is not None else ilt(result)
        assert S.simplify(S.diff(ans,t,2)+a*S.diff(ans,t)+b*ans-force)==0
        assert S.simplify(ans.subs(t,0)-y0)==0 and S.simplify(S.diff(ans,t).subs(t,0)-v0)==0
        steps.append(exprstep('逆变换：得到 y(t)',ans,'分解 Y(s) 或对二次分母配方，然后按指数、正弦、余弦公式逐项还原。最后代入 t=0 检查两个初值。'))
    prompt=f'Solve for '+('Y(s) and y(t)' if full else 'Y(s)')+r'. $y^{\prime\prime}'+f'+({a})y^{{\prime}}+({b})y={tex(force)},\quad y(0)={y0},\quad y^{{\prime}}(0)={v0}$.'
    add(g,n,'Initial-value problem',prompt,steps)
# Group 1: the exact 15 observed questions.
inverse(1,1,s/(s*s+4)+24/s**5+2/(s-8))
inverse(1,2,120/s**5+21/(s*s+49)+5*s/(s*s+16))
inverse(1,3,1/(s*s-9))
inverse(1,4,6/s**4)
inverse(1,5,(-s-7)/(s*s+5*s+4))
inverse(1,6,(-2*s-16)/(s*s+8*s+15))
inverse(1,7,(5*s+3)/(s*s+6*s+18))
inverse(1,8,(s+14)/(s*s+8*s+20))
ode(1,9,-3,-5,-1,0)
inverse(1,10,9/s+3/s**5+10/(s+2))
ode(1,11,-4,-3,-2,2)
inverse(1,12,(5*s-2)/(s*s+81))
ode(1,13,-5,4,-2,2,2*sin(3*t))
inverse(1,14,s/((s+10)*(s+4)*(s-6)))
ode(1,15,-5,1,-1,1,-2*sin(4*t))
# Group 2: step functions, preserving all original parts.
def piece(n,breaks,values):
    values=list(map(S.sympify,values)); rows=[]
    for i,v in enumerate(values):
        lo=0 if i==0 else breaks[i-1]
        interval=f'{tex(lo)}\\le t'+(f'<{tex(breaks[i])}' if i<len(breaks) else '')
        rows.append(tex(v)+' & '+interval)
    prompt='Write the function using unit steps and find its Laplace transform. $f(t)=\\begin{cases}'+r'\\'.join(rows)+r'\end{cases}$.'
    steps=[]; changes=[values[0]]+[S.expand(values[i+1]-values[i]) for i in range(len(breaks))]; times=[0]+breaks; total=0
    if values[0]!=0:steps.append(exprstep('起始段 g(t)：开关 u(t) 后的函数',values[0],'a=0。首先保留 t=0 开始的第一段；之后每次切换只添加“新段−旧段”。'))
    for i,c in enumerate(breaks):
        d=changes[i+1]
        steps.append(exprstep(f'在 t={c} 切换：应添加的差值',d,'开关开启后，旧段仍然存在。因此补上的函数必须是新段减去旧段：$('+tex(values[i+1])+')-('+tex(values[i])+')$。'))
        shifted=S.expand_trig(S.expand(d.subs(t,x+c)))
        steps.append(exprstep('使用延迟公式前：令 x=t−c',shifted,'这里原函数乘 u(t−c)，但函数内还写的是 t。令 t=x+c，先算 g(x+c)，再对 x 查表，最后乘 e^(−cs)。不要只加指数而忘记函数内部的平移。'))
    for c,d in zip(times,changes):
        total+=E(-c*s)*S.laplace_transform(d.subs(t,x+c),x,s,noconds=True)
    stepform=sum(U(t-c)*d for c,d in zip(times,changes))
    steps.append(exprstep('合并所有开关项',stepform,'每个开关前的系数就是对应的变化量；把开关设成 0 或 1，可以逐段还原题目。'))
    steps.append(exprstep('合并各段的拉普拉斯变换',total,'使用 L{u(t−c)g(t)}=e^(−cs)L{g(x+c)}，每个开关项分别计算再相加。零起始段的变换是零。'))
    add(2,n,'Piecewise function → unit steps → Laplace',prompt,steps)
piece(1,[1],[t,1]); piece(2,[1],[2*t-1,t]); piece(3,[1],[1,t+2]);piece(4,[2],[t-1,4]);piece(5,[1],[t*t,0]);piece(6,[2],[0,t*t+3*t]);piece(7,[1],[E(-t),E(-2*t)]);piece(8,[2,3],[-t,t-4,1]);piece(9,[pi/2,pi],[sin(t),2*sin(t),cos(t)])
# Group 3: delayed inverse transforms.
def delayed(n,F,base,c,pre=0,post=None,start=0,extra=''):
    base=S.sympify(base); pre=S.sympify(pre); shift=base.subs(t,t-c); post=S.sympify(post) if post is not None else shift
    steps=[exprstep('识别延迟量 c',c,'e^(−cs) 负责把时域函数整体向右移动 c。系数 c 来自指数中 s 前的数字，不是指数本身。', [c+1,c+2,c+3]),exprstep('暂时去掉延迟因子：未延迟的逆变换',base,'先对不含 e^(−cs) 的有理式查表或部分分式分解，得到基础函数。'+extra),exprstep('把基础函数内每个 t 都换成 t−c',shift,'延迟公式为 L⁻¹{e^(−cs)G(s)}=u(t−c)g(t−c)。开关和函数内部的延迟必须同时出现。'),exprstep(f'写出前一段（从 t={start} 到切换点）',pre,'在开关开启之前，延迟项为零；保留此前已经开启的项。'+('本题 t<1 还额外有零段，原题的两个非零区间从 1 开始。' if n==2 else '')),exprstep('写出切换后的完整函数',post,'把已经开启的项相加，注意原式中的减号。周期为 2π 的正弦移动 2π 后不变，所以两项可能相消。')]
    answer=r'f(t)=\begin{cases}'+tex(pre)+f' & {tex(start)}\\le t<{tex(c)}'+r'\\'+tex(post)+f' & t\\ge {tex(c)}'+r'\end{cases}'
    add(3,n,'Delayed inverse transform','Find the inverse Laplace transform and give its piecewise form. $F(s)='+tex(F)+'$.',steps,answer=answer,note='t<1 时 f(t)=0；这里保留原题从 t=1 开始填写的两个区间。' if n==2 else '')
delayed(1,E(-3*s)/s**2,t,3)
delayed(2,(E(-s)-E(-3*s))/s**2,t,3,t-1,2,1)
delayed(3,E(-s)/(s+2),E(-2*t),1)
delayed(4,s*E(-s)/(s*s+pi*pi),cos(pi*t),1)
delayed(5,(1-E(-2*pi*s))/(s*s+1),sin(t),2*pi,sin(t),0)
delayed(6,E(-pi*s)*(1-2*s)/(s*s+4*s+5),E(-2*t)*(-2*cos(t)+5*sin(t)),pi,extra='分母是 (s+2)²+1，分子 1−2s=−2(s+2)+5。')
# Group 4.
inverse(4,1,-24/(s-6)**5-3/(s*s+9)-96/s**5)
ode(4,2,5,-2,-2,2);ode(4,3,2,1,-1,0,-4*sin(3*t))
inverse(4,4,-12/(s-8)**4-3*s/(s*s+16)-10/(s*s+25))
ode(4,5,-1,5,-1,1,-2*sin(2*t));ode(4,6,1,-3,-1,1)
# Groups 5 and 6 helpers.
def ramp(n,k,a,b,w):
    H=k*(E(-a*s)-E(-b*s))/s**2
    steps=[st('识别斜坡的基础变换',r'\mathcal L\{t\}=1/s^2',[r'\mathcal L\{t\}=1/s',r'\mathcal L\{t\}=2/s^3',r'\mathcal L\{t\}=s'],'(t−a)u(t−a) 是整个斜坡延迟 a，所以基础函数是 t。'),exprstep('分别延迟并保留减号：右端变换',H,'两项分别乘 e^(−as) 和 e^(−bs)，共同系数不改变。第二项前的负号必须保留。'),exprstep('零初值：左边 Y(s) 的系数',s*s+w*w,'y(0)=y′(0)=0，因此 L{y″}=s²Y。再加 ω²Y。'),exprstep('求出 Y(s)',H/(s*s+w*w),'右端变换除以整个 s²+ω²，原来的 s² 仍留在分母。')]
    add(5,n,'Delayed ramp forcing',f'Find Y(s). $y^{{\prime\prime}}+{w*w}y={k}(t-{a})u(t-{a})-{k}(t-{b})u(t-{b}),\quad y(0)=y^{{\prime}}(0)=0$.',steps)
def pulse(g,n,a,b,c):
    P=s*s+a*s+b; F=1/(s*P); f=ilt(F); h=f.subs(t,t-c)
    steps=[exprstep('有限时长输入的变换',(1-E(-c*s))/s,'输入先是 1，在 t=c 变成 0，因此输入为 u(t)−u(t−c)。阶跃变换要带 1/s。'),exprstep('解出 Y(s)',(1-E(-c*s))/(s*P),'零初值使左边直接成为 (s²+as+b)Y。相除后保留开关的延迟因子。'),st('基础部分的部分分式分解',tex(S.apart(F,s)),[tex(-S.apart(F,s)),tex(2*S.apart(F,s)),tex(S.apart(F,s)+1)],'先处理没有延迟的 1/[s(s²+as+b)]。乘回公分母、代入根，即可得到每个一次分式的系数。'),exprstep('基础响应 f(t)',f,'用常数与指数变换逐项还原；可检查 f(0)=0、f′(0)=0。'),exprstep('关闭时减去的 g(t)',h,'g(t)=f(t−c)。整体解为 f(t)u(t)−g(t)u(t−c)，关闭后是减去延迟响应，不是直接把 y 设成零。')]
    add(g,n,'Finite pulse forcing',f'Solve $y^{{\prime\prime}}+({a})y^{{\prime}}+{b}y=u(t)-u(t-{c}),\quad y(0)=y^{{\prime}}(0)=0$. Write $y=f(t)u(t)-g(t)u(t-{c})$.',steps)
def impulse(g,n,w,c):
    steps=[exprstep('冲激的变换',E(-c*s),'L{δ(t−c)}=e^(−cs)。这与阶跃不同，冲激变换没有 1/s。', [E(-c*s)/s,E(c*s),c*E(-c*s)+1]),exprstep('零初值下的 Y(s)',E(-c*s)/(s*s+w*w),'L{y″}=s²Y，因此 (s²+ω²)Y=e^(−cs)。'),exprstep('未延迟的基础响应',sin(w*t)/w,'L{sin(ωt)}=ω/(s²+ω²)。分子是 1，所以逆变换必须除以 ω。', [sin(w*t),cos(w*t),sin(w*t)*w]),exprstep('冲激发生前的 y(t)',0,'t<c 时开关为零，且初始位移、初速度都为零，因此没有响应。',[1,-1,t]),exprstep('冲激发生后的 y(t)',sin(w*(t-c))/w,'用 t−c 替换正弦中的 t。位移连续，但速度在冲激时跳变 1，与单位冲激一致。')]
    add(g,n,'Impulse response',f'Solve $y^{{\prime\prime}}+{w*w}y=\delta(t-{c}),\quad y(0)=y^{{\prime}}(0)=0$. Give y before and after t={c}.',steps)
def damp(g,n,a,b,c,d,k):
    f=ilt(k/(s*(s*s+a*s+b))); shifted=f.subs(t,t-c)
    steps=[exprstep('把矩形输入变换到 s 域',k*(E(-c*s)-E(-d*s))/s,'输入只在 c≤t<d 开启，因此是 K[u(t−c)−u(t−d)]。'),exprstep('零初值下的 Y(s)',k*(E(-c*s)-E(-d*s))/(s*(s*s+a*s+b)),'两个初值均为零，导数变换没有额外初值项。将左端合并为 (s²+as+b)Y，再把右端输入变换整体除以这个多项式。'),exprstep('未延迟的阶跃响应',f,'先对 K/[s(s²+as+b)] 分解。二次分母配方后，指数衰减乘正弦、余弦。这个基础响应在 t=0 的位移与速度都为零。'),st('题目指定区间内，哪些开关已开启？',f'u(t-{c})=1,\quad u(t-{d})=0',[f'u(t-{c})=0,\quad u(t-{d})=1',f'u(t-{c})=1,\quad u(t-{d})=1',f'u(t-{c})=0,\quad u(t-{d})=0'],'在 c≤t<d，只有第一次开启，第二次关闭还未发生。因此这一段只有基础阶跃响应延迟 c。'),exprstep('给出指定区间内的 y(t)',shifted,'把整个基础响应中的 t 替换成 t−c，包含指数、正弦与余弦的全部 t。')]
    add(g,n,'Response while the input is on',f'$y^{{\prime\prime}}+{a}y^{{\prime}}+{b}y={k}[u(t-{c})-u(t-{d})],\quad y(0)=y^{{\prime}}(0)=0$. Find y only for ${c}\le t<{d}$.',steps)
def graph(g,n,amps,mapping):
    # Original plots imply cos(t) before the impulse; no initial conditions were printed.
    steps=[st('从冲激之前的曲线读出初始状态',r'y(0)=1,\quad y^{\prime}(0)=0',[r'y(0)=0,\quad y^{\prime}(0)=0',r'y(0)=0,\quad y^{\prime}(0)=1',r'y(0)=1,\quad y^{\prime}(0)=1'],'原题没有单独印出初值；四幅图在冲激之前都从 y=1 水平出发，沿 cos(t) 下降。因此图像隐含 y(0)=1、y′(0)=0。'),st('冲激 Kδ(t−π/2) 对速度的影响',r'y^{\prime}((\pi/2)^+)-y^{\prime}((\pi/2)^-)=K',[r'y((\pi/2)^+)-y((\pi/2)^-)=K',r'y^{\prime}((\pi/2)^+)=0',r'y((\pi/2)^+)=K'],'在冲激点两侧对 y″+y=Kδ 积分。y 保持连续，y′ 的跳变量等于冲激强度 K。冲激前 y′=−1，所以冲激后初速度为 K−1。'),st('冲激之后的响应',r'y(t)=(K-1)\sin(t-\pi/2)',[r'y(t)=K\sin(t-\pi/2)',r'y(t)=(K+1)\sin(t-\pi/2)',r'y(t)=(1-K)\sin(t-\pi/2)'],'原来的 cos(t)=−sin(t−π/2)，再加冲激响应 K sin(t−π/2)，得到 (K−1)sin(t−π/2)。K=1 时抵消成零，K<1 时先向负方向运动。')]
    for K in amps:
        correct=mapping.index(K); label='abcd'[correct]
        steps.append(st(f'匹配 K={K} 的曲线',label,[z for z in 'abcd' if z!=label],f'冲激后的带符号系数 K−1={K-1:g}。对照曲线的方向和最大振幅，选 {label}。'))
    add(g,n,'Match ODEs to response graphs',r'Match each $y^{\prime\prime}+y=K\delta(t-\pi/2)$ to graphs a–d. $K\in\{'+','.join(map(str,amps))+r'\}$.',steps,graph=mapping,note='根据原题曲线重绘。原题未印初值；图中冲激前的 cos(t) 对应 y(0)=1、y′(0)=0。')
ramp(1,4,3,4,5);ramp(2,2,4,7,5);pulse(5,3,-5,6,8);pulse(5,4,-4,3,7)
add(5,5,'Dirac delta transform',r'Find $\mathcal L\{\delta(t-4)\}$.',[st('选择冲激变换公式',r'\mathcal L\{\delta(t-c)\}=e^{-cs}',[r'\mathcal L\{\delta(t-c)\}=e^{-cs}/s',r'\mathcal L\{\delta(t-c)\}=e^{cs}',r'\mathcal L\{\delta(t-c)\}=1/(s+c)'],'冲激的积分只提取 t=c 处的 e^(−st)，所以得到 e^(−cs)。'),exprstep('代入 c=4',E(-4*s),'将冲激发生时间 4 代入指数。不要额外除以 s。',[E(-4*s)/s,E(4*s),4*E(-4*s)])])
impulse(5,6,5,4);damp(5,7,4,8,1,2,1);graph(5,8,[.7,9,1,4],[9,4,1,.7])
# Group 6.
ode(6,1,5,-4,-2,1,2*sin(4*t));ode(6,2,0,-4,2,0,full=True,answer=E(2*t)+E(-2*t));ode(6,3,2,26,1,-2,full=True,answer=E(-t)*(cos(5*t)-sin(5*t)/5));graph(6,4,[1,.2,9,2],[.2,2,1,9]);ode(6,5,-2,5,0,0,-30*E(2*t),full=True,answer=E(t)*(6*cos(2*t)+3*sin(2*t))-6*E(2*t));pulse(6,6,-4,3,9);impulse(6,7,4,2);damp(6,8,4,5,2,5,2)
bank.sort(key=lambda q:(q['group'],q['number']))
assert [sum(q['group']==g for q in bank) for g in range(1,7)]==[15,9,6,6,8,8]
assert len(bank)==52
# Native MathML: no CDN/network dependency during practice.
mathmap={}
def walk(o):
    if isinstance(o,str):yield o
    elif isinstance(o,list):
        for v in o:yield from walk(v)
    elif isinstance(o,dict):
        for v in o.values():yield from walk(v)
formulas=set()
for text in walk(bank): formulas.update(re.findall(r'\$([^$]+)\$',text))
for q in bank:
    for step in q['steps']:formulas.update(step['options'])
    if q.get('answer'):formulas.add(q['answer'])
for f in formulas:mathmap[f]=convert(f)
root=Path(__file__).resolve().parents[1]
out=root/'docs/course-practice/differential-equations/lbcc-2026-12-06'
(out/'data.js').write_text('const DATA='+json.dumps(dict(groups=groups,bank=bank,math=mathmap,total=sum(len(q['steps']) for q in bank)),ensure_ascii=False,separators=(',',':'))+';\n')
print('Built',len(bank),'questions;',sum(len(q['steps']) for q in bank),'steps;',len(mathmap),'formulas')
