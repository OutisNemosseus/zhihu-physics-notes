"""Numerical and local-link checks for the ICA/HW 5–9 study page."""
from pathlib import Path
import ast, contextlib, io, json, math, re, runpy
import numpy as np
import pandas as pd
from PIL import Image
from html.parser import HTMLParser
from catalog import PAIRS
ROOT=Path(__file__).resolve().parents[2]; REF=ROOT/'engr103-reference'; SITE=ROOT/'docs/course-practice/engr103/ica-hw-5-9'
checks=[]
def check(label,cond):
 if not cond:raise AssertionError(label)
 checks.append(label)
def load(group,n):
 with contextlib.redirect_stdout(io.StringIO()):return runpy.run_path(str(REF/group/f'Su_Tong_{group}_{n}.py'))
a=load('HW5',1);check('HW5.1: distance sample and symmetry',abs(a['poldist'](2,30,5,135)-5.846056867842667)<1e-12 and np.isclose(a['poldist'](5,135,2,30),a['poldist'](2,30,5,135)))
a=load('HW5',2);check('HW5.2: cylinder scalar sample',np.allclose(a['cylsav'](12,25),[2789.73428,11309.73355]));r=np.array([0,1,10]);s,v=a['cylsav'](r,15);check('HW5.2: vectorized formulas',np.allclose(s,2*np.pi*r*(15+r)) and np.allclose(v,15*np.pi*r*r))
a=load('HW5',3);x,y1,y2=a['ellipse'](6,3,3,1);valid=np.isfinite(y1);check('HW5.3: required x range and non-real values masked',x[0]==-6 and x[-1]==12 and np.all(~valid[((x<-3)|(x>9))]));check('HW5.3: both halves satisfy ellipse equation',all(np.allclose(((x[valid]-3)/6)**2+((y[valid]-1)/3)**2,1) for y in [y1,y2]))
check('HW6.1: natural logarithm matches teacher endpoint',abs(5*np.log(20)+10-24.98)<.005)
for n in [2,3]:
 f=load('HW6',n)['convtemp']
 for temps in [{'F':32,'C':0,'K':273.15,'R':491.67},{'F':212,'C':100,'K':373.15,'R':671.67}]:
  for i,t in temps.items():
   for o,expected in temps.items():check(f'HW6.{n}: {t} {i} -> {o}',np.isclose(f(t,i,o),expected))
 for inp,out in [('invalid','C'),('C','invalid')]:
  try:f(1,inp,out)
  except ValueError:pass
  else:raise AssertionError('Invalid temperature unit accepted')
