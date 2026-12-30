#!/usr/bin/env node
'use strict';
// Usage: node shell.cjs A178253-weight4-distribution-summary.csv A178253-weight4-D-modes.csv
const fs=require('node:fs'),f=(summary,modes)=>{
const g=(a,b)=>b?g(b,a%b):a<0n?-a:a,lcm=(a,b)=>a/g(a,b)*b;
const parse=s=>s.trim().split(/\r?\n/).slice(1).map(r=>r.split(","));
const frac=(v,d)=>{const f=g(v,d);return (v/f)+"/"+(d/f);};
const factor=n=>{const S=[];for(let i=2;i<=n;i++)if(n%i===0){S.push(i);while(n%i===0)n/=i;}return S;};
const all=parse(modes),result=[];
for(const [j0,A,P0] of parse(summary)){
 const j=Number(j0),P=Number(P0);let [an,ad]=A.split("/").map(BigInt);ad??=1n;
 const h=all.filter(r=>Number(r[0])===j).map(([,k,d,v])=>{
  const e=Number(k),a=v.trim().split(" ").map(BigInt),r=Array.from({length:e},(_,i)=>i<a.length?a[i]:e-1-i<a.length?-a[e-1-i]:0n);
  return {e,d:BigInt(d),q:r.map((x,i)=>x-r[(i+e-1)%e])};
 });
 const den=h.reduce((a,v)=>lcm(a,v.d),ad);
 let blocks=factor(P).map(p=>[p]);
 for(const z of h){const ps=factor(z.e),selected=blocks.filter(a=>a.some(x=>ps.includes(x)));
 if(selected.length>1){blocks=blocks.filter(a=>!selected.includes(a));blocks.push(selected.flat());}}
 let lo=2n*an*(den/ad),hi=lo,count=1n,maxCount=1n,total=1,bm=[],bM=[];
 for(const b of blocks){const local=h.filter(r=>factor(r.e).some(x=>b.includes(x)));
  const u=Number(local.reduce((a,v)=>lcm(a,BigInt(v.e)),1n));total*=u;let mn,mx,c=0,cM=0,rm=0,rM=0;
  for(let k=0;k<u;k++){let value=0n;for(const {e,q,d} of local)value+=q[k%e]*(den/d);
   if(mn===undefined||value<mn){mn=value;rm=k;c=1;}else if(value===mn)c++;
   if(mx===undefined||value>mx){mx=value;rM=k;cM=1;}else if(value===mx)cM++;
  }
  lo+=mn;hi+=mx;count*=BigInt(c);maxCount*=BigInt(cM);bm.push([u,rm]);bM.push([u,rM]);
 }
 if(total!==P)throw Error('wrong CRT period '+j);
 const combine=a=>{let n=0,t=1;for(const [p,q] of a){while(n%p!==q)n+=t;t*=p;}return n;};
 result.push({j,P,min:frac(lo,den),max:frac(hi,den),rMin:combine(bm),rMax:combine(bM),minResidues:Number(count),maxResidues:Number(maxCount),largestBlock:Math.max(1,...bm.map(a=>a[0]))});
}
return result;
};
if(process.argv.length!==4)throw Error('pass the PR #21 summary and modes CSVs');
console.log(JSON.stringify(f(fs.readFileSync(process.argv[2],'utf8'),fs.readFileSync(process.argv[3],'utf8')),null,2));
