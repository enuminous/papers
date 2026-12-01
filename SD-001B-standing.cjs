// SD-001B: standing-frame selection and two renderings of a shared 64-state set.
// Run: node SD-001B-standing.cjs
'use strict';
const assert=require('node:assert/strict');
const Z=[0,0],O=[1,0],M=[-1,0],P=[0,1];
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-a,-b], sub=(x,y)=>add(x,neg(y));
const mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d];
const sign=([a,b])=>{const A=2*a+b,B=b;if(!A)return Math.sign(B);if(!B||Math.sign(A)===Math.sign(B))return Math.sign(A);const q=A*A-5*B*B;return q>0?Math.sign(A):q<0?Math.sign(B):0;};
const cmp=(a,b)=>sign(sub(a,b)),key=v=>JSON.stringify(v);
const vadd=(a,b)=>a.map((x,i)=>add(x,b[i])),vneg=a=>a.map(neg);
const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add,Z);
const axes=[[Z,O,P],[Z,M,P],[O,P,Z],[M,P,Z],[P,Z,O],[P,Z,M]];
const vs=axes.flatMap(v=>[v,vneg(v)]);
const adj=vs.map((a,i)=>vs.map((b,j)=>i!==j&&key(dot(vadd(a,vneg(b)),vadd(a,vneg(b))))===key([4,0])));
const ids=Array.from({length:12},(_,i)=>i);
function matchings(xs){if(!xs.length)return [[]];const [a,...r]=xs;return r.flatMap((b,i)=>matchings(r.filter((_,j)=>j!==i)).map(t=>[[a,b],...t]));}
const all=matchings([0,1,2,3,4,5]);
const norm=p=>p.map(q=>q.slice().sort((a,b)=>a-b).join(',')).sort().join('|');
assert.equal(all.length,15);
const projections=n=>axes.map(a=>dot(n,a));
const scores=d=>d.map(x=>mul(x,x));
const cost=(q,p)=>p.map(([i,j])=>mul(sub(q[i],q[j]),sub(q[i],q[j]))).reduce(add,Z);
function select(q){let best=null,ms=[];for(const p of all){const c=cost(q,p),s=best===null?-1:cmp(c,best);if(s<0){best=c;ms=[p];}else if(s===0)ms.push(p);}return ms;}
function frame(d){
  const q=scores(d),order=[0,1,2,3,4,5].sort((i,j)=>cmp(q[i],q[j]));
  if(order.some((i,j)=>sign(d[i])===0||(j>0&&cmp(q[order[j-1]],q[i])===0)))return null;
  return order.map(i=>[i,sign(d[i])]);
}
const groupFrame=f=>norm([[f[0][0],f[1][0]],[f[2][0],f[3][0]],[f[4][0],f[5][0]]]);
const names=ms=>ms.map(norm).sort().join(';');
const labels=(mask,f)=>{const b=f.map(([i,s])=>Number(((mask>>i)&1)===(s>0?1:0)));return [b[0]+2*b[1],b[2]+2*b[3],b[4]+2*b[5]];};
// Enumerate complete automorphism group of the 12-vertex adjacency graph.
const autos=[];function search(p,used){if(p.length===12){autos.push(p.slice());return;}const i=p.length;for(const j of ids){if(used.has(j))continue;if(!p.every((k,l)=>adj[i][l]===adj[j][k]))continue;p.push(j);used.add(j);search(p,used);used.delete(j);p.pop();}}search([],new Set());
assert.equal(autos.length,120);
for(const p of autos)for(let i=0;i<12;i++)for(let j=0;j<12;j++)assert.equal(key(dot(vs[i],vs[j])),key(dot(vs[p[i]],vs[p[j]])));
const transforms=autos.map(p=>axes.map((_,i)=>[Math.floor(p[2*i]/2),p[2*i]%2===0?1:-1]));
for(const t of transforms)assert.equal(new Set(t.map(x=>x[0])).size,6);
function move(d,t){const out=Array(6);t.forEach(([j,s],i)=>{out[j]=s===1?d[i]:neg(d[i]);});return out;}
function moveMask(m,t){let out=0;t.forEach(([j,s],i)=>{const b=((m>>i)&1)^(s===1?0:1);out|=b<<j;});return out;}
function movedMatching(p,t){return p.map(pair=>pair.map(i=>t[i][0]));}
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
let dirs=0,unique=0,generic=0,covariance=0,frameCovariance=0,reverseSame=0;
const hist={},special={};let sample=null;
for(let x=-4;x<=4;x++)for(let y=-4;y<=4;y++)for(let z=-4;z<=4;z++){
  if(gcd(gcd(x,y),z)!==1)continue;
  // One representative per unoriented primitive integer direction.
  if((x||y||z)<0)continue;
  const d=projections([[x,0],[y,0],[z,0]]),q=scores(d),ms=select(q),f=frame(d);
  dirs++;hist[ms.length]=(hist[ms.length]||0)+1;
  if(ms.length===1)unique++;
  if(f){generic++;assert.equal(ms.length,1);assert.equal(groupFrame(f),norm(ms[0]));if(!sample)sample={n:[x,y,z],d,f};}
  if(names(select(scores(d.map(neg))))===names(ms))reverseSame++;
  for(const t of transforms){
    const moved=move(d,t),ms2=select(scores(moved));assert.equal(names(ms2),names(ms.map(p=>movedMatching(p,t))));covariance++;
    if(f){const f2=frame(moved),expected=f.map(([i,s])=>[t[i][0],s*t[i][1]]);assert.equal(key(f2),key(expected));frameCovariance++;}
  }
}
assert(sample);let labelChecks=0;
for(const t of transforms){const f2=frame(move(sample.d,t));for(let m=0;m<64;m++){assert.equal(key(labels(m,sample.f)),key(labels(moveMask(m,t),f2)));labelChecks++;}}
const sampleLabels=Array.from({length:64},(_,m)=>labels(m,sample.f));
assert.equal(new Set(sampleLabels.map(key)).size,64);
const edge=vs.findIndex((_,i)=>adj[0][i]);
let third=vs.findIndex((_,i)=>adj[0][i]&&adj[edge][i]);assert(third>=0);
for(const [name,n] of [['vertexAxis',vs[0]],['edgeMidpoint',vadd(vs[0],vs[edge])],['faceNormal',vadd(vadd(vs[0],vs[edge]),vs[third])]]){
  const d=projections(n);special[name]={minimizingMatchings:select(scores(d)).length,uniqueOrderedOrientedFrame:!!frame(d)};
}
assert.equal(special.vertexAxis.minimizingMatchings,15);
// A second observer can select a different direction without changing the shared state set.
const words=Array.from({length:64},(_,i)=>[i&3,(i>>2)&3,(i>>4)&3]);
// EGO view: integer 4x4x4 cube samples, viewed along body diagonal.
// Coordinates (a-b,b-c) are an invertible planar coordinate chart on the quotient.
const quotient=new Map();for(const [a,b,c] of words){const k=key([a-b,b-c]);quotient.set(k,(quotient.get(k)||0)+1);}
const p2=[...quotient.keys()].map(JSON.parse).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
const cross2=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
function half(a){const h=[];for(const p of a){while(h.length>=2&&cross2(h.at(-2),h.at(-1),p)<=0)h.pop();h.push(p);}return h;}
const hex=half(p2).slice(0,-1).concat(half(p2.slice().reverse()).slice(0,-1));
const mult={};for(const n of quotient.values())mult[n]=(mult[n]||0)+1;
assert.equal(quotient.size,37);assert.equal(hex.length,6);assert.equal(key(mult),key({1:18,2:12,3:6,4:1}));
// SOURCE candidate: three rounds of full-volume stellar subdivision of a
// tetrahedron by its interior centroid. Barycentric coordinates use scale 64.
const original=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?64:0));
const sum=cell=>cell[0].map((_,j)=>cell.reduce((s,v)=>s+v[j],0));
const centroid=cell=>sum(cell).map(n=>{assert.equal(n%4,0);return n/4;});
const diff=(a,b)=>a.slice(0,3).map((x,i)=>x-b[i]);
const det=(a,b,c)=>a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);
const vol=cell=>Math.abs(det(diff(cell[1],cell[0]),diff(cell[2],cell[0]),diff(cell[3],cell[0])));
let cells=[{word:[],v:original}];const levels=[{depth:0,cells:1,vertices:4,volumeUnits:vol(original)}];
for(let depth=1;depth<=3;depth++){
  cells=cells.flatMap(({word,v})=>{const center=centroid(v);return v.map((_,i)=>{const child=v.map((x,j)=>i===j?center:x);assert.equal(vol(child)*4,vol(v));return {word:[...word,i],v:child};});});
  const vertices=new Set(cells.flatMap(c=>c.v.map(key)));
  const total=cells.reduce((s,c)=>s+vol(c.v),0);assert.equal(total,vol(original));
  levels.push({depth,cells:cells.length,vertices:vertices.size,volumeUnits:total});
}
assert.equal(cells.length,64);assert.equal(levels[3].vertices,25);
const centers=new Set(cells.map(c=>key(sum(c.v))));assert.equal(centers.size,64);
assert.equal(new Set(cells.map(c=>key(c.word))).size,64);
const faces=new Map();for(let k=0;k<cells.length;k++)for(let i=0;i<4;i++){const f=cells[k].v.filter((_,j)=>j!==i).map(key).sort().join('|');if(!faces.has(f))faces.set(f,[]);faces.get(f).push(k);}
const graph=Array.from({length:64},()=>new Set());let interior=0,boundary=0;
for(const owners of faces.values()){assert(owners.length===1||owners.length===2);if(owners.length===1)boundary++;else{interior++;const [i,j]=owners;graph[i].add(j);graph[j].add(i);}}
assert.equal(boundary,4);assert.equal(interior,126);
const degreeHist={};let triangles=0;for(let i=0;i<64;i++){const n=graph[i].size;degreeHist[n]=(degreeHist[n]||0)+1;for(const j of graph[i])if(j>i)for(const k of graph[j])if(k>j&&graph[i].has(k))triangles++;}
const visited=new Set([0]),queue=[0];while(queue.length){const i=queue.shift();for(const j of graph[i])if(!visited.has(j)){visited.add(j);queue.push(j);}}
assert.equal(visited.size,64);
assert.equal(key(degreeHist),key({3:4,4:60}));
assert.equal(triangles,64);
// Distinct label renderings are not a graph equivalence with Q6.
const result={id:"SD-001B",arithmetic:"exact bounded integer and Z[phi] arithmetic",standing:{primitiveUnorientedDirections:dirs,uniqueMatching:unique,uniqueOrderedOrientedFrame:generic,minimizerMultiplicity:hist,allDirectionsSameMatchingUnderReversal:reverseSame,icosahedralGraphAutomorphisms:autos.length,matchingCovarianceChecks:covariance,orderedFrameCovarianceChecks:frameCovariance,labelCovarianceChecks:labelChecks,sample:{direction:sample.n,frame:sample.f},special},ego:{sharedLabels:64,distinctProjectedPositions:quotient.size,hullVertices:hex,preimageMultiplicity:mult},source:{levels,distinctCellCenters:centers.size,externalFaces:boundary,internalFaces:interior,faceAdjacencyDegreeHistogram:degreeHist,faceAdjacencyTriangles:triangles,connected:visited.size===64,cellContactGraphEdges:interior,volumePreserved:true},comparison:{Q6:{vertices:64,edges:192,degree:6,triangles:0},faceAdjacencyIsQ6:false},scope:"Candidate observer-dependent rendering and full-volume cell subdivision; Blueprint node/valve type and incidence not established."};
console.log(JSON.stringify(result,null,2));
