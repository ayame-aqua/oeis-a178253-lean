// Independent exact point replay: binary weight-four bases with first exponents 62–65.
// Node.js 18+, no dependencies. Every power is multiplied by shift-and-add.
const rows = [
  {
    "q": 62,
    "tag": "62",
    "pos": [
      16310,
      45347,
      69304
    ],
    "terminal": 942627
  },
  {
    "q": 63,
    "tag": "63",
    "pos": [
      16214,
      45080,
      68896
    ],
    "terminal": 987907
  },
  {
    "q": 64,
    "tag": "64",
    "pos": [
      16406,
      45614,
      69712
    ],
    "terminal": 1004135
  },
  {
    "q": 65,
    "tag": "65a",
    "pos": [
      16342,
      45436,
      69440
    ],
    "terminal": 1049079
  },
  {
    "q": 65,
    "tag": "65b",
    "pos": [
      16374,
      45525,
      69576
    ],
    "terminal": 1049061
  }
];
const nibble = [0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4];
function weight(n) {
  let w = 0;
  for (const c of n.toString(16)) w += nibble[parseInt(c, 16)];
  return w;
}
for (const {q, tag, pos, terminal} of rows) {
  if (!(0 < pos[0] && pos[0] < pos[1] && pos[1] < pos[2])) throw Error("unordered positions");
  const [a,b,c] = pos.map(BigInt);
  let x = 1n;
  for (let n = 1; n <= q; n++) {
    x += (x << a) + (x << b) + (x << c);
    const w = weight(x);
    if (w % 2 !== Number(n === q)) throw Error("parity mismatch " + tag + " at " + n);
    if (n === q && w !== terminal) throw Error("weight mismatch " + tag);
  }
  console.log("Passed " + tag + ": " + pos.join(",") + "; terminal weight " + terminal);
}
