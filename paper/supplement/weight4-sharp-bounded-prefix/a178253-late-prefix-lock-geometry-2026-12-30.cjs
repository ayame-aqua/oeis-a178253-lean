#!/usr/bin/env node
'use strict';
// Exact rank-one prefix labels and denominator support for cutoffs 25..36.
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
const geometricSupport=(live,D=577)=>{
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const perm=(v)=>!v.length?[[]]:v.flatMap((x,i)=>perm(v.filter((_,j)=>i!==j)).map(q=>[x,...q]));
 const norm=Array.from({length:37},()=>[]);
 for(let a=0;a<=36;a++)for(let b=-36;b<=36;b++)for(let c=-36;c<=36;c++){
  if((a||b||c)<=0||gcd(a,gcd(b,c))!==1)continue;
  const p=Math.max(0,a)+Math.max(0,b)+Math.max(0,c)+Math.max(0,-a-b-c);if(p<=36)norm[p].push([a,b,c]);
 }
 const ans=new Map(), ext=new Map();let orbits=0;
 for(const {p,survivors} of live){
  const latest=new Map();
  for(const [v,q,t] of survivors)if(p*q>=D){const key=v.join(",");if(!latest.has(key)||q>latest.get(key)[1])latest.set(key,[v,q]);}
  orbits+=latest.size;
  for(const [v,q] of latest.values())for(const r of perm(v)){
   const [a,b,c]=r.slice(1);const bnd=Math.max(Math.abs(a),Math.abs(b),Math.abs(a+b));
   for(let m=Math.ceil(D/bnd);m<=q;m++)for(const x of norm[m]){
    let U=b*x[2]-c*x[1],V=c*x[0]-a*x[2],det=a*x[1]-b*x[0];
    if(det<0){U=-U;V=-V;det=-det;}if(det<D||U<0||U>V||V>det)continue;
    const g=gcd(U,gcd(V,det));let d=det/g;if(d<D)continue;
    if(!ans.has(d)||m<ans.get(d))ans.set(d,m);
    if(d>792){const k=[a,b,c,U/g,V/g,d].join(",");ext.set(k,[d,[a,b,c],x,[U/g,V/g,d]]);}
   }
  }
 }
 return {orbits,rows:[...ans].sort((a,b)=>a[0]-b[0]),ext:[...ext.values()]};
};
const a=rankOne(17),b=geometricSupport(a);
const periods=[];
for(let J=25;J<=36;J++){
 const d=b.rows.filter(([,m])=>m<=J).map(([d])=>d);
 let last=1;const missing=[];
 for(let q=2;q<=816;q++){
  let p=2;while(p*p<=q&&q%p)p++;if(q%p)p=q;let z=q;while(z%p===0)z/=p;if(z>1)continue;
  if(q<=576||d.some(x=>x%q===0))last=q;else missing.push(q);
 }
 periods.push({J,highestRayDenominator:Math.max(576,...d),lcmCutoff:last,excludedBelowCutoff:missing.filter(x=>x<last)});
}
console.log(JSON.stringify({rankOne:a.map(({p,nor,counts,witnesses})=>({p,nor,counts,witnesses})),geometricSupport:b,periods},null,2));

