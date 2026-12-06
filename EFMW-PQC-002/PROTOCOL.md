# EFMW-PQC-002 — Cryptographic Assurance Under Incomplete Observability

**Design:** exploratory synthetic follow-up to EFMW-PQC-001; written before execution in this session, not externally preregistered. No actual cryptography, signature algorithm, network, production PKI or security attack is tested. The candidate is an EFMW-inspired evidence-state prototype, not an integration of EFMW's existing implementation.

## Hypotheses and controls

H1: under a three-source model, corroborating complete current local dependency manifests can reduce false authorization due to a single faulty inventory reporter relative to a single-source baseline. When at least two of three sources provide truthful current records for every truly reachable dependency, the quorum rule must exactly match the complete-graph oracle. Test this both in designated strata and finite enumeration.

H2: the candidate's recursive evidence-state mechanism offers additional decision-quality advantage over an independently implemented conventional quorum + reverse-reachability policy using identical observations and local requirements. Criterion: fewer false authorizations with no more false rejections than the equivalent conventional arm, with disagreements investigated. If equivalent, the distinct advantage is not established. No post-result retuning.

H3: under missing, correlated, or dishonest evidence outside H1's bound, independent provenance cannot be assumed merely because records have different authenticated identities. Quantify failures and availability trade-offs. Include a strict unanimity comparator. No unconditional completeness or security claim.

## Model

Seed 20261206. 10 strata x 1,000 systems, five checkpoints each. Root 0 is the operation, graph is a 12–28 vertex forward-edge DAG with all vertices truly reachable initially. Edges identify dependencies, not counts. Each system has a chosen nonroot target. Except clean cases, the target is truly invalid at checkpoints 1–3 with probability 0.7, otherwise remains valid (benign cases). At checkpoint 4, it is valid again. Authoritative epoch = 0 at t=0, 1 at t=1,2,3, 2 at t=4, known to all arms. This assumes trusted epoch knowledge, a substantive external prerequisite. Each of three identified sources reports for each vertex an authenticated-in-the-model tuple (epoch, exact outgoing dependency identities, local policy validity), or no record. Authenticity is a simulated trusted source slot, not implemented cryptographic authentication. An authenticated record may still lie. All arms receive identical reports. The complete graph and actual statuses are unavailable to policies; they define the oracle. One source is designated primary before execution.

Strata (faults active at t=1–3 unless specified):

1. clean: all current truthful, target always valid.
2. revocation_recovery: all current truthful, normal target invalidation and recovery when applicable.
3. one_hidden_omission: primary removes all incoming edges to target from its manifests (a hidden dependency); other two accurate.
4. one_false_status: primary reports target validity inverted; other two accurate.
5. one_source_outage: primary absent; other two accurate.
6. stale_replay: primary supplies t=0 records at t=1,2, second source also supplies t=0 records at t=1; at recovery t=4 primary supplies t=3 records. No current report forged.
7. conflict_and_outage: primary omits target, second absent, third current truthful. No quorum where claims diverge.
8. two_correlated_omissions: primary and second omit target identically; third truthful.
9. common_blind_spot: all three omit target identically; authenticated identities share an incorrect view.
10. coverage_gap: primary and second provide no record at target, leaving only one truthful current record there.

## Arms

- A: conventional primary-only dependency graph, no epoch check, missing records fail closed. No corroboration.
- B: conventional primary-only graph with authoritative epoch check and exact supplied identities; missing/stale record fails closed.
- C: EFMW-inspired recursive evidence-state policy. At each observed reachable node, verify current records from distinct authorized slots. A two-of-three identical current payload quorum establishes a *model-relative* local record; no quorum -> UNRESOLVED (hold). Quorum local invalidity -> CONTRADICTED (deny). Recursively inspect verified dependency IDs; any reachable contradiction takes precedence over unresolved, then VERIFIED/allow only if the entire resulting closure is locally valid. Record disagreements even when a quorum exists. No unresolved node is treated as a known leaf for authorization. A quorum is not proof of truth outside the assumed fault model.
- D: conventional equivalent quorum policy; independently compute local consensus by enumerating matching source pairs (not C's counting function) and propagate invalid/unresolved nodes to predecessors using reverse adjacency worklists. Identical current evidence, threshold and deny/hold precedence.
- E: strict unanimous current agreement across three sources, conventional graph policy; any missing/stale/disagreement -> hold at that node. Same input, no weaker evidence rules. Not an equivalent baseline, an alternative risk/availability policy.

## Evaluation

Report false authorization among truly ineligible decisions, false rejection/withholding among truly eligible decisions (hold and deny separately), coverage of exact authorization in the single-fault strata, recovery at t=4, per-stratum paired comparisons, and number of C/D disposition mismatches. Report C unresolved/contradicted/verified disposition counts, and cases where quorum disagrees with a dissenting current record. Report mean evaluation time only as descriptive local prototype timing (no performance claim). Five checkpoints within one system are correlated; no inferential claims about the internet or other distributions. Aggregate rates depend on the artificial stratum weights. Use conditional denominators, disclose empty denominators. Count true invalid states via oracle irrespective of what reports are visible.

Finite verification: exhaust local vote combinations on a small payload alphabet with absent/stale records; check the two-truthful-record condition and C/D local equivalence. Enumerate 4-node forward-edge DAGs and validity assignments, with one local faulty source independently chosen per node (deterministic mixtures of wrong/missing/stale payloads) and test oracle agreement and C/D equivalence. Construct counterexamples for two matching false sources and indistinguishable observations. These checks are finite, not Lean proofs. Include the conditional graph theorem and explicit counterexample; do not claim novelty of quorum consensus.
