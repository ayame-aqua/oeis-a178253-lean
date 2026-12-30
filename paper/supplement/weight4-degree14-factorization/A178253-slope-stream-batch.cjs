#!/usr/bin/env node
'use strict';
// Node 18+. Terminal-active pair streaming verifier for 2 <= J < 24.
// The global state retains normal metadata and the signed phase histogram, not rays.
// At each direction only the ray set for that direction is stored.
const enumerateSlopes=(J,L=1,R=J*J,desired=null)=>{
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const inv=(a,m)=>{if(m===1)return 0;let [x,y,u,v]=[a,m,1,0];while(y){let q=Math.floor(x/y);[x,y,u,v]=[y,x-q*y,v,u-q*v];}if(x!==1)throw Error("nonunit");return (u%m+m)%m;};
 const result={};let keypairs=0,maxNormals=0,allSlopes=0;
 for(let d=L;d<=R;d++)if(!desired||desired.has(d))for(let B=0;B<=d;B++){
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
const replay=(J,extra,Dmin,desired,outdir)=>{
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const fac=[1n];for(let i=1;i<=J;i++)fac.push(fac.at(-1)*BigInt(i));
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
 const row={},terminal=new Set();
 const bits=c=>[...c.toString(2)].reverse().flatMap((bit,i)=>bit==='1'?[i]:[]);
 for(const chain of g[J])for(let i=0;i<chain.length;i++)for(let j=i+1;j<chain.length;j++){
   const [e,c]=chain[i],[f,b]=chain[j],step=(f[k]-e[k])/u[k];
   for(const x of bits(c))for(const y of bits(b)){const t=(x-y)/step;if(Number.isInteger(t)&&Math.abs(t)<=H&&(p!==1||t!==0))terminal.add(t);}
 }
 for(let t=-H;t<=H;t++)if(p!==1||t!==0)row[t]=first(g,e=>{const n=e[k]*t,d=u[k];return (n-((n%d)+d)%d)/d});
 normals.push({u,p,row,terminal});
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
  const tables=new Map(),larger=[];
  for(const g of k.values()){
   if(g.length===2){
    let c=g[0][1],d=g[1][1],e=g[1][0],k=gcd(e[0],gcd(e[1],e[2]));
    if(e.find(x=>x)<0){e=e.map(x=>-x);[c,d]=[d,c];}
    const u=e.map(x=>x/k),id=u.join(',');
    if(!tables.has(id))tables.set(id,[u,new Uint8Array(4*J+1)]);
    const tab=tables.get(id)[1],old=xo(c)^xo(d);
    for(let t=Math.ceil((-coefflen(d)+1)/k);t<=Math.floor((coefflen(c)-1)/k);t++){
      const h=t*k;
      tab[t+2*J]^=old^xo(h>=0?c+(d<<BigInt(h)):d+(c<<BigInt(-h)));
    }
   }else{
   const e=g[1][0],len=gcd(e[0],gcd(e[1],e[2])),sgn=e.find(x=>x)>0?1:-1;
   const u=e.map(x=>sgn*x/len),ix=u.findIndex(x=>x),terms=g.map(([e,c])=>[e[ix]/u[ix],c]);
   const collinear=terms.every(([t,c],i)=>Number.isInteger(t)&&u.every((a,j)=>a*t===g[i][0][j]));
   if(collinear){
    const id=u.join(',');
    if(!tables.has(id))tables.set(id,[u,new Uint8Array(4*J+1)]);
    const tab=tables.get(id)[1],old=terms.reduce((p,[t,c])=>p^xo(c),0);
    // Distinct integer k values imply disjoint coefficient bit ranges
    // when abs(t)>2J, since the sum of the coefficients is at most 4^J.
    for(let t=-2*J;t<=2*J;t++){
     const lo=Math.min(...terms.map(([k,c])=>k*t));
     let n=0n;
     for(const [k,c] of terms)n+=c<<BigInt(k*t-lo);
     tab[t+2*J]^=old^xo(n);
    }
   }else larger.push([g,g.reduce((s,[,c])=>s^xo(c),0)]);
   }
  }
  return [parity,[...tables.values()].filter(([u,t])=>t.some(x=>x)),larger];
 });
}
function rayQ(gs,x){
 for(let m=2;m<=J;m++){
  let [p,ps,ls]=gs[m];
  for(const [e,t] of ps){
   const z=e[0]*x[0]+e[1]*x[1]+e[2]*x[2]+2*J;
   if(z>=0&&z<t.length)p^=t[z];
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



const hull=enumerateSlopes(J,Dmin,J*J,desired).result;
const normalsMap=new Map(normals.map(q=>[q.u.join(","),q]));
for(const d of desired){
const hist=Array.from({length:J+1},()=>({}));let nr=0,nw=0,maxRays=0;
for(const [A,B,C,list] of hull[d]??[]){
 const w=[A,B,C];nw++;
 if(nw%1000===0)console.error('directions',nw,'candidates',nr);
 const near=list.map(u=>normalsMap.get(u.slice(0,3).join(",")));
 const rays=new Set();
 const eg=(a,b)=>{if(!b)return [Math.abs(a),Math.sign(a)||1,0];const [g,x,y]=eg(b,a%b);return [g,y,x-Math.trunc(a/b)*y];};
 const [gg,s0,t0]=eg(A,B),[g1,k,l]=eg(gg,d);
 if(g1!==1)throw Error('nonprimitive slope');
 const alpha=k*s0,beta=k*t0;
 for(let i=0;i<near.length;i++)for(let j=i+1;j<near.length;j++){
  let {u:a,p:ap,terminal:at}=near[i],{u:b,p:bp,terminal:bt}=near[j];let D=a[0]*b[1]-a[1]*b[0];
  if(!D)continue;if(D<0){[a,b]=[b,a];[ap,bp]=[bp,ap];[at,bt]=[bt,at];D=-D;}
  const U=a[1]*b[2]-a[2]*b[1],V=a[2]*b[0]-a[0]*b[2];
  if(U*d!==D*A||V*d!==D*B)throw Error('bad slope');
  for(let s=-H;s<=H;s++)if(s||ap!==1)for(let t=-H;t<=H;t++)if(t||bp!==1){
   if(!at.has(s)&&!bt.has(t))continue;
   const aa=s*b[1]-t*a[1],bb=t*a[0]-s*b[0],G=D/d;
   const c=-(alpha*aa+beta*bb);
   if(c%G)continue;
   const r=((c/G)%d+d)%d,x=aa+U*r,y=bb+V*r;
   if(x%D||y%D)continue;
   const m=x/D,n=y/D;
   if((!A&&m<=0)||(A===B&&n<=m)||(B===d&&r<=n))continue;
   rays.add([m,n,r].join(","));
  }
 }
 maxRays=Math.max(maxRays,rays.size);nr+=rays.size;
 const g=canonical(w);
 for(const key of rays){
  const x=key.split(",").map(Number),counts={};const q=rayQ(g,x);if(q===J)counts[q]=1;
  for(const {u,row} of near){const j=row[dot(u,x)];if(j===J)counts[j]=(counts[j]??0)-1;}
  for(const [j,a] of Object.entries(counts))if(a){const k=d+","+x[2];hist[j][k]=(hist[j][k]??0)+a;}
 }
}
const r={hist,nr,nw,maxRays};
if(!Number.isSafeInteger(r.nr)||!r.hist.every(row=>Object.values(row).every(Number.isSafeInteger)))throw Error("integer overflow");
const fs=require("fs"), path=require("path"), dest=path.join(outdir,"d"+d+".json");
fs.writeFileSync(dest+".tmp",JSON.stringify(r)+"\n");fs.renameSync(dest+".tmp",dest);console.error("DONE",d,nr,nw);
}
};
const J=Number(process.argv[2]??12),h=Number(process.argv[3]??0);
const ds=(process.argv[4]??'125,127,128,131,137,139,144').split(',').map(Number);
if(!Number.isInteger(J)||J<2||J>=24||2*J+h>47||h<0||ds.some(d=>!Number.isInteger(d)||d<1||d>J*J))throw Error('bad parameters');
replay(J,h,Math.min(...ds),new Set(ds),process.argv[5]);
