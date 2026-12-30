#!/usr/bin/env python3
"""Independent direct integer-power replay of sampled degree-eleven tails."""
import importlib.util, random, math
from pathlib import Path
spec=importlib.util.spec_from_file_location('cp',Path(__file__).with_name('A178253-terminal-bands.py'))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
J=11; H=2*J;mod.prepare(J);normals,_,_=mod.classify_normals(J,H)
rng=random.Random(178253);keys=list(normals);checked=0;distinct=set();hit={}
while checked<512:
 a,b=rng.sample(keys,2);c=mod.cross(a,b)
 if c[2]<0:a,b=b,a;c=tuple(-k for k in c)
 g=math.gcd(*c)
 if not g or not 0<=c[0]<=c[1]<=c[2] or c[2]==0:continue
 w=tuple(x//g for x in c)
 p1,_,hits=normals[a]
 if not hits:continue
 t1=rng.choice(sorted(hits)); t2=rng.randint(-H,H)
 if normals[b][0]==1 and t2==0:continue
 A=t1*b[1]-t2*a[1]; B=a[0]*t2-b[0]*t1
 for r in range(w[2]):
  aa,ar=divmod(A+c[0]*r,c[2]);bb,br=divmod(B+c[1]*r,c[2])
  if ar or br:continue
  if (w[0]==0 and aa<=0) or (w[0]==w[1] and bb<=aa) or (w[1]==w[2] and r<=bb):break
  x=(aa,bb,r)
  if (w,x) in distinct:break
  distinct.add((w,x))
  T=(6*J**3-r)//w[2]+1
  z=tuple(x[i]+T*w[i] for i in range(3));assert 0<z[0]<z[1]<z[2]
  v=1;q=0
  for m in range(1,J+1):
   v=v+sum(v<<k for k in z)
   if v.bit_count()%2:q=m;break
  assert q==mod.first_ray(w,x,J),(w,x,z,q,mod.first_ray(w,x,J))
  hit[q]=hit.get(q,0)+1;checked+=1;break
print('direct shift-add verification:',checked,'rays, first-degree tallies',hit)
