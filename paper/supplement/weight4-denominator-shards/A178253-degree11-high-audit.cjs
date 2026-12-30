#!/usr/bin/env node
'use strict';
// Usage: node verify.cjs        (fresh-contact mode, halo 22)
//        node verify.cjs brute  (all-pairs brute-residue mode, halo 24)
// Output keys are capped degree and canonical (largest slope,residue).
const fresh=(J,extra,Dmin)=>{
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const fac=[1];for(let i=1;i<=J;i++)fac.push(fac.at(-1)*i);
const co=Array.from({length:J+1},(_,m)=>{const z=[];for(let a=0;a<=m;a++)for(let b=0;b<=m-a;b++)for(let c=0;c<=m-a-b;c++)z.push([[a,b,c],BigInt(fac[m]/(fac[a]*fac[b]*fac[c]*fac[m-a-b-c]))]);return z});
function groups(key){return co.map(comps=>{const g=new Map();for(const [e,c] of comps){const k=key(e);if(!g.has(k))g.set(k,[]);g.get(k).push([e,c]);}return [...g.values()]});}
function first(gs,shift){for(let m=2;m<=J;m++){let p=0;for(const g of gs[m]){let lo=Infinity;const ts=g.map(([e,c])=>{const s=shift(e);lo=Math.min(lo,s);return [s,c]});let n=0n;for(const [s,c] of ts)n+=c<<BigInt(s-lo);for(const bit of n.toString(2))p^=+bit;}if(p)return m;}return 0;}
const normals=[];const H=2*J+extra;
for(let a=0;a<=J;a++)for(let b=-J;b<=J;b++)for(let c=-J;c<=J;c++){
 if((a||b||c)<=0||gcd(a,gcd(b,c))!==1)continue;
 const p=[a,b,c,-a-b-c].reduce((s,x)=>s+Math.max(0,x),0);if(p>J)continue;
 if(p*J<Dmin)continue;
 const u=[a,b,c], k=u.findIndex(x=>x), g=groups(e=>u.map((x,i)=>e[i]*u[k]-x*e[k]).join(","));
 const row={};for(let t=-H;t<=H;t++)if(p!==1||t!==0)row[t]=first(g,e=>{const n=e[k]*t,d=u[k];return (n-((n%d)+d)%d)/d});
 normals.push({u,p,row});
}

const bits = (n) => {
 const b=[]; let i=0; while(n){if(n&1n)b.push(i);n>>=1n;i++;}return b;
};
for(const n of normals){
 const {u,p}=n,k=u.findIndex(x=>x), g=groups(e=>u.map((x,i)=>e[i]*u[k]-x*e[k]).join(","));
 n.byDegree=[];n.active=new Set();
 for(let m=Math.max(2,p);m<=J;m++){
   const cs=g[m].map(g=>[g[0][0],g.map(([x,c])=>[(x[k]-g[0][0][k])/u[k],c,bits(c)])]);
   const active=new Set();
   for(const [,g] of cs)for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){
    const [ri,,bi]=g[i],[rj,,bj]=g[j];for(const a of bi)for(const b of bj){
     const x=a-b,scale=rj-ri;if(x%scale)continue;const t=x/scale;
     if(Math.abs(t)<=H&&(p!==1||t!==0)){active.add(t);n.active.add(t);}
    }
   }
   n.byDegree.push([m,cs,active]);
 }
}
const directions=new Map();
function add(a,s,b,t){
 let D=a[0]*b[1]-a[1]*b[0];
 if(!D)return;if(D<0){[a,b]=[b,a];[s,t]=[t,s];D=-D;}
 const U=a[1]*b[2]-a[2]*b[1],V=a[2]*b[0]-a[0]*b[2];
 if(U<0||U>V||V>D)return;
 const g=gcd(U,gcd(V,D));if(D/g<Dmin)return;
 const w=[U/g,V/g,D/g],key=w.join(",");
 let data=directions.get(key);if(!data){data={w,pts:new Set()};directions.set(key,data);}
 const A=s*b[1]-t*a[1],B=t*a[0]-s*b[0];
 for(let r=0;r<w[2];r++){
  const x=A+U*r,y=B+V*r;
  if(x%D||y%D)continue;
  const aa=x/D,bb=y/D;
  if((!U&&aa<=0)||(U===V&&bb<=aa)||(V===D&&r<=bb))break;
  data.pts.add([aa,bb,r].join(","));break;
 }
}
for(let i=0;i<normals.length;i++)for(let j=i+1;j<normals.length;j++){
 const {u:a,active:s}=normals[i],{u:b,active:t}=normals[j];
 for(const x of s)for(const y of t)add(a,x,b,y);
}
let pairCount=[...directions.values()].reduce((s,d)=>s+d.pts.size,0);
for(const {u:a,byDegree} of normals)for(const [,cs,active] of byDegree)for(const s of active){
 const info = cs.map(([e,g])=>{
  let base=0;if(s<0&&g.length>1)base=Math.min(...g.map(([r])=>r*s));
  let mask=0n,sum=0n;for(const [r,c] of g){const z=c<<BigInt(r*s-base);mask|=z;sum+=z}
  return [e,bits(sum).map(i=>i+base),bits(sum&~mask).map(i=>i+base)];
 });
 for(let i=0;i<info.length;i++){
  const [e,,fresh]=info[i];if(!fresh.length)continue;
  for(let j=0;j<info.length;j++){
   if(j===i)continue;const [f,ex]=info[j];const v=e.map((a,i)=>a-f[i]);const g=gcd(v[0],gcd(v[1],v[2]));const w=v.map(a=>a/g);
   for(const x of fresh)for(const y of ex){const z=y-x;if(z%g===0)add(a,s,w,z/g);}
  }
 }
}

