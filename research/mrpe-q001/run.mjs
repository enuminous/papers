function experiment(){
 "use strict";
 const seed=20261203, sizes=[4,6,8,10,12], families=["triangular","planted3sat","random3sat","contradiction"], instancesPerCell=4, shots=8, saSweeps=48, oscSteps=128, oscDt=.08, qaTime=6.4, qaCoarse=64, qaFine=128, qaTolerance=.01;
 let assertions=0;
 const ok=(v,msg)=>{if(!v)throw Error("FAIL: "+msg);assertions++};
 const round=x=>Math.round(x*1e9)/1e9;
 const rng=(s)=>{let t=s>>>0;return ()=>{t=(t+0x6D2B79F5)>>>0;let a=Math.imul(t^(t>>>15),t|1);a^=a+Math.imul(a^(a>>>7),a|61);return ((a^(a>>>14))>>>0)/4294967296;}};
 const stream=(n,f,i,k)=>rng((seed^Math.imul(n,0x9e3779b1)^Math.imul(f+1,0x85ebca6b)^Math.imul(i+1,0xc2b2ae35)^Math.imul(k+1,0x27d4eb2f))>>>0);
 const bits=(v,n)=>Array.from({length:n},(_,i)=>(v>>>i)&1);
 const pack=x=>x.reduce((s,v,i)=>s+(v<<i),0);
 const satLit=(l,x)=>((x[Math.abs(l)-1]===1)===(l>0));
 const unsat=(cs,x)=>cs.reduce((s,c)=>s+(c.every(l=>!satLit(l,x))?1:0),0);
 function shuffled(a,r){for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
 function makeInstance(n,f,i){
  const r=stream(n,f,i,0), hidden=Array.from({length:n},()=>r()<.5?0:1), cs=[];
  let b=null;
  if(f===0){
   b=hidden;
   for(let j=0;j<2;j++)cs.push([b[j]?j+1:-(j+1)]);
   for(let j=2;j<n;j++)for(let p=0;p<2;p++)for(let q=0;q<2;q++){const wrong=1^(b[j]^(p&q));cs.push([p?-j:j,q?-(j-1):j-1,wrong?-(j+1):j+1]);}
  }else{
   const m=Math.round(4.3*n);
   for(let j=0;j<m;j++){
    const vs=[];while(vs.length<3){const v=1+Math.floor(r()*n);if(!vs.includes(v))vs.push(v);}
    const c=vs.map(v=>r()<.5?v:-v);
    if(f===1&&c.every(l=>!satLit(l,hidden)))c[0]=-c[0];
    cs.push(c);
   }
   if(f===3)cs.push([1],[-1]);
  }
  // Rename and reorder; methods receive only the resulting clause list except the explicitly labelled structural inverse.
  const permutation=shuffled(Array.from({length:n},(_,j)=>j+1),r);
  const clauses=shuffled(cs.map(c=>shuffled(c.map(l=>Math.sign(l)*permutation[Math.abs(l)-1]),r)),r);
  return {id:families[f]+"-n"+n+"-"+i,n,f,i,clauses,b,permutation};
 }
 function exactDPLL(cs,n){
  let inspections=0,nodes=0,decisions=0,units=0;
  function rec(a){
   nodes++;
   for(;;){
    let changed=false,all=true;
    for(const c of cs){
     let sat=false,missing=0,last=0;
     for(const l of c){inspections++;const k=Math.abs(l)-1,v=a[k];if(v===-1){missing++;last=l;}else if((v===1)===(l>0)){sat=true;break;}}
     if(sat)continue;all=false;if(missing===0)return null;
     if(missing===1){a[Math.abs(last)-1]=last>0?1:0;units++;changed=true;}
    }
    if(all)return Array.from(a,x=>x<0?0:x);
    if(!changed)break;
   }
   const v=a.indexOf(-1);if(v<0)return null;decisions++;
   for(const x of [0,1]){const b=a.slice();b[v]=x;const result=rec(b);if(result!==null)return result;}
   return null;
  }
  const a=new Int8Array(n);a.fill(-1);const witness=rec(a);
  return {sat:witness!==null,witness,nodes,decisions,units,inspections};
 }
 function truth(cs,n){
  const N=2**n,E=new Uint16Array(N);let M=0,first=-1,min=65535;
  for(let k=0;k<N;k++){const e=unsat(cs,bits(k,n));E[k]=e;if(e<min)min=e;if(e===0){M++;if(first<0)first=k;}}
  return {N,E,M,first,min,literalUpperBound:N*cs.reduce((s,c)=>s+c.length,0)};
 }
 // Exact integer QUBO: use one auxiliary z per 3-clause, z=u*v.
 // P=uv-2uz-2vz+3z is nonnegative; 2P+z*w minimizes to u*v*w.
 function buildQUBO(cs,n){
  let d=n,constant=0;const lin=Array(n).fill(0),pair=new Map(),aux=[];
  const addLin=(i,v)=>{lin[i]+=v;};
  const addPair=(i,j,v)=>{if(i===j){addLin(i,v);return;}if(i>j)[i,j]=[j,i];const key=i+","+j;pair.set(key,(pair.get(key)||0)+v);};
  // unsatisfied literal as affine function c+a*x.
  const lit=l=>({i:Math.abs(l)-1,c:l>0?1:0,a:l>0?-1:1});
  const add=(u,w)=>{constant+=w*u.c;addLin(u.i,w*u.a);};
  const prod=(u,v,w)=>{constant+=w*u.c*v.c;addLin(u.i,w*u.a*v.c);addLin(v.i,w*v.a*u.c);addPair(u.i,v.i,w*u.a*v.a);};
  for(const clause of cs){
   const u=lit(clause[0]);
   if(clause.length===1){add(u,1);continue;}
   const v=lit(clause[1]);
   if(clause.length===2){prod(u,v,1);continue;}
   const w=lit(clause[2]),z={i:d++,c:0,a:1};lin.push(0);
   aux.push({i:z.i,u,v});prod(u,v,2);prod(u,z,-4);prod(v,z,-4);add(z,6);prod(z,w,1);
  }
  const edges=[...pair.entries()].filter(([,v])=>v!==0).map(([k,v])=>[...k.split(",").map(Number),v]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  const adj=Array.from({length:d},()=>[]);for(const [i,j,v] of edges){adj[i].push([j,v]);adj[j].push([i,v]);}
  const evalQ=x=>constant+lin.reduce((s,v,i)=>s+v*x[i],0)+edges.reduce((s,[i,j,v])=>s+v*x[i]*x[j],0);
  const local=(x,i)=>lin[i]+adj[i].reduce((s,[j,v])=>s+v*x[j],0);
  const extend=x=>{const a=x.slice();for(const z of aux)a.push((z.u.c+z.u.a*x[z.u.i])*(z.v.c+z.v.a*x[z.v.i]));return a;};
  const h=lin.map(v=>v/2),J=edges.map(([i,j,v])=>[i,j,v/4]);let offset=constant+lin.reduce((s,v)=>s+v/2,0);
  for(const [i,j,v] of J){h[i]+=v;h[j]+=v;offset+=v;}
  const ising=x=>offset+h.reduce((s,v,i)=>s+v*(2*x[i]-1),0)+J.reduce((s,[i,j,v])=>s+v*(2*x[i]-1)*(2*x[j]-1),0);
  const isingAdj=Array.from({length:d},()=>[]);for(const [i,j,v] of J){isingAdj[i].push([j,v]);isingAdj[j].push([i,v]);}
  const scale=Math.max(1,...lin.map((v,i)=>Math.abs(v)+adj[i].reduce((s,[,w])=>s+Math.abs(w),0)));
  const phaseScale=Math.max(1,...h.map((v,i)=>Math.abs(v)+isingAdj[i].reduce((s,[,w])=>s+Math.abs(w),0)));
  const coefs=[...lin.filter(v=>v!==0),...edges.map(e=>e[2])].map(Math.abs);
  return {n,d,constant,lin,edges,adj,aux,evalQ,local,extend,ising,h,J,offset,isingAdj,scale,phaseScale,summary:{logicalBits:d,auxiliaries:aux.length,quadraticTerms:edges.length,nonzeroLinear:lin.filter(v=>v!==0).length,maxAbsQUBOCoefficient:Math.max(0,...coefs),minAbsNonzeroQUBOCoefficient:coefs.length?Math.min(...coefs):0,maxLocalDeltaBound:scale,maxIsingLocalFieldBound:phaseScale}};
 }
 function sampleProb(re,im,r){
  let u=r(),last=re.length-1;for(let k=0;k<re.length;k++){u-=re[k]*re[k]+(im?im[k]*im[k]:0);if(u<=0)return k;}return last;
 }
 // Reversible logical construction count, not transpiled physical gates.
 function oracleCost(cs,n){
  const m=cs.length,positives=cs.flat().filter(x=>x>0).length;
  const cnot=2*cs.filter(c=>c.length===1).length;
  const toffoli=2*cs.reduce((s,c)=>s+(c.length===2?1:c.length===3?3:0),0)+2*Math.max(0,m-1);
  return {dataQubits:n,clauseFlags:m,conjunctionScratch:Math.max(0,m-1),clauseScratch:1,oracleLogicalQubits:n+m+Math.max(m-1,n-1,1)+1,phaseOracle:{CNOT:cnot,Toffoli:toffoli,X:4*positives+2*m,Z:1},diffusion:{H:2*n,X:2*n,Toffoli:2*Math.max(0,n-1),Z:1}};
 }
 function grover(inst,T){
  const {N,E,M}=T,n=inst.n,L=Math.ceil(Math.sqrt(N)),scheduleRng=stream(n,inst.f,inst.i,1),measureRng=stream(n,inst.f,inst.i,2),randomRng=stream(n,inst.f,inst.i,3);
  const schedule=Array.from({length:shots},()=>Math.floor(scheduleRng()*L)), maxR=Math.max(...schedule);
  const a=new Float64Array(N);a.fill(1/Math.sqrt(N));
  let maxFormulaError=0,maxNormError=0;const records=Array(shots);
  const theta=Math.asin(Math.sqrt(M/N));let vectorPasses=0;
  for(let j=0;j<=maxR;j++){
   let norm=0,prob=0;for(let k=0;k<N;k++){const p=a[k]*a[k];norm+=p;if(E[k]===0)prob+=p;}vectorPasses++;
   maxNormError=Math.max(maxNormError,Math.abs(norm-1));maxFormulaError=Math.max(maxFormulaError,Math.abs(prob-Math.sin((2*j+1)*theta)**2));
   for(let k=0;k<shots;k++)if(schedule[k]===j){
    const candidate=sampleProb(a,null,measureRng),success=unsat(inst.clauses,bits(candidate,n))===0;
    let randomHit=false;for(let q=0;q<j+1;q++)if(unsat(inst.clauses,bits(Math.floor(randomRng()*N),n))===0)randomHit=true;
    records[k]={iterations:j,probability:round(prob),candidate,verified:success,matchedRandomQueries:j+1,matchedRandomVerified:randomHit};
   }
   if(j===maxR)break;
   let sum=0;for(let k=0;k<N;k++){if(E[k]===0)a[k]=-a[k];sum+=a[k];}const twice=2*sum/N;
   for(let k=0;k<N;k++)a[k]=twice-a[k];vectorPasses+=2;
  }
  ok(maxFormulaError<1e-8&&maxNormError<1e-8,"Grover amplitude formula and normalization "+inst.id);
  const q=schedule.reduce((s,j)=>s+j,0);
  return {shots,unknownCountScheduleUpperExclusive:L,schedule,markedCountNotUsedForSchedule:true,verified:records.filter(x=>x.verified).length,matchedRandomVerified:records.filter(x=>x.matchedRandomVerified).length,idealExpectedHits:round(records.reduce((s,x)=>s+x.probability,0)),matchedRandomExpectedHits:round(schedule.reduce((s,j)=>s+1-(1-M/N)**(j+1),0)),phaseQueries:q,readoutChecks:shots,matchedRandomQueries:q+shots,readoutBits:n*shots,uniformPreparationHadamards:n*shots,maxFormulaError:round(maxFormulaError),maxNormError:round(maxNormError),simulatorTruthTableStates:N,simulatorFullVectorPasses:vectorPasses,simulatorStateBytes:8*N,oracleCost:oracleCost(inst.clauses,n),records};
 }
 function annealSim(inst,T,steps){
  const {N,E}=T,n=inst.n,dt=qaTime/steps,re=new Float64Array(N),im=new Float64Array(N);re.fill(1/Math.sqrt(N));
  let rotations=0,diagonalUpdates=0;
  function diagonal(a){
   for(let k=0;k<N;k++){const phase=-a*E[k],c=Math.cos(phase),s=Math.sin(phase),r=re[k],v=im[k];re[k]=c*r-s*v;im[k]=s*r+c*v;}diagonalUpdates+=N;
  }
  for(let step=0;step<steps;step++){
   const s=(step+.5)/steps;diagonal(.5*dt*s);const c=Math.cos(dt*(1-s)),d=Math.sin(dt*(1-s));
   for(let j=0;j<n;j++){const half=1<<j;for(let base=0;base<N;base+=2*half)for(let off=0;off<half;off++){
    const k=base+off,l=k+half,ar=re[k],ai=im[k],br=re[l],bi=im[l];
    re[k]=c*ar-d*bi;im[k]=c*ai+d*br;re[l]=c*br-d*ai;im[l]=c*bi+d*ar;rotations++;
   }}
   diagonal(.5*dt*s);
  }
  let norm=0,success=0,ground=0,expect=0;for(let k=0;k<N;k++){const p=re[k]**2+im[k]**2;norm+=p;if(E[k]===0)success+=p;if(E[k]===T.min)ground+=p;expect+=p*E[k];}
  ok(Math.abs(norm-1)<1e-7,"annealing norm "+inst.id+" "+steps);
  return {re,im,norm,success,ground,expect,rotations,diagonalUpdates};
 }
 function quantumAnnealing(inst,T){
  if(inst.n>10)return null;
  const coarse=annealSim(inst,T,qaCoarse),fine=annealSim(inst,T,qaFine),r=stream(inst.n,inst.f,inst.i,4);
  let hits=0,groundHits=0;const energies=[],candidates=[];
  for(let j=0;j<shots;j++){const k=sampleProb(fine.re,fine.im,r),e=unsat(inst.clauses,bits(k,inst.n));candidates.push(k);energies.push(e);if(e===0)hits++;if(e===T.min)groundHits++;}
  let tv=0;for(let k=0;k<T.N;k++)tv+=Math.abs((coarse.re[k]**2+coarse.im[k]**2)-(fine.re[k]**2+fine.im[k]**2))/2;
  const delta=Math.abs(coarse.success-fine.success),groundDelta=Math.abs(coarse.ground-fine.ground);
  return {shots,verified:hits,groundHits,idealSuccessProbability:round(fine.success),idealGroundProbability:round(fine.ground),expectedUnsatClauses:round(fine.expect),coarseSteps:qaCoarse,fineSteps:qaFine,dimensionlessTime:qaTime,successDelta:round(delta),groundDelta:round(groundDelta),distributionTV:round(tv),tolerance:qaTolerance,successAndGroundConverged:delta<=qaTolerance&&groundDelta<=qaTolerance,fineNormError:round(Math.abs(fine.norm-1)),simulatorPairRotations:coarse.rotations+fine.rotations,simulatorDiagonalUpdates:coarse.diagonalUpdates+fine.diagonalUpdates,simulatorStateBytes:16*T.N,logicalHamiltonian:"3-local clause-cost diagonal; not the physical embedded QUBO Hamiltonian",readoutBits:shots*inst.n,candidates,energies};
 }
 function classicalAnneal(inst,Q){
  const r=stream(inst.n,inst.f,inst.i,5),rows=[];let neighborReads=0,proposals=0,accepts=0;
  for(let j=0;j<shots;j++){
   const x=Array.from({length:Q.d},()=>r()<.5?0:1),steps=saSweeps*Q.d;
   for(let k=0;k<steps;k++){
    const u=k/Math.max(1,steps-1),temp=Q.scale*.75*Math.pow(.02/.75,u),i=Math.floor(r()*Q.d),delta=(1-2*x[i])*Q.local(x,i);
    proposals++;neighborReads+=Q.adj[i].length;if(delta<=0||r()<Math.exp(-delta/temp)){x[i]^=1;accepts++;}
   }
   const decoded=x.slice(0,inst.n),e=unsat(inst.clauses,decoded),q=Q.evalQ(x);
   ok(q>=e,"annealing penalty lower bound");
   rows.push({candidate:pack(decoded),unsat:e,qubo:q,verified:e===0});
  }
  return {shots,verified:rows.filter(x=>x.verified).length,zeroQUBO:rows.filter(x=>x.qubo===0).length,bestUnsat:Math.min(...rows.map(x=>x.unsat)),proposals,accepts,neighborReads,readoutBits:shots*Q.d,rows};
 }
 function oscillatorOnce(inst,Q,r,steps,dt){
  const p=Float64Array.from({length:Q.d},()=>2*Math.PI*r()),next=new Float64Array(Q.d);
  for(let k=0;k<steps;k++){
   const lock=.05+.95*(k+.5)/steps;
   for(let i=0;i<Q.d;i++){
    let drift=Q.h[i]/Q.phaseScale*Math.sin(p[i])-2*lock*Math.sin(2*p[i]);
    for(const [j,w] of Q.isingAdj[i])drift+=w/Q.phaseScale*Math.sin(p[i]-p[j]);
    next[i]=p[i]+dt*drift;
   }
   p.set(next);
  }
  const x=Array.from(p,v=>Math.cos(v)>=0?1:0),decoded=x.slice(0,inst.n),e=unsat(inst.clauses,decoded),q=Q.evalQ(x);
  ok(q>=e&&Array.from(p).every(Number.isFinite),"oscillator readout and penalty lower bound");
  return {candidate:pack(decoded),unsat:e,qubo:q,verified:e===0};
 }
 function oscillator(inst,Q){
  const rows=[];for(let j=0;j<shots;j++)rows.push(oscillatorOnce(inst,Q,stream(inst.n,inst.f,inst.i,20+j),oscSteps,oscDt));
  const fine=oscillatorOnce(inst,Q,stream(inst.n,inst.f,inst.i,20),2*oscSteps,oscDt/2);
  return {shots,verified:rows.filter(x=>x.verified).length,zeroQUBO:rows.filter(x=>x.qubo===0).length,bestUnsat:Math.min(...rows.map(x=>x.unsat)),steps:oscSteps,dt:oscDt,dimensionlessTime:round(oscSteps*oscDt),phaseUpdates:shots*oscSteps*Q.d,interactionEvaluations:shots*oscSteps*2*Q.edges.length,readoutBits:shots*Q.d,refinementExtraPhaseUpdates:2*oscSteps*Q.d,refinementExtraInteractionEvaluations:4*oscSteps*Q.edges.length,refinementFirstReadoutSame:fine.candidate===rows[0].candidate,refinementFirstSuccessSame:fine.verified===rows[0].verified,refinementFirstFine:fine,rows};
 }
 const rows=[];let truthStates=0,encodingChecks=0,auxFlipChecks=0,oraclePhaseChecks=0;
 for(const n of sizes)for(let f=0;f<families.length;f++)for(let i=0;i<instancesPerCell;i++){
  const inst=makeInstance(n,f,i),cs=inst.clauses,T=truth(cs,n),Q=buildQUBO(cs,n);
  truthStates+=T.N;
  ok(Q.edges.every(([a,b])=>a<n||b<n),"no coupling between auxiliary bits");
  for(let k=0;k<T.N;k++){
   const x=bits(k,n),z=Q.extend(x),e=T.E[k];
   ok(Q.evalQ(z)===e&&Q.ising(z)===e,"canonical QUBO and Ising exact "+inst.id);encodingChecks++;
   for(const a of Q.aux){ok((1-2*z[a.i])*Q.local(z,a.i)>0,"strict penalty for wrong auxiliary");auxFlipChecks++;}
   const flags=cs.map(c=>c.every(l=>!satLit(l,x))?1:0);ok((flags.every(v=>v===0))===(e===0),"phase predicate correct");oraclePhaseChecks++;
  }
  const exact=exactDPLL(cs,n);ok(exact.sat===(T.M>0)&&(!exact.sat||unsat(cs,exact.witness)===0),"DPLL versus exhaustive truth "+inst.id);
  let inverse=null;
  if(f===0){
   const x=[];for(let k=0;k<n;k++)x.push(inst.b[k]^(k>=2?x[k-1]&x[k-2]:0));const renamed=Array(n);for(let k=0;k<n;k++)renamed[inst.permutation[k]-1]=x[k];
   ok(T.M===1&&unsat(cs,renamed)===0,"triangular inverse unique");inverse={inputBits:n,outputBits:n,booleanGates:2*(n-2),witness:pack(renamed),note:"uses original public structured encoding, including variable permutation"};
  }
  if(f===1)ok(T.M>0,"planted SAT");if(f===3)ok(T.M===0,"contradiction UNSAT");
  const g=grover(inst,T),qa=quantumAnnealing(inst,T),sa=classicalAnneal(inst,Q),o=oscillator(inst,Q);
  ok(T.M>0||[g.verified,g.matchedRandomVerified,qa?.verified||0,sa.verified,o.verified].every(v=>v===0),"no false SAT witness on UNSAT");
  rows.push({id:inst.id,n,family:families[f],clauses:cs.length,literalOccurrences:cs.reduce((s,c)=>s+c.length,0),inputCNF:cs,truth:{satisfyingAssignments:T.M,minUnsatisfied:T.min,states:T.N,literalInspectionUpperBound:T.literalUpperBound},classical:{...exact,structuralInverse:inverse},qubo:Q.summary,grover:g,quantumAnnealing:qa,simulatedAnnealing:sa,oscillator:o});
 }
 function summarize(filter){
  const subset=rows.filter(filter),sat=subset.filter(r=>r.truth.satisfyingAssignments>0),qaSat=sat.filter(r=>r.quantumAnnealing),qaAll=subset.filter(r=>r.quantumAnnealing);
  const sum=(xs,fn)=>xs.reduce((s,x)=>s+fn(x),0);
  const metric=(xs,fn)=>({verified:sum(xs,fn),shots:xs.length*shots,rate:xs.length?round(sum(xs,fn)/(xs.length*shots)):null});
  return {instances:subset.length,satisfiable:sat.length,unsatisfiable:subset.length-sat.length,dpllCorrect:subset.length,grover:metric(sat,x=>x.grover.verified),matchedRandom:metric(sat,x=>x.grover.matchedRandomVerified),quantumAnnealing:metric(qaSat,x=>x.quantumAnnealing.verified),simulatedAnnealing:metric(sat,x=>x.simulatedAnnealing.verified),oscillator:metric(sat,x=>x.oscillator.verified),groverQueries:sum(subset,x=>x.grover.phaseQueries),groverReadoutChecks:sum(subset,x=>x.grover.readoutChecks),dpllLiteralInspections:sum(subset,x=>x.classical.inspections),saProposals:sum(subset,x=>x.simulatedAnnealing.proposals),oscillatorPhaseUpdates:sum(subset,x=>x.oscillator.phaseUpdates),qaCases:qaAll.length,qaConverged:qaAll.filter(x=>x.quantumAnnealing.successAndGroundConverged).length,qaMaxProbabilityDelta:qaAll.length?Math.max(...qaAll.map(x=>x.quantumAnnealing.successDelta)):null,qaMaxGroundDelta:qaAll.length?Math.max(...qaAll.map(x=>x.quantumAnnealing.groundDelta)):null,qaMaxTV:qaAll.length?Math.max(...qaAll.map(x=>x.quantumAnnealing.distributionTV)):null,oscillatorRefinementSame:subset.filter(x=>x.oscillator.refinementFirstReadoutSame).length,oscillatorRefinementSuccessSame:subset.filter(x=>x.oscillator.refinementFirstSuccessSame).length,maxQuboBits:Math.max(...subset.map(x=>x.qubo.logicalBits)),maxQuboTerms:Math.max(...subset.map(x=>x.qubo.quadraticTerms)),maxOracleQubits:Math.max(...subset.map(x=>x.grover.oracleCost.oracleLogicalQubits))};
 }
 return {experiment:"MRPE-Q001",version:"1.0.0",status:"EXECUTED SIMULATION; PHYSICAL HARDWARE NOT RUN",protocol:{seed,sizes,families,instancesPerCell,shots,saSweeps,oscSteps,oscDt,qaTime,qaCoarse,qaFine,qaTolerance,qaMaxN:10},assertions,failures:0,truthStates,encodingChecks,auxFlipChecks,oraclePhaseChecks,total:summarize(()=>true),bySize:sizes.map(n=>({n,...summarize(x=>x.n===n)})),byFamily:families.map(family=>({family,...summarize(x=>x.family===family)})),matchedAllArchitectures:summarize(x=>x.n<=10),rows};
}
console.log(JSON.stringify(experiment(),null,2));