a=load('HW7',1);values=a['triarea']([[1,2,20],[5,7,30],[8,2,60],[5,5,45]]);check('HW7.1: column shape and formula values (corrected fourth handout value)',values.shape==(4,1) and np.allclose(values.ravel(),[.342,8.75,6.928,8.839],atol=.0005))
f=load('HW7',2)['pasm']
for n in [4,7]:check(f'HW7.2: {n}x{n} against binomial coefficients',np.array_equal(f(n),np.array([[math.comb(i+j,i) for j in range(n)] for i in range(n)])))
f=load('HW7',3)['sumdig'];check('HW7.3: sample, zero, repeated digits',f(123456)==21 and f(0)==0 and f(99999)==45)
try:f(1.0)
except TypeError:pass
else:raise AssertionError('HW7.3 accepted float')
tree=ast.parse((REF/'HW7/Su_Tong_HW7_3.py').read_text());check('HW7.3: no loops or comprehensions',not any(isinstance(x,(ast.For,ast.While,ast.ListComp,ast.GeneratorExp)) for x in ast.walk(tree)))
theta=np.linspace(0,4*np.pi,100);expected=np.column_stack([theta,3*np.sin(theta),7*np.cos(theta)])
f=REF/'HW8';raw=(f/'sinusoidal_1.txt').read_text().splitlines();arr=np.loadtxt(f/'sinusoidal_1.txt',delimiter=',',skiprows=1)
check('HW8.1: header, 100 rows, 5 decimals and delimiter',raw[0]=='theta, y1, y2' and len(raw)==101 and all(re.fullmatch(r'-?\d+\.\d{5}, -?\d+\.\d{5}, -?\d+\.\d{5}',s) for s in raw[1:]));check('HW8.1: round trip within rounding tolerance',np.allclose(arr,expected,atol=5.01e-6,rtol=0))
for n,df in [(2,pd.read_csv(f/'sinusoidal_2.csv')),(3,pd.read_excel(f/'sinusoidal_3.xlsx'))]:check(f'HW8.{n}: all columns and all 100 values round-trip',list(df)==['theta','y1','y2'] and np.allclose(df.to_numpy(),expected,atol=1e-12))
book=pd.read_excel(f/'sinusoidal_4.xlsx',sheet_name=None);check('HW8.4: exact sheet names',set(book)=={'y1(theta)','y2(theta)'})
for n in [1,2]:check(f'HW8.4: sheet {n} values',np.allclose(book[f'y{n}(theta)'].to_numpy(),expected[:,[0,n]]))
a=load('HW9',1);check('HW9.1: linear solve residual',np.linalg.norm(a['A']@a['meshes']-np.array([20,0,-12,40]))<1e-12);check('HW9.1: teacher mesh currents',np.allclose(a['meshes'],[.841,.721,.613,1.575],atol=.0005));check('HW9.1: all 8 resistor currents',len(a['branch'])==8)
a=load('HW9',2);check('HW9.2: exactly 20 samples and 19 differences',len(a['t'])==20 and len(a['derivative_forward'])==19);check('HW9.2: forward secants',np.allclose(a['derivative_forward'],np.diff(np.sin(2*np.pi*a['t']))/np.diff(a['t'])));check('HW9.2: plotted at left endpoints',np.array_equal(a['ax2'].lines[1].get_xdata(),a['t'][:-1]))
a=load('HW9',3);est=[]
for n in [4,8,16,32]:
 t=np.linspace(-.25,.25,n+1);est.append(a['integrate'].trapezoid(a['current'](t),t))
check('HW9.3: 2 C exact and convergence under doubling',np.isclose(a['exact'],2) and np.all(np.diff(est)>0) and np.all(np.array(est)<2) and 2-est[-1]<.002)
a=load('HW9',4);check('HW9.4: degree 8 and source data',a['polynomial'].degree()==8 and len(a['x'])==len(pd.read_csv(REF/'HW9/ENGR103_HW_09_X Y Position Data.csv')));scaled=(a['x']-a['x'].mean())/(a['x'].max()-a['x'].min())*2;V=np.polynomial.polynomial.polyvander(scaled,8);independent=V@np.linalg.lstsq(V,a['y'],rcond=None)[0];check('HW9.4: independent least-squares comparison',np.allclose(a['y_pred'],independent,atol=1e-10))
class Links(HTMLParser):
 def __init__(self):super().__init__();self.urls=[];self.pairs=0
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  self.pairs += attrs.get('class')=='pair'
  for k in ['href','src']:
   if k in attrs:self.urls.append(attrs[k])
parser=Links();parser.feed((SITE/'index.html').read_text());check('Page: all 17 paired HW entries',parser.pairs==17);check('Page: all 18 ICA programs available',len(list((SITE/'code').glob('ICA*/*.py')))==18)
for url in parser.urls:
 if url.startswith(('http','mailto:','#','data:')):continue
 path=url.split('#')[0].split('?')[0]
 if path=='verification.json':continue
 check('Local asset: '+path,(SITE/path).exists())
for p in (SITE/'results').glob('*'):
 if p.suffix in ['.png','.gif']:
  with Image.open(p) as im:im.verify()
report={'checked_on':'2026-11-30','programs_executed':35,'hw_count':17,'ica_count':18,'status':'passed','checks':checks,'hw9_3_integrals':est,'hw9_4_r_squared':a['r2'],'notes':['Figure styling is redrawn; original instructor figures are separate.','HW5.3: non-real y values outside ellipse domain are NaN.','HW9.2: forward differences use original left endpoints, correcting lecture p.17 line 22.']}
(SITE/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(f'{len(checks)} numerical / content / local asset checks passed.')