const xo = (n)=> {let p=0;for(const d of n.toString(2))p^=d==="1";return p;};
const coefflen = n => n.toString(2).length;
function canonical(w){
 const gs=groups(e=>dot(e,w));
 return gs.map(g=>{
  const parity=g.reduce((s,h)=>s^h.reduce((p,[,c])=>p^xo(c),0),0);
  const k=new Map();
  for(const h of g){
   if(h.length<=1)continue;
   const e0=h[0][0];
   const r=h.map(([e,c])=>[e.map((x,i)=>x-e0[i]),c]);
   const id=r.map(([e,c])=>e.join(",")+":"+c).join(";");
   if(k.has(id))k.delete(id);else k.set(id,r);
  }
  const pairs=[],larger=[];
  for(const g of k.values()){
   if(g.length===2){
    const c=g[0][1],d=g[1][1];pairs.push([g[1][0],c,d,coefflen(c),coefflen(d),xo(c)^xo(d)]);
   }else larger.push([g,g.reduce((s,[,c])=>s^xo(c),0)]);
  }
  return [parity,pairs,larger];
 });
}
function rayQ(gs,x){
 for(let m=2;m<=J;m++){
  let [p,ps,ls]=gs[m];
  for(const [e,c,d,lc,ld,old] of ps){
   const z=e[0]*x[0]+e[1]*x[1]+e[2]*x[2];if(z>=lc||z<=-ld)continue;
   p^=old^xo(z>=0?c+(d<<BigInt(z)):d+(c<<BigInt(-z)));
  }
  for(const [g,old] of ls){
   const ts=g.map(([e,c])=>[e[0]*x[0]+e[1]*x[1]+e[2]*x[2],c]).sort((a,b)=>a[0]-b[0]);
   let lo=ts[0][0],end=lo,v=0n;
   p^=old;
   for(const [z,c] of ts){
    if(z>end+2*m){p^=xo(v);v=0n;lo=z;}
    v+=c<<BigInt(z-lo);end=z;
   }
   p^=xo(v);
  }
  if(p)return m;
 }
 return 0;
}

