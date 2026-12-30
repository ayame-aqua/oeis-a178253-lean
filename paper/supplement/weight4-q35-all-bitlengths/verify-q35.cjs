#!/usr/bin/env node
'use strict';
// Exact q=35 high-denominator count. Node 18+.
// Usage: node verify.cjs catalog.json
// catalog.json is PR #22's pinned exact rank-one catalogue.
const fs=require('node:fs'), replay=(ds,cat)=>{
const J=35, gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a), mod=(a,b)=>(a%b+b)%b, dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const eg=(a,b)=>{if(!b)return [Math.abs(a),Math.sign(a)||1,0];const [g,x,y]=eg(b,a%b);return [g,y,x-Math.trunc(a/b)*y];};
const perm=a=>!a.length?[[]]:a.flatMap((v,i)=>perm(a.filter((_,k)=>k!==i)).map(r=>[v,...r]));
const lm=Array.from({length:36},()=>[]);for(let a=0;a<=35;a++)for(let b=-35;b<=35;b++)for(let c=-35;c<=35;c++){
 if((a||b||c)<=0||gcd(a,gcd(b,c))!==1)continue;
 const p=Math.max(0,a)+Math.max(0,b)+Math.max(0,c)+Math.max(0,-a-b-c);
 if(p<=35)lm[p].push([a,b,c]);
}
const tab=new Map();
for(const row of cat.orbits)for(const u0 of perm(row.v).map(x=>x.slice(1))){
 const s=(u0[0]||u0[1]||u0[2])>0?1:-1,u=u0.map(x=>s*x),key=u.join(",");
 if(!tab.has(key))tab.set(key,{u,p:row.p,qmax:row.qmax,offs:new Map()});const off=tab.get(key).offs;
 for(const [t,q] of row.offsets){if(off.has(s*t)&&off.get(s*t)!==q)throw Error("inconsistent");off.set(s*t,q);}
}
const f=[1n],co=[],G=[];for(let m=1;m<=J;m++)f[m]=f[m-1]*BigInt(m);
const parity=n=>{let p=0;for(const v of n.toString(16))p^=(0x6996>>parseInt(v,16))&1;return p;};
for(let m=1;m<=J;m++){co[m]=[];G[m]=0;
 for(let a=0;a<=m;a++)for(let b=0;b<=m-a;b++)for(let c=0;c<=m-a-b;c++){const C=f[m]/(f[a]*f[b]*f[c]*f[m-a-b-c]);co[m].push([[a,b,c],C]);G[m]^=parity(C);}
}
const result=[];
for(const d of ds){
 if(d<=576||2*d<=24*36)throw Error('not high');
 const slopes=new Map();
 for(const {u:a,p,qmax,offs} of tab.values()){
  const hi=Math.min(qmax,J),lo=Math.ceil(d/p);if(lo>hi)continue;
  const scale=Math.max(Math.abs(a[0]),Math.abs(a[1]),Math.abs(a[0]+a[1]));
  for(let m=Math.max(lo,Math.ceil(d/scale));m<=hi;m++)for(const b of lm[m]){
   let D=a[0]*b[1]-a[1]*b[0];if(Math.abs(D)!==d)continue;
   let U=a[1]*b[2]-a[2]*b[1],V=a[2]*b[0]-a[0]*b[2],s=D<0?-1:1;U*=s;V*=s;
   if(U<0||U>V||V>d||gcd(U,gcd(V,d))!==1)continue;
   if(!(U>0&&U<V&&V<d))throw Error('wall');
   const w=[U,V,d],key=w.join(",");let o=slopes.get(key);
   if(!o){o={w,pts:new Map(),start:m,a};slopes.set(key,o);}
   if(o.a.some((x,i)=>x!==a[i]))throw Error('unique anchor failure');
   o.start=Math.min(o.start,m);
   const g=eg(U,V),h=eg(g[0],d),alpha=h[1]*g[1],beta=h[1]*g[2];
   for(const [t1,q0] of offs)if(q0>=m){const H=2*Math.min(q0,35)+Number(process.env.HALO_EXTRA??0);for(let t=-H;t<=H;t++){
    const L=s*(t1*b[1]-t*a[1]),K=s*(a[0]*t-b[0]*t1),r=mod(-alpha*L-beta*K,d);
    const x=(L+U*r)/d,y=(K+V*r)/d;if(!Number.isInteger(x)||!Number.isInteger(y))throw Error('bad ray');
    o.pts.set([x,y,r].join(','),[x,y,r]);
   }}
  }
 }
 const h=Array(d).fill(0);let nr=0,hit=0;
 for(const {w,pts,start} of slopes.values()){
  const levels=[];
  for(let m=start;m<=J;m++){
   const gs=new Map();for(const [e,c] of co[m]){const z=dot(e,w);if(!gs.has(z))gs.set(z,[]);gs.get(z).push([e,c]);}
   const pats=new Map();for(const g of gs.values())if(g.length>1){
    const a=g.map(([e,c])=>[e.map((x,i)=>x-g[0][0][i]),c]);const key=a.map(([e,c])=>e.join(',')+':'+c).join(';');
    if(pats.has(key))pats.delete(key);else pats.set(key,a);
   }
   const pair=[],long=[];
   for(const a of pats.values()){
    const old=a.reduce((s,[,c])=>s^parity(c),0);
    if(a.length===2)pair.push([a[1][0],a[0][1],a[1][1],a[0][1].toString(2).length,a[1][1].toString(2).length,old]);else long.push([a,old]);
   }
   levels[m]={pair,long};
  }
  for(const x of pts.values()){
   nr++;let q=0;
   for(let m=start;m<=J;m++){
    let p=G[m];const {pair,long}=levels[m];
    for(const [e,c,d,lc,ld,old] of pair){const t=dot(e,x);if(t>=lc||t<=-ld)continue;p^=old^parity(t>=0?c+(d<<BigInt(t)):d+(c<<BigInt(-t)));}
    for(const [a,old] of long){
     const t=a.map(([e,c])=>[dot(e,x),c]);const lo=Math.min(...t.map(([k])=>k));let v=0n;for(const [k,c] of t)v+=c<<BigInt(k-lo);p^=old^parity(v);
    }
    if(p){q=m;break;}
   }
   if(q===35){h[x[2]]++;hit++;}
  }
 }
 result.push({d,directions:slopes.size,nr,hit,occupied:h.filter(Boolean).length,h});
}
return result;
};
if(!process.argv[2])throw Error('pass catalog.json from PR #22');
const cat=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const ds=process.argv.length>3?process.argv.slice(3).map(Number):[701];
console.log(JSON.stringify(replay(ds,cat),null,2));
