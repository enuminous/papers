function runExperiment(){
 let checks=0;const ok=(v,msg)=>{if(!v)throw Error("FAIL: "+msg);checks++};
 const bitArray=(x,n)=>Array.from({length:n},(_,i)=>(x>>>i)&1);
 const toInt=a=>a.reduce((x,b,i)=>x+(b<<i),0);
 const forward=x=>x.map((v,i)=>v^(i>=2?(x[i-1]&x[i-2]):0));
 const inverse=b=>{const x=[];let gates=0;for(let i=0;i<b.length;i++){if(i<2)x.push(b[i]);else{x.push(b[i]^(x[i-1]&x[i-2]));gates+=2;}}return {x,gates};};
 const eq=(x,y)=>x.length===y.length&&x.every((b,i)=>b===y[i]);
 const encode=b=>{
  const n=b.length,cs=[],v=i=>n-i; // reverse variable naming; clause order is also reversed.
  for(let i=0;i<Math.min(2,n);i++)cs.push([b[i]?v(i):-v(i)]);
  for(let i=2;i<n;i++)for(let p=0;p<2;p++)for(let q=0;q<2;q++){
   const wrong=1^(b[i]^(p&q));
   cs.push([p?-v(i-1):v(i-1),q?-v(i-2):v(i-2),wrong?-v(i):v(i)]);
  }
  return cs.reverse();
 };
 function unitPropagate(clauses,n){
  // No target vector, hidden solution, constraint order or chart inverse supplied to this solver.
  const vals=new Int8Array(n+1);vals.fill(-1);
  const incident=Array.from({length:n+1},()=>[]),queue=[];
  let indexLiterals=0,visits=0,inspections=0,assignments=0;
  function assign(lit){const i=Math.abs(lit),v=lit>0?1:0;if(vals[i]!==-1){if(vals[i]!==v)throw Error("conflict");return;}vals[i]=v;queue.push(i);assignments++;}
  clauses.forEach((c,k)=>{for(const lit of c){incident[Math.abs(lit)].push(k);indexLiterals++;}if(c.length===1)assign(c[0]);});
  for(let head=0;head<queue.length;head++){
   for(const k of incident[queue[head]]){
    visits++;let remaining=0,last=0,sat=false;
    for(const lit of clauses[k]){inspections++;const val=vals[Math.abs(lit)];if(val===-1){remaining++;last=lit;}else if(val===(lit>0?1:0)){sat=true;break;}}
    if(sat)continue;if(remaining===0)throw Error("empty clause");if(remaining===1)assign(last);
   }
  }
  if(assignments!==n)throw Error("incomplete unit propagation");
  const x=Array.from({length:n},(_,i)=>vals[n-i]);
  return {x,indexLiterals,visits,inspections,assignments};
 }
 function satisfiesCNF(cs,x){const n=x.length;return cs.every(c=>c.some(l=>x[n-Math.abs(l)]===(l>0?1:0)));}
 function forwardInt(x,mask){return (x^((x<<1)&(x<<2)))&mask;}
 function inverseInt(b,n){let x=0;for(let i=0;i<n;i++){const v=((b>>>i)&1)^(i>=2?((x>>>(i-1))&(x>>>(i-2))&1):0);x|=v<<i;}return x;}
 function search(N,ask,chart){
  let calls=0;for(let i=0;i<N-1;i++){const x=chart(i);calls++;if(ask(x))return {x,calls};}
  return {x:chart(N-1),calls};
 }
 function reverseBits(x,n){let y=0;for(let i=0;i<n;i++)y=(y<<1)|((x>>>i)&1);return y;}
 const exhaustive=[];let totalTargets=0,oracleCalls=0,cnfAssignments=0,allValuations=0;
 for(const n of [3,4,5,6,7,8,9,10]){
  const N=2**n,mask=N-1;
  const stats={n,N,targets:N,cnfClauses:4*n-6,oracle:{sum:0,worst:0},reverse:{sum:0,worst:0},nonlinearChart:{sum:0,worst:0},maxPropagationInspections:0,maxIndexLiterals:0,residualQueries:n,inverseGates:2*(n-2),cnfValuationsChecked:n<=8?N*N:0};
  // Verify public chart bijectivity, including the nonlinear chart.
  const images=new Set();for(let x=0;x<N;x++){const b=forwardInt(x,mask);images.add(b);ok(inverseInt(b,n)===x,"inverse integer chart");ok(toInt(forward(bitArray(x,n)))===b,"packed/array parity");}ok(images.size===N,"bijection");
  for(let target=0;target<N;target++){
   const b=bitArray(target,n),inv=inverse(b),x=toInt(inv.x),cs=encode(b);
   ok(forwardInt(x,mask)===target,"direct inverse witness");ok(inv.gates===2*(n-2),"gate count");ok(cs.length===stats.cnfClauses,"clause count");
   const ask=y=>forwardInt(y,mask)===target; // exact one-bit yes/no interface.
   for(const [k,chart] of [["oracle",i=>i],["reverse",i=>reverseBits(i,n)],["nonlinearChart",i=>inverseInt(i,n)]]){
    const result=search(N,ask,chart);ok(result.x===x,"exact search "+k);
    stats[k].sum+=result.calls;stats[k].worst=Math.max(stats[k].worst,result.calls);oracleCalls+=result.calls;
   }
   // One coordinate of the residual at public x=0 is exactly b_i.
   let residualReads=0;const residualAtZero=i=>{residualReads++;return forwardInt(0,mask)>>>i&1 ^ ((target>>>i)&1);};
   const recovered=Array.from({length:n},(_,i)=>residualAtZero(i));
   ok(eq(recovered,b)&&residualReads===n,"charged coordinate acquisition");
   ok(eq(inverse(recovered).x,inv.x),"residual recovery");
   const up=unitPropagate(cs,n);ok(eq(up.x,inv.x)&&satisfiesCNF(cs,up.x),"CNF independent solver");
   ok(up.assignments===n&&up.indexLiterals===12*n-22,"explicit input accounting");
   ok(up.inspections<=9*cs.length,"bounded clause visits");
   stats.maxPropagationInspections=Math.max(stats.maxPropagationInspections,up.inspections);stats.maxIndexLiterals=Math.max(stats.maxIndexLiterals,up.indexLiterals);cnfAssignments+=up.assignments;
   if(n<=8)for(let candidate=0;candidate<N;candidate++){ok(satisfiesCNF(cs,bitArray(candidate,n))===ask(candidate),"CNF iff oracle");allValuations++;}
   totalTargets++;
  }
  const expected=(N-1)*(N+2)/2;
  for(const k of ["oracle","reverse","nonlinearChart"]){ok(stats[k].worst===N-1&&stats[k].sum===expected,"exact query distribution");stats[k].mean=stats[k].sum/N;}
  exhaustive.push(stats);
 }
 const scalable=[];let seed=0x4f52494f;
 const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31;};
 for(const n of [16,32,64,128,256,512,1024,2048,4096]){
  const row={n,targets:12,cnfClauses:4*n-6,inverseGates:2*(n-2),inputBits:n,outputBits:n,coordinateQueries:n,oracleWorstCaseFormula:"2^"+n+"-1",maxIndexLiterals:0,maxPropagationInspections:0};
  for(let k=0;k<12;k++){
   const b=Array.from({length:n},(_,i)=>k===0?0:k===1?1:k===2?i%2:k===3?1-i%2:rng());
   const inv=inverse(b),cs=encode(b),up=unitPropagate(cs,n);
   ok(eq(forward(inv.x),b),"large inverse");
   ok(eq(up.x,inv.x)&&satisfiesCNF(cs,up.x),"large CNF witness");
   ok(up.assignments===n&&up.indexLiterals===12*n-22&&up.inspections<=9*cs.length,"large cost bound");
   row.maxIndexLiterals=Math.max(row.maxIndexLiterals,up.indexLiterals);row.maxPropagationInspections=Math.max(row.maxPropagationInspections,up.inspections);
  }
  scalable.push(row);
 }
 return {experiment:"ORION-MMP-003",method:"deterministic exhaustive small instances; fixed-seed large cases",checks,failures:0,exhaustiveTargets:totalTargets,membershipOracleCalls:oracleCalls,exhaustiveCNFValuations:allValuations,smallCNFAssignments:cnfAssignments,largeTargets:scalable.length*12,exhaustive,scalable,verdict:{restrictedMembershipQueryLowerBound:"PASS (analytic plus exhaustive checks)",chartIndependence:"PASS for public bijections; exhaustive identity/reversal/nonlinear examples",hardnessAfterExplicitAccess:"FAIL (linear-size exact inverse and unit propagation)",p_vs_np:"UNRESOLVED"}};
}
console.log(JSON.stringify(runExperiment(),null,2));
