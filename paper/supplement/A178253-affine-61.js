// Independent exact affine certificate for the late first-exponent family.
// Node.js 18+, no third-party dependencies.
const nib=[0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4];
function wt(x){let h=x.toString(16),n=0;for(let i=0;i<h.length;i++){let k=h.charCodeAt(i);n+=nib[k<58?k-48:k-87];}return n;}
function full(pos,q){let x=1n,v=pos.slice(1).map(BigInt),w=[];for(let m=1;m<=q;m++){const p=x;x=p+(p<<v[0])+(p<<v[1])+(p<<v[2]);w.push(wt(x));}return w;}
function cert(d,h,q) {
 const off=h.map(x=>x-Math.min(...h)).map(BigInt),D=d.at(-1);
 let C=new Map([[0,1n]]),T=1,W=[];
 for(let m=1;m<=q;m++){
  const N=new Map();
  for(const [i,x] of C)for(let j=0;j<4;j++){let k=i+d[j];N.set(k,(N.get(k)||0n)+(x<<off[j]));}
  C=N;
  let prev=null,w=0;
  for(const [i,x] of [...C].sort((a,b)=>a[0]-b[0])){
   let L=(x&-x).toString(2).length-1,H=x.toString(2).length-1;
   if(prev)T=Math.max(T,Math.floor((prev[1]-L)/(i-prev[0]))+1);
   prev=[i,H];w+=wt(x);
  }
  W.push(w);
 }
 for(let j=1;j<4;j++){const k=d[j]-d[j-1];if(k===0){if(h[j]<=h[j-1])throw Error('unordered fixed offsets');continue;}T=Math.max(T,Math.floor((h[j-1]-h[j])/k)+1);}
 if(W.slice(0,-1).some(x=>x%2)||!(W.at(-1)%2))throw Error('parities: '+q+' '+W);
 const pos=d.map((x,i)=>x*T+h[i]),f=full(pos,q);
 if(JSON.stringify(f)!==JSON.stringify(W))throw Error('full differs '+q);
 return {q,kind:'family',d,h,T,pos,w:W.at(-1)};
}
function point(pos,q){const w=full(pos,q);if(w.slice(0,-1).some(x=>x%2)||!(w.at(-1)%2))throw Error('point');return {q,kind:'witness',pos,w:w.at(-1)};}


const expected = {"q":61,"kind":"family","d":[0,32,89,136],"h":[0,22,46,80],"T":518,"pos":[0,16598,46148,70528],"w":913393};
const got = cert(expected.d, expected.h, expected.q);
if (JSON.stringify(got) !== JSON.stringify(expected)) throw Error('q=61 replay mismatch');
console.log(JSON.stringify(got));
