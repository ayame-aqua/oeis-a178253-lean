#!/usr/bin/env node
'use strict';
// Exact terminal top-band certificate, cutoffs 25–31, without any full mean or full-period sweep.
const rankOne=(lo)=>{
const J=36,H=47,fs=[1n],C=[];
for(let m=1;m<=J;m++)fs[m]=fs[m-1]*BigInt(m);
const par=n=>{let v=0;for(const b of n.toString(2))v^=+b;return v;};
const coeff=(m,e)=>fs[m]/e.reduce((s,x)=>s*fs[x],1n);
const generic=[];
for(let m=0;m<=J;m++){const r=[];for(let a=0;a<=m;a++)for(let b=0;b<=m-a;b++)for(let c=0;c<=m-a-b;c++)r.push([a,b,c,m-a-b-c]);C[m]=r;generic[m]=r.reduce((p,e)=>p^par(coeff(m,e)),0);}
const gcd=(a,b)=>b?gcd(b,a%b):a;
const parts=(p,k,b)=>!p?[[]]:!k?[]:Array.from({length:Math.min(p,b)},(_,i)=>i+1).flatMap(i=>parts(p-i,k-1,i).map(q=>[i,...q]));
const cache=new Map();
function flip(chain){
 const key=chain.join(",");if(cache.has(key))return cache.get(key);
 const old=chain.reduce((p,x)=>p^par(x),0);
 let bits=0n;
 const m=Math.min(H,Math.max(...chain.map(x=>x.toString(2).length))-1);
 for(let h=-m;h<=m;h++){
  const lo=Math.min(0,h*(chain.length-1));let n=0n;
  for(let i=0;i<chain.length;i++)n+=chain[i]<<BigInt(i*h-lo);
  if(old^par(n))bits|=1n<<BigInt(H+h);
 }
 if(cache.size>180000)cache.clear();cache.set(key,bits);return bits;
}
const all=(1n<<BigInt(2*H+1))-1n;
let ans=[];
for(let p=lo;p<=24;p++){
 const ps=parts(p,3,p),counts={},live={}, witnesses={};let nor=0;const survivors=[];
 for(let a=0;a<ps.length;a++)for(let b=a;b<ps.length;b++){
  const P=ps[a],Q=ps[b];if(P.length+Q.length>4||[...P,...Q].reduce(gcd,0)!==1)continue;
  const v=[...P,...Q.map(x=>-x)];while(v.length<4)v.push(0);nor++;
  let cur=all;
  for(let m=p;m<=J&&cur;m++){
   let mask=generic[m]?all:0n;
   const chains=new Map();
   for(const w of C[m-p]){
    const e=w.map((x,i)=>x+Math.max(0,-v[i]));
    if(v.every((x,i)=>x<=0||e[i]>=x))continue;
    let n=1+Math.min(...v.map((x,i)=>x<0?Math.floor(e[i]/(-x)):Infinity));const cs=[];
    for(let k=0;k<n;k++)cs.push(coeff(m,e.map((x,i)=>x+k*v[i])));
    const key=cs.join(",");if(chains.has(key))chains.delete(key);else chains.set(key,cs);
   }
   for(const cs of chains.values())mask^=flip(cs);
   let hit=mask&cur;cur^=hit;
   if(m>24&&hit)for(let t=-H;t<=H;t++)if(hit>>BigInt(t+H)&1n){counts[m]=(counts[m]??0)+1;witnesses[m]=[v,t];survivors.push([v,m,t]);}
  }
  if(cur)throw Error('unclassified '+v);
 }
 ans.push({p,nor,counts,witnesses,survivors});
}
return ans;
};
const replay=(j,d,rows,H=2*j)=>{
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a), mod=(a,b)=>(a%b+b)%b, dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const eg=(a,b)=>{if(!b)return [Math.abs(a),Math.sign(a)||1,0];const [g,x,y]=eg(b,a%b);return [g,y,x-Math.trunc(a/b)*y];};
const perm=(a)=>!a.length?[[]]:a.flatMap((v,i)=>perm(a.filter((_,k)=>k!==i)).map(r=>[v,...r]));
if(!(d>24*(j-1)&&d>23*j&&2*d>24*j))throw Error("not in top band");
const ns=[];for(let a=0;a<=j;a++)for(let b=-j;b<=j;b++)for(let c=-j;c<=j;c++){
 if((a||b||c)<=0||gcd(a,gcd(b,c))!==1)continue;
 const p=Math.max(0,a)+Math.max(0,b)+Math.max(0,c)+Math.max(0,-a-b-c);
 if(p===j)ns.push([a,b,c]);
}
const early=new Map();
for(const [v,q,t] of rows)if(q>=j)for(const u0 of perm(v).map(v=>v.slice(1))){
 const s=(u0[0]||u0[1]||u0[2])>0?1:-1,u=u0.map(x=>s*x),key=u.join(",");
 if(!early.has(key))early.set(key,[u,new Map()]);const off=early.get(key)[1];
 if(off.has(s*t)&&off.get(s*t)!==q)throw Error("inconsistent");
 off.set(s*t,q);
}
const slopes=new Map();let pairs=0;
for(const [a,offs] of early.values())for(const b of ns){
 let D=a[0]*b[1]-a[1]*b[0];if(Math.abs(D)!==d)continue;
 let U=a[1]*b[2]-a[2]*b[1],V=a[2]*b[0]-a[0]*b[2];
 if(D<0){D=-D;U=-U;V=-V;}
 if(U<0||U>V||V>D||gcd(U,gcd(V,D))!==1)continue;
 if(!(0<U&&U<V&&V<D))throw Error("chamber wall");
 const w=[U,V,d],key=w.join(",");pairs++;
 let o=slopes.get(key);if(!o){o={w,pts:new Map(),a};slopes.set(key,o);}
 if(a.some((x,i)=>o.a[i]!==x))throw Error("nonunique anchor");
 const g=eg(U,V),h=eg(g[0],d),alpha=h[1]*g[1],beta=h[1]*g[2],s=(a[0]*b[1]-a[1]*b[0])>0?1:-1;
 for(const [t1,q0] of offs)for(let t2=-H;t2<=H;t2++){
  const L=s*(t1*b[1]-t2*a[1]),K=s*(a[0]*t2-b[0]*t1),r=mod(-alpha*L-beta*K,d);
  const x=(L+U*r)/d,y=(K+V*r)/d;
  if(!Number.isInteger(x)||!Number.isInteger(y))throw Error("bad intercept");
  const k=[x,y,r].join(",");if(o.pts.has(k)&&o.pts.get(k)!==q0)throw Error("duplicate q");
  o.pts.set(k,q0);
 }
}
const f=[1n];for(let m=1;m<=j;m++)f[m]=f[m-1]*BigInt(m);
const co=[];let G=0;const par=n=>{let x=0;for(const b of n.toString(2))x^=+b;return x;};
for(let a=0;a<=j;a++)for(let b=0;b<=j-a;b++)for(let c=0;c<=j-a-b;c++){const C=f[j]/(f[a]*f[b]*f[c]*f[j-a-b-c]);co.push([[a,b,c],C]);G^=par(C);}
const phase=Array(d).fill(0),nmode={};let nr=0,nonzero=0;
for(const {w,pts} of slopes.values()){
 const m=new Map();for(const [e,c] of co){const key=dot(e,w);if(!m.has(key))m.set(key,[]);m.get(key).push([e,c]);}
 const patterns=new Map();
 for(const g of m.values())if(g.length>1){
  const t=g.map(([e,c])=>[e.map((a,i)=>a-g[0][0][i]),c]);const key=t.map(([e,c])=>e.join(",")+":"+c).join(";");
  if(patterns.has(key))patterns.delete(key);else patterns.set(key,t);
 }
 const groups=[...patterns.values()].map(h=>[h,h.reduce((a,[,c])=>a^par(c),0)]);
 for(const [k,q0] of pts){const x=k.split(",").map(Number);nr++;let P=G;
  for(const [h,old] of groups){
   const z=h.map(([e,c])=>[dot(e,x),c]);const lo=Math.min(...z.map(r=>r[0]));let sum=0n;
   for(const [i,c] of z)sum+=c<<BigInt(i-lo);P^=old^par(sum);
  }
  const delta=P-(q0===j?1:0);if(delta){phase[x[2]]+=delta;nonzero++;}
 }
}
return {j,d,H,normals:ns.length,anchorNormals:early.size,directions:slopes.size,pairs,nr,nonzero,phase};
};
const haloExtra=Number(process.argv[2]??0);
if(![0,2].includes(haloExtra))throw Error('halo extension must be 0 or 2');
const rows=rankOne(24)[0].survivors, results=[];
for(const [j,d] of [[25,599],[26,619],[27,647],[28,661],[29,691],[30,719],[31,743]])results.push(replay(j,d,rows,2*j+haloExtra));
console.log(JSON.stringify(results));

