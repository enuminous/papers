// SD-001A exact geometry and combinatorics. Run: node SD-001A-antipodal.cjs
'use strict';
const assert=require('node:assert/strict');
const add=([a,b],[c,d])=>[a+c,b+d];
const neg=([a,b])=>[-a,-b];
const sub=(x,y)=>add(x,neg(y));
const mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d];
const zero=([a,b])=>a===0&&b===0;
const Z=[0,0],O=[1,0],M=[-1,0],P=[0,1];
const axes=[[Z,O,P],[Z,M,P],[O,P,Z],[M,P,Z],[P,Z,O],[P,Z,M]];
const vadd=(a,b)=>a.map((x,i)=>add(x,b[i]));
const vneg=a=>a.map(neg);
const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add,Z);
const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
const sign=([a,b])=>{
  // sign(a+b*phi) = sign(2a+b+b*sqrt(5)), exact integer comparisons
  const A=2*a+b,B=b;
  if(!A)return Math.sign(B);
  if(!B||Math.sign(A)===Math.sign(B))return Math.sign(A);
  const cmp=A*A-5*B*B;
  return cmp>0?Math.sign(A):cmp<0?Math.sign(B):0;
};
const key=v=>JSON.stringify(v);
const pop=n=>{let c=0;for(;n;n>>>=1)c+=n&1;return c;};
const vertices=axes.flatMap(v=>[v,vneg(v)]);
assert.equal(new Set(vertices.map(key)).size,12);
assert(vertices.every(v=>JSON.stringify(dot(v,v))===JSON.stringify([2,1])));
let icoEdges=0,icoDegrees=Array(12).fill(0);
for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){
  const d=vadd(vertices[i],vneg(vertices[j]));
  if(key(dot(d,d))===key([4,0])){icoEdges++;icoDegrees[i]++;icoDegrees[j]++;}
}
assert.equal(icoEdges,30);assert(icoDegrees.every(d=>d===5));
const points=Array.from({length:64},(_,m)=>axes.reduce((v,a,i)=>vadd(v,(m>>i)&1?a:vneg(a)),[Z,Z,Z]));
assert.equal(new Set(points.map(key)).size,64);
assert(points.every((v,m)=>key(vneg(v))===key(points[m^63])));
assert(!points.some(v=>v.every(zero)));
let edges=0,triangles=0;
for(let i=0;i<64;i++)for(let j=i+1;j<64;j++)if(pop(i^j)===1){
  edges++;
  for(let k=j+1;k<64;k++)if(pop(i^k)===1&&pop(j^k)===1)triangles++;
}
assert.equal(edges,192);assert.equal(triangles,0);
// A supporting plane normal perpendicular to each generator pair yields a
// parallelogram face if no third generator lies in that plane.
const faces=[];const hull=new Set();
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){
  const n=cross(axes[i],axes[j]);
  assert(!n.every(zero));
  for(const direction of [1,-1]){
    const signs=axes.map(a=>direction*sign(dot(n,a)));
    assert.equal(signs.filter(x=>x===0).length,2);
    const corners=[];
    for(let m=0;m<64;m++)if(signs.every((s,k)=>s===0||s===(((m>>k)&1)?1:-1))){corners.push(m);hull.add(m);}
    assert.equal(corners.length,4);
    faces.push(corners.sort((a,b)=>a-b));
  }
}
assert.equal(new Set(faces.map(JSON.stringify)).size,30);
assert.equal(hull.size,32);
const hullEdges=new Set();
for(const f of faces)for(const a of f)for(const b of f)if(a<b&&pop(a^b)===1)hullEdges.add(a+":"+b);
assert.equal(hullEdges.size,60);
assert.equal(hull.size-hullEdges.size+faces.length,2);
// Each facet is a supporting plane and has four vertices only.
const tetraCounts=Array.from({length:8},(_,m)=>({m,vertices:(m+1)*(m+2)*(m+3)/6}));
assert(!tetraCounts.some(t=>t.vertices===64));
assert.equal(tetraCounts[5].vertices,56);assert.equal(tetraCounts[6].vertices,84);
// Pair the six axes into three groups of two. Count all unordered matchings.
function matchings(xs){if(!xs.length)return [[]];const [a,...rest]=xs;return rest.flatMap((b,i)=>matchings(rest.filter((_,j)=>j!==i)).map(t=>[[a,b],...t]));}
const pairs=matchings([0,1,2,3,4,5]);assert.equal(pairs.length,15);
const normalize=p=>p.map(q=>q.slice().sort((a,b)=>a-b).join(',')).sort().join('|');
// Label-free order-five action: one fixed axis, other five cycled.
// Any such permutation has no invariant perfect matching.
const rot=[0,2,3,4,5,1];
const fixed=pairs.filter(p=>normalize(p)===normalize(p.map(q=>q.map(i=>rot[i]))));
assert.equal(fixed.length,0);
// A fixed arbitrary grouping identifies bit pairs with four symbols,
// i.e. length-three words over a tetrahedral vertex alphabet.
const words=Array.from({length:64},(_,i)=>[i&3,(i>>2)&3,(i>>4)&3]);
assert.equal(new Set(words.map(key)).size,64);
const h4edges=64*3*3/2; // Hamming graph K4 Cartesian product K4 Cartesian product K4
assert.equal(h4edges,288);
const sierpinski=[4];for(let i=0;i<3;i++)sierpinski.push(4*sierpinski.at(-1)-6);
assert.equal(sierpinski[3],130);
const result={id:"SD-001A",arithmetic:"exact integer coefficients in Z[phi]; no floating point geometry",icosahedron:{vertices:vertices.length,antipodalPairs:6,edges:icoEdges,degrees:icoDegrees},configuration:{count:points.length,distinctProjectedPoints:new Set(points.map(key)).size,centralSymmetry:true,originPresent:false,hypercubeEdges:edges,triangles},zonotope:{facets:faces.length,vertices:hull.size,edges:hullEdges.size,nonHullPoints:points.length-hull.size},tetrahedralBarycentricLattice:tetraCounts,groupings:{perfectMatchings:pairs.length,invariantUnderFiveCycle:fixed.length,fourSymbolWords:words.length,fourSymbolHammingEdges:h4edges},recursiveTetrahedra:{depth:3,cells:4**3,distinctCornerVertices:sierpinski[3]},scope:"Counts and obstructions for specified constructions only; actual Blueprint Filter incidence not supplied."};
console.log(JSON.stringify(result,null,2));
