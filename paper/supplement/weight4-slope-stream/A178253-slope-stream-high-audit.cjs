#!/usr/bin/env node
'use strict';
// Node 18+. Exact all-pairs streaming certificate for selected J=12 denominators.
// The global state retains normal metadata and the signed phase histogram, not rays.
// At each direction only the ray set for that direction is stored.
const enumerateSlopes=(J,L=1,R=J*J)=>{
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const inv=(a,m)=>{if(m===1)return 0;let [x,y,u,v]=[a,m,1,0];while(y){let q=Math.floor(x/y);[x,y,u,v]=[y,x-q*y,v,u-q*v];}if(x!==1)throw Error("nonunit");return (u%m+m)%m;};
 const result={};let keypairs=0,maxNormals=0,allSlopes=0;
 for(let d=L;d<=R;d++)for(let B=0;B<=d;B++){
  const g=gcd(B,d), M=d/g, beta=inv(B/g,M);
  for(let A=0;A<=B;A++){
   if(gcd(A,g)!==1)continue;allSlopes++;
   const normals=[];
   for(let i=0;i<=Math.floor(J/g);i++){
    const x=g*i, r=((-i*A*beta)%M+M)%M;
    const lo=i===0?0:-J;
    for(let y=r+M*Math.ceil((lo-r)/M);y<=J-x;y+=M){
     if(!x&&!y)continue;
     const z=-(A*x+B*y)/d;
     if(!Number.isInteger(z))throw Error('bad residue');
     if(gcd(x,gcd(y,z))!==1)continue;
     const p=Math.max(0,x)+Math.max(0,y)+Math.max(0,z)+Math.max(0,-x-y-z);
     if(p<=J)normals.push([x,y,z,p]);
    }
   }
   if(normals.length>=2){
    (result[d]??=[]).push([A,B,d,normals]);
    keypairs+=normals.length*(normals.length-1)/2;
    maxNormals=Math.max(maxNormals,normals.length);
   }
  }
 }
 return {result,keypairs,maxNormals,allSlopes};
};
const replay=(J,extra,Dmin,desired)=>{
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



const hull=enumerateSlopes(J,Dmin,J*J).result;
const normalsMap=new Map(normals.map(q=>[q.u.join(","),q]));
const hist=Array.from({length:J+1},()=>({}));let nr=0,nw=0,maxRays=0;
for(const d of desired)for(const [A,B,C,list] of hull[d]??[]){
 const w=[A,B,C];nw++;
 const near=list.map(u=>normalsMap.get(u.slice(0,3).join(",")));
 const rays=new Set();
 for(let i=0;i<near.length;i++)for(let j=i+1;j<near.length;j++){
  let {u:a,p:ap}=near[i],{u:b,p:bp}=near[j];let D=a[0]*b[1]-a[1]*b[0];
  if(!D)continue;if(D<0){[a,b]=[b,a];[ap,bp]=[bp,ap];D=-D;}
  const U=a[1]*b[2]-a[2]*b[1],V=a[2]*b[0]-a[0]*b[2];
  if(U*d!==D*A||V*d!==D*B)throw Error('bad slope');
  for(let s=-H;s<=H;s++)if(s||ap!==1)for(let t=-H;t<=H;t++)if(t||bp!==1){
   const aa=s*b[1]-t*a[1],bb=t*a[0]-s*b[0];
   for(let r=0;r<d;r++){
    const x=aa+U*r,y=bb+V*r;
    if(x%D||y%D)continue;
    const m=x/D,n=y/D;
    if((!A&&m<=0)||(A===B&&n<=m)||(B===d&&r<=n))break;
    rays.add([m,n,r].join(","));break;
   }
  }
 }
 maxRays=Math.max(maxRays,rays.size);nr+=rays.size;
 const g=canonical(w);
 for(const key of rays){
  const x=key.split(",").map(Number),counts={};const q=rayQ(g,x);if(q)counts[q]=1;
  for(const {u,row} of near){const j=row[dot(u,x)];if(j)counts[j]=(counts[j]??0)-1;}
  for(const [j,a] of Object.entries(counts))if(a){const k=d+","+x[2];hist[j][k]=(hist[j][k]??0)+a;}
 }
}
return {hist,nr,nw,maxRays};
};
const h=Number(process.argv[2]??2);
if (![0,2].includes(h)) throw Error('choose halo extension 0 or 2');
const r=replay(12,h,122,new Set([125,127,128,131,137,139,144]));
console.log(JSON.stringify(r));

