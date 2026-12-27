// Exact computational certificates for first odd Hamming-weight powers of
// odd four-bit integers, OEIS A178253. Node.js 18+, no third-party dependencies.
// Run all rows: node A178253-exponents-2-59.js
// Run selected rows: node A178253-exponents-2-59.js 51 53 55 56 59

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

const expected = [
  {"q":2,"kind":"family","d":[0,1,2,5],"h":[0,0,-1,0],"T":3,"pos":[0,3,5,15],"w":9},
  {"q":3,"kind":"family","d":[0,1,3,10],"h":[0,0,-1,0],"T":3,"pos":[0,3,8,30],"w":35},
  {"q":4,"kind":"family","d":[0,1,4,17],"h":[0,0,-2,0],"T":4,"pos":[0,4,14,68],"w":53},
  {"q":5,"kind":"family","d":[0,1,5,26],"h":[0,0,-2,0],"T":5,"pos":[0,5,23,130],"w":139},
  {"q":6,"kind":"family","d":[0,1,6,37],"h":[0,0,-2,0],"T":7,"pos":[0,7,40,259],"w":287},
  {"q":7,"kind":"family","d":[0,1,7,50],"h":[0,0,-2,0],"T":9,"pos":[0,9,61,450],"w":415},
  {"q":8,"kind":"family","d":[0,1,8,65],"h":[0,0,-3,0],"T":9,"pos":[0,9,69,585],"w":501},
  {"q":9,"kind":"family","d":[0,1,9,82],"h":[0,0,-3,0],"T":11,"pos":[0,11,96,902],"w":1111},
  {"q":10,"kind":"family","d":[0,1,10,101],"h":[0,0,-3,0],"T":13,"pos":[0,13,127,1313],"w":1419},
  {"q":11,"kind":"family","d":[0,1,11,122],"h":[0,0,-3,0],"T":16,"pos":[0,16,173,1952],"w":2075},
  {"q":12,"kind":"family","d":[0,1,12,145],"h":[0,0,-3,0],"T":17,"pos":[0,17,201,2465],"w":2787},
  {"q":13,"kind":"family","d":[0,1,13,170],"h":[0,0,-3,0],"T":19,"pos":[0,19,244,3230],"w":4011},
  {"q":14,"kind":"family","d":[0,1,14,197],"h":[0,0,-3,0],"T":22,"pos":[0,22,305,4334],"w":5687},
  {"q":15,"kind":"family","d":[0,1,15,226],"h":[0,0,-3,0],"T":23,"pos":[0,23,342,5198],"w":8055},
  {"q":16,"kind":"family","d":[0,1,16,257],"h":[0,0,-4,0],"T":23,"pos":[0,23,364,5911],"w":8467},
  {"q":17,"kind":"family","d":[0,1,17,290],"h":[0,0,-4,0],"T":25,"pos":[0,25,421,7250],"w":10859},
  {"q":18,"kind":"family","d":[0,1,18,325],"h":[0,0,-4,0],"T":27,"pos":[0,27,482,8775],"w":13183},
  {"q":19,"kind":"family","d":[0,1,19,362],"h":[0,0,-4,0],"T":29,"pos":[0,29,547,10498],"w":16543},
  {"q":20,"kind":"family","d":[0,1,20,401],"h":[0,0,-4,0],"T":31,"pos":[0,31,616,12431],"w":19703},
  {"q":21,"kind":"family","d":[0,1,21,442],"h":[0,0,-4,0],"T":33,"pos":[0,33,689,14586],"w":23895},
  {"q":22,"kind":"family","d":[0,1,22,485],"h":[0,0,-4,0],"T":35,"pos":[0,35,766,16975],"w":29271},
  {"q":23,"kind":"family","d":[0,1,23,530],"h":[0,0,-4,0],"T":37,"pos":[0,37,847,19610],"w":36287},
  {"q":24,"kind":"family","d":[0,1,25,625],"h":[0,0,0,0],"T":38,"pos":[0,38,950,23750],"w":39909},
  {"q":25,"kind":"family","d":[0,0,9,26],"h":[0,37,-37,0],"T":1002,"pos":[0,37,8981,26052],"w":50001},
  {"q":26,"kind":"family","d":[0,10,29,39],"h":[0,9,11,-11],"T":439,"pos":[0,4399,12742,17110],"w":51473},
  {"q":27,"kind":"family","d":[0,29,44,87],"h":[0,-9,-9,9],"T":342,"pos":[0,9909,15039,29763],"w":61873},
  {"q":28,"kind":"family","d":[0,10,29,39],"h":[0,7,8,-8],"T":353,"pos":[0,3537,10245,13759],"w":53747},
  {"q":29,"kind":"family","d":[0,44,74,103],"h":[0,6,6,-7],"T":278,"pos":[0,12238,20578,28627],"w":84805},
  {"q":30,"kind":"family","d":[0,11,32,43],"h":[0,10,10,-10],"T":487,"pos":[0,5367,15594,20931],"w":80411},
  {"q":31,"kind":"family","d":[0,146,209,250],"h":[0,-3,2,3],"T":173,"pos":[0,25255,36159,43253],"w":111697},
  {"q":32,"kind":"family","d":[0,102,256,407],"h":[0,-2,-2,2],"T":102,"pos":[0,10402,26110,41516],"w":116569},
  {"q":33,"kind":"family","d":[0,59,74,103],"h":[0,7,-8,-8],"T":401,"pos":[0,23666,29666,41295],"w":122093},
  {"q":34,"kind":"family","d":[0,12,35,47],"h":[0,8,10,-10],"T":520,"pos":[0,6248,18210,24430],"w":112325},
  {"q":35,"kind":"family","d":[0,1,35,36],"h":[0,0,-1,24],"T":857,"pos":[0,857,29994,30876],"w":113477},
  {"q":36,"kind":"family","d":[0,13,38,51],"h":[0,7,9,-9],"T":493,"pos":[0,6416,18743,25134],"w":120615},
  {"q":37,"kind":"family","d":[0,1,34,35],"h":[0,0,0,25],"T":865,"pos":[0,865,29410,30300],"w":131161},
  {"q":38,"kind":"family","d":[0,1,35,36],"h":[0,0,-2,23],"T":892,"pos":[0,892,31218,32135],"w":144631},
  {"q":39,"kind":"family","d":[0,1,35,36],"h":[0,0,-8,17],"T":922,"pos":[0,922,32262,33209],"w":156263},
  {"q":40,"kind":"family","d":[0,1,33,34],"h":[0,0,-21,4],"T":917,"pos":[0,917,30240,31182],"w":164467},
  {"q":41,"kind":"family","d":[0,1,34,35],"h":[0,0,-12,13],"T":933,"pos":[0,933,31710,32668],"w":178329},
  {"q":42,"kind":"family","d":[0,1,33,34],"h":[0,0,-3,22],"T":927,"pos":[0,927,30588,31540],"w":192083},
  {"q":43,"kind":"family","d":[0,1,35,36],"h":[0,0,99,124],"T":870,"pos":[0,870,30549,31444],"w":207327},
  {"q":44,"kind":"family","d":[0,1,36,37],"h":[0,0,361,386],"T":635,"pos":[0,635,23221,23881],"w":219323},
  {"q":45,"kind":"family","d":[0,1,29,30],"h":[0,0,-89,-64],"T":1019,"pos":[0,1019,29462,30506],"w":235415},
  {"q":46,"kind":"family","d":[0,3,35,38],"h":[0,0,-38,-63],"T":706,"pos":[0,2118,24672,26765],"w":250577},
  {"q":47,"kind":"family","d":[0,2,33,35],"h":[0,0,26,1],"T":845,"pos":[0,1690,27911,29576],"w":268293},
  {"q":48,"kind":"family","d":[0,3,35,38],"h":[0,0,206,231],"T":869,"pos":[0,2607,30621,33253],"w":279651},
  {"q":49,"kind":"family","d":[0,3,34,37],"h":[0,0,-145,-173],"T":724,"pos":[0,2172,24471,26615],"w":321599},
  {"q":50,"kind":"family","d":[0,7,15,22],"h":[0,0,81,106],"T":1857,"pos":[0,12999,27936,40960],"w":315831},
  {"q":51,"kind":"family","d":[0,127,448,655],"h":[0,51,183,267],"T":106,"pos":[0,13513,47671,69697],"w":651033},
  {"q":52,"kind":"family","d":[0,9,35,44],"h":[0,6,23,4],"T":1007,"pos":[0,9069,35268,44312],"w":352995},
  {"q":53,"kind":"family","d":[0,105,319,715],"h":[0,60,179,399],"T":122,"pos":[0,12870,39097,87629],"w":805147},
  {"q":54,"kind":"family","d":[0,24,29,53],"h":[0,9,6,40],"T":841,"pos":[0,20193,24395,44613],"w":383207},
  {"q":55,"kind":"family","d":[0,118,289,651],"h":[0,69,171,385],"T":114,"pos":[0,13521,33117,74599],"w":835677},
  {"q":56,"kind":"family","d":[0,64,183,493],"h":[0,20,53,149],"T":221,"pos":[0,14164,40496,109102],"w":930541},
  {"q":57,"kind":"witness","pos":[0,43588,64177,78386],"w":921099},
  {"q":58,"kind":"witness","pos":[0,9364,11347,68748],"w":955397},
  {"q":59,"kind":"witness","pos":[0,44312,65243,79688],"w":1029775}
];

if (expected.length !== 58 || expected.some((x,i)=>x.q!==i+2 || x.kind!==(x.q<=56?'family':'witness'))) throw Error('incomplete index');
const args = process.argv.slice(2).map(Number);
if (args.some(q=>!Number.isInteger(q)||q<2||q>59)) throw Error('Each requested q must be an integer from 2 to 59');
for (const x of expected) {
 if (args.length && !args.includes(x.q)) continue;
 if (x.pos[0]!==0 || x.pos.some((e,i)=>i>0 && e<=x.pos[i-1])) throw Error('unordered positions '+x.q);
 const y=x.kind==='family'?cert(x.d,x.h,x.q):point(x.pos,x.q);
 if (JSON.stringify(x)!==JSON.stringify(y)) throw Error('replay mismatch '+x.q);
 console.log(x.q,x.kind,x.pos.slice(1).join(','),x.w);
}
console.log('All requested rows passed.');
