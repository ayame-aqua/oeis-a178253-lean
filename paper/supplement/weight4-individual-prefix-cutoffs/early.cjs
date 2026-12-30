#!/usr/bin/env node
'use strict';
// Exact terminal top-band certificates, including the nonzero generic baseline at j=24.
const verify=(()=>{const orthogonal=(J,L=1,R=J*J)=>{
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
};const collinear=(list,J)=>{
const full=list.map(([x,y,z])=>[-x-y-z,x,y,z]);
for(let i=0;i<full.length;i++)for(let j=i+1;j<full.length;j++)for(const s of [-1,1])for(const t of [-1,1]){
 let v=0;for(let k=0;k<4;k++)v+=Math.max(0,s*full[i][k],t*full[j][k]);
 if(v<=J)return false;
}
return true;
};return (J,ds)=>{
const f=[1n];for(let i=1;i<=J;i++)f[i]=f[i-1]*BigInt(i);
const hit=new Map();const par=n=>[...n.toString(2)].reduce((p,b)=>p^+b,0);
function labels(u){
 const key=u.slice(0,3).join(",");if(hit.has(key))return hit.get(key);
 const [a,b,c,p]=u;if(p!==J)throw Error('unexpected mass');
 const full=[-a-b-c,a,b,c];
 let pos=f[J],neg=f[J];
 for(const t of full){if(t>0)pos/=f[t];if(t<0)neg/=f[-t];}
 const base=par(pos)^par(neg),r=new Set();
 for(let t=-2*J;t<=2*J;t++){
  const n=t>=0?neg+(pos<<BigInt(t)):pos+(neg<<BigInt(-t));
  if(base!==par(n))r.add(t);
 }
 hit.set(key,r);return r;
}
let rays=0,used=0,dirs=0;const hist={};
for(const d of ds){
 if(d<=J*(J-1))throw Error('requires top band');
 const data=orthogonal(J,d,d).result[d]??[];dirs+=data.length;const h=Array(d).fill(0);hist[d]=h;
 for(const [A,B,C,ns] of data){
  if(!collinear(ns,J))throw Error('triangle!');
  const pts=new Set();
  for(let i=0;i<ns.length;i++)for(let j=i+1;j<ns.length;j++){
   let a=ns[i],b=ns[j],D=a[0]*b[1]-a[1]*b[0];if(D<0){[a,b]=[b,a];D=-D;}
   const U=a[1]*b[2]-a[2]*b[1],V=a[2]*b[0]-a[0]*b[2];
   for(const s of labels(a))for(const t of labels(b)){
    const x=s*b[1]-t*a[1],y=a[0]*t-b[0]*s;
    for(let r=0;r<d;r++){
     const m=x+U*r,n=y+V*r;if(m%D||n%D)continue;
     pts.add([m/D,n/D,r].join(","));break;
    }
   }
  }
  rays+=pts.size;
  for(const k of pts){
   const x=k.split(",").map(Number);
   let n=0;
   for(const a of ns)if(labels(a).has(x[0]*a[0]+x[1]*a[1]+x[2]*a[2]))n++;
   if(n<2)throw Error('bad ray');used++;h[x[2]]+=(J===24?-1:1)*(n%2-n);
  }
 }
}
return {hist,rays,used,dirs};
}})();
const results=[];
for(const [j,d] of [[18,317],[19,361],[20,397],[21,439],[22,479],[23,529],[24,571]])results.push({j,d,...verify(j,[d])});
console.log(JSON.stringify(results));