const hist=Array.from({length:J+1},()=>({}));let nr=0;
for(const {w,pts} of directions.values()){
 if(!pts.size)continue;nr+=pts.size;
 const g=canonical(w), near=normals.filter(({u})=>dot(u,w)===0),d=w[2];
 for(const key of pts){
  const x=key.split(",").map(Number),counts={};const q=rayQ(g,x);if(q)counts[q]=1;
  for(const {u,row} of near){const j=row[dot(u,x)];if(j)counts[j]=(counts[j]??0)-1;}
  for(const [j,a] of Object.entries(counts))if(a){const k=d+","+x[2];hist[j][k]=(hist[j][k]??0)+a;}
 }
}
return {hist,nr,pairCount,nn:normals.length,nw:directions.size};
};
const brute=(J,extra,Dmin)=>{
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const fac=[1];for(let i=1;i<=J;i++)fac.push(fac.at(-1)*i);
const co=Array.from({length:J+1},(_,m)=>{const z=[];for(let a=0;a<=m;a++)for(let b=0;b<=m-a;b++)for(let c=0;c<=m-a-b;c++)z.push([[a,b,c],BigInt(fac[m]/(fac[a]*fac[b]*fac[c]*fac[m-a-b-c]))]);return z});
function groups(key){return co.map(comps=>{const g=new Map();for(const [e,c] of comps){const k=key(e);if(!g.has(k))g.set(k,[]);g.get(k).push([e,c]);}return [...g.values()]});}
function par(n){let p=0;for(const b of n.toString(2))p^=+b;return p;}
function first(gs,shift){for(let m=2;m<=J;m++){let p=0;for(const g of gs[m]){if(g.length===1)continue;p^=g.reduce((s,[,c])=>s^par(c),0);let lo=Infinity;const ts=g.map(([e,c])=>{const s=shift(e);lo=Math.min(lo,s);return [s,c]});let n=0n;for(const [s,c] of ts)n+=c<<BigInt(s-lo);for(const bit of n.toString(2))p^=+bit;}if(p)return m;}return 0;}
const normals=[];const H=2*J+extra;
for(let a=0;a<=J;a++)for(let b=-J;b<=J;b++)for(let c=-J;c<=J;c++){
 if((a||b||c)<=0||gcd(a,gcd(b,c))!==1)continue;
 const p=[a,b,c,-a-b-c].reduce((s,x)=>s+Math.max(0,x),0);if(p>J)continue;
 if(p*J<Dmin)continue;
 const u=[a,b,c], k=u.findIndex(x=>x), g=groups(e=>u.map((x,i)=>e[i]*u[k]-x*e[k]).join(","));
 const row={};for(let t=-H;t<=H;t++)if(p!==1||t!==0)row[t]=first(g,e=>{const n=e[k]*t,d=u[k];return (n-((n%d)+d)%d)/d});
 normals.push({u,p,row});
}
const directions=new Map();
for(let i=0;i<normals.length;i++)for(let j=i+1;j<normals.length;j++){
 let {u:a,p:ap}=normals[i],{u:b,p:bp}=normals[j];let D=a[0]*b[1]-a[1]*b[0];
 if(!D)continue;if(D<0){[a,b]=[b,a];[ap,bp]=[bp,ap];D=-D;}
 const U=a[1]*b[2]-a[2]*b[1],V=a[2]*b[0]-a[0]*b[2];
 if(U<0||U>V||V>D)continue;
 const g=gcd(U,gcd(V,D)); if(D/g<Dmin)continue;const w=[U/g,V/g,D/g],key=w.join(",");
 let data=directions.get(key);if(!data){data={w,pts:new Set()};directions.set(key,data);}
 for(let s=-H;s<=H;s++)if(s||ap!==1)for(let t=-H;t<=H;t++)if(t||bp!==1){
   const A=s*b[1]-t*a[1], B=t*a[0]-s*b[0];
   for(let r=0;r<w[2];r++){
     const x=A+U*r,y=B+V*r;
     if(x%D||y%D)continue;
     const aa=x/D,bb=y/D;
     if((!U&&aa<=0)||(U===V&&bb<=aa)||(V===D&&r<=bb))break;
     data.pts.add([aa,bb,r].join(","));break;
   }
 }
}
const xo = (n)=> {let p=0;for(const d of n.toString(2))p^=d==="1";return p;};
const coefflen = n => n.toString(2).length;
function canonical(w){
 const gs=groups(e=>dot(e,w));
 return gs.map(g=>{
  const parity=g.reduce((s,h)=>s^h.reduce((p,[,c])=>p^xo(c),0),0);
  const k=new Map();
  for(const h of g){
   if(h.length<=1)continue;
   const e0=h[0][0];
   const r=h.map(([e,c])=>[e.map((x,i)=>x-e0[i]),c]);
   const id=r.map(([e,c])=>e.join(",")+":"+c).join(";");
   if(k.has(id))k.delete(id);else k.set(id,r);
  }
  const pairs=[],larger=[];
  for(const g of k.values()){
   if(g.length===2){
    const c=g[0][1],d=g[1][1];pairs.push([g[1][0],c,d,coefflen(c),coefflen(d),xo(c)^xo(d)]);
   }else larger.push([g,g.reduce((s,[,c])=>s^xo(c),0)]);
  }
  return [parity,pairs,larger];
 });
}
function rayQ(gs,x){
 for(let m=2;m<=J;m++){
  let [p,ps,ls]=gs[m];
  for(const [e,c,d,lc,ld,old] of ps){
   const z=e[0]*x[0]+e[1]*x[1]+e[2]*x[2];if(z>=lc||z<=-ld)continue;
   p^=old^xo(z>=0?c+(d<<BigInt(z)):d+(c<<BigInt(-z)));
  }
  for(const [g,old] of ls){
   const ts=g.map(([e,c])=>[e[0]*x[0]+e[1]*x[1]+e[2]*x[2],c]).sort((a,b)=>a[0]-b[0]);
   let lo=ts[0][0],end=lo,v=0n;
   p^=old;
   for(const [z,c] of ts){
    if(z>end+2*m){p^=xo(v);v=0n;lo=z;}
    v+=c<<BigInt(z-lo);end=z;
   }
   p^=xo(v);
  }
  if(p)return m;
 }
 return 0;
}


const hist=Array.from({length:J+1},()=>({}));let nr=0;
for(const {w,pts} of directions.values()){
 if(!pts.size)continue;nr+=pts.size;
 const g=canonical(w), near=normals.filter(({u})=>dot(u,w)===0),d=w[2];
 for(const key of pts){
  const x=key.split(",").map(Number),counts={};const q=rayQ(g,x);if(q)counts[q]=1;
  for(const {u,row} of near){const j=row[dot(u,x)];if(j)counts[j]=(counts[j]??0)-1;}
  for(const [j,a] of Object.entries(counts))if(a){const k=d+","+x[2];hist[j][k]=(hist[j][k]??0)+a;}
 }
}
return {hist,nr,nn:normals.length,nw:directions.size};
};
const r=process.argv[2]==='brute'?brute(11,2,101):fresh(11,0,101);
const witnesses=[];
for(const d of [101,103,107,109,113,121]){
 const h=Array.from({length:d},(_,r0)=>r.hist[11][d+','+r0]??0);
 const p=d===121?11:d,gap=d/p,sum=h.reduce((a,b)=>a+b,0);
 witnesses.push([d,h[0]-h[d-gap],sum,(sum%p+p)%p]);
}
console.log(JSON.stringify({r,witnesses}));
