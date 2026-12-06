# EFMW-PQC-002 — Cryptographic Assurance Under Incomplete Observability

**Date:** December 6, 2026  
**Research program:** Monolithic LLC / EFMW  
**Status:** Executed, exploratory synthetic study; same-environment replay passed. Not externally replicated or published.  
**Prior work:** [EFMW-PQC-001](https://github.com/enuminous/papers/tree/e16c77cac09287753d00ff6e3ed2f5969865dbb8/EFMW-PQC-001).

## Abstract

In PQC-001, equivalent ordinary graph assurance matched an EFMW-inspired policy and both failed to identify silently omitted dependencies. This follow-up examines current manifest corroboration across three modeled source identities. Ten thousand synthetic dependency systems, five checkpoints, and five matched policy arms produced 250,000 authorization decisions. Of the 50,000 underlying decision situations, 18,789 were truly ineligible and 31,211 eligible. Relative to current single-source assurance, the EFMW-inspired two-of-three quorum reduced false authorizations by 6,231 (59.79% relative) and false rejections by 2,024 (47.28% relative). A conventional quorum/reverse-reachability algorithm agreed on every one of the 50,000 dispositions, defeating the distinct-advantage hypothesis. The candidate matched the oracle in all 37,000 situations satisfying the two-truthful-current-records-per-reachable-node assumption. Both matching dishonest reporters and common-mode blindness defeated the quorum. Strict unanimity rejected the former but not the latter. This is a synthetic evidence-policy study, not verification of an actual PQC primitive, signature scheme or migration.

## 1. Method and control

See the in-session pre-execution specification in `PROTOCOL.md`. The fixed seed (20261206) generates 1,000 systems for each of ten strata. Each system has a rooted DAG of 12–28 vertices and five checkpoints (initial, three fault-window checkpoints, recovery). The complete graph and actual policy validity form the oracle. Records are identified by trusted source slots in the simulation and carry an epoch, exact outgoing dependency IDs, and local validity. All arms receive identical records. Current authoritative epoch is assumed externally known. No cryptographic signatures are implemented; authenticity of a simulated source slot is not proof of its report's truth or independence. The three sources have deliberately specified correlated and uncorrelated faults; this is not an empirical estimate of failure probabilities.

A: primary-only, no freshness check. B: primary-only, current-epoch check. C: EFMW-inspired recursive two-of-three evidence-state policy. D: conventional pair-matching quorum plus reverse reachability, equivalent information and requirements; it does not call C. E: unanimous current evidence policy. C and D prioritize reachable contradiction over unresolved evidence and withhold authorization for either. A hold is counted as a false rejection when the operation is truly eligible. The actual candidate is standalone and not an integration of the existing EFMW codebase.

## 2. Aggregate outcomes

| Arm | False authorizations / 18,789 ineligible | False rejections / 31,211 eligible | Recovery authorized / 6,263 formerly invalid systems | Mean prototype evaluation time (µs) |
|---|---:|---:|---:|---:|
| A | 11,778 (62.69%) | 3,315 (10.62%) | 5,585 (89.17%) | 5.18 |
| B | 10,422 (55.47%) | 4,281 (13.72%) | 5,585 (89.17%) | 5.01 |
| C | 4,191 (22.31%) | 2,257 (7.23%) | 6,263 (100%) | 38.59 |
| D | 4,191 (22.31%) | 2,257 (7.23%) | 6,263 (100%) | 7.59 |
| E | 2,124 (11.30%) | 7,131 (22.85%) | 5,585 (89.17%) | 5.15 |

C versus B: 6,231 unsafe authorizations prevented, none added; 3,044 eligible authorizations rescued, 1,020 eligible authorizations newly withheld, net 2,024 fewer false rejections. The absolute reduction in false authorization rate is 33.16 percentage points. C's model-relative dispositions were 33,145 VERIFIED, 7,000 UNRESOLVED, and 9,855 CONTRADICTED. The term VERIFIED denotes a policy decision within the supplied evidence, not actual verified truth. C and D disagree on zero dispositions. C is approximately five times slower than D in this run; times are descriptive Python prototype measurements, not a controlled production benchmark. No novel decision-quality or performance advantage follows.

### 3. Fault-specific outcomes

False authorizations at truly ineligible checkpoints:

| Stratum | Ineligible checkpoints | B false allow | C false allow | E false allow |
|---|---:|---:|---:|---:|
| Clean | 0 | 0 | 0 | 0 |
| Revocation/recovery | 2,118 | 0 | 0 | 0 |
| One hidden omission | 2,103 | 2,103 | 0 | 0 |
| One false status | 2,148 | 2,148 | 0 | 0 |
| One source outage | 2,130 | 0 | 0 | 0 |
| Stale replay | 2,034 | 0 | 0 | 0 |
| Conflict + outage | 1,980 | 1,980 | 0 | 0 |
| Two correlated omissions | 2,067 | 2,067 | 2,067 | 0 |
| Common blind spot | 2,124 | 2,124 | 2,124 | 2,124 |
| Coverage gap | 2,085 | 0 | 0 | 0 |

Single omission and false-status strata: C eliminated all 4,251 false authorizations of B, without false rejection in those strata. The one-source-outage stratum saw all 870 eligible decisions withheld by B during the fault window rescued by C. Conflict + outage and coverage-gap strata caused C to withhold 1,020 and 915 eligible decisions, respectively. At the first stale-replay checkpoint only one current source was available; C withheld 322 eligible decisions while also withholding truly ineligible operations. At recovery it accepted all 6,263 formerly invalid systems, compared with 5,585 for B.

Both C and D accepted all 2,067 unsafe decisions in the two-correlated-omissions stratum. E withheld them but also withheld 933 eligible decisions in this stratum. Every arm accepted all 2,124 unsafe common-blind-spot decisions. The C diagnostic recorded 4,749 authorized decisions with some reachable current disagreement; 2,067 were truly ineligible. That dissent flag is potentially useful for escalation but is not assurance and was not used to change authorization. No post-result tuning was performed.

## 4. Conditional theorem and verification

Let G be a finite actual dependency graph, r its operation root, R(r) the full set reachable from r including r, and m(v) the actual local pair (outgoing dependency set, validity). At a fixed known authoritative epoch, suppose at least two of three distinctly identified sources give exactly m(v) for each v in R(r). Then the two-of-three current quorum uniquely selects m(v) at every v in R(r), irrespective of the remaining source's record. Starting from r, induction on path length establishes that the quorum graph reaches every actual reachable node; every selected outgoing edge from a reachable node is also actual, so it reaches no additional nodes. Thus the candidate authorizes exactly when every truly reachable local validity flag is true. This assumes stable snapshots, known authoritative epoch, exact node identity and truthful complete outgoing dependency manifests at the stated quorum. It does not show that such a quorum exists in an actual deployment or that any underlying cryptographic algorithm is secure. It is a standard quorum/reachability argument, not a claim of new mathematics.

Finite checks:
- 8,000 local three-source vote configurations over eight payloads, absent records and one stale record type, including 224 satisfying the two-truth condition. Zero local candidate/control mismatches or conditional errors.
- 262,144 graph configurations: 64 four-node forward-edge DAGs × 16 validity assignments × 256 per-node faulty-source choices (including no fault), with deterministic mixtures of absent, stale and wrong reports. Zero oracle decision errors and zero C/D disposition mismatches. This covers only the enumerated family, not arbitrary graph dynamics or all fault patterns.
- 37,000 observed test checkpoints satisfy the two-truthful-record assumption; C/D match the oracle in all. The other 13,000 situations are outside that guarantee; no blanket safety claim is justified.
- No Lean/Lake executable was available; these finite checks and the above mathematical argument are not a universal machine-checked proof.

## 5. Impossibility and source dependence

Suppose two possible worlds yield exactly the same observable reports, with an invalid hidden dependency reachable in one world but not the other. Any deterministic policy on those observations must return the same result in both; a randomized policy has the same output distribution. A policy cannot guarantee both sound authorization and complete availability in such worlds without trustworthy distinguishing evidence. The executable counterexample in `results.json` constructs identical observations accepted by every arm, even unanimous E. In the unsafe world all three reports omit the root's actual dependency and misreport the hidden node's status. A separate counterexample has exactly two matching false reporters and one truthful reporter; quorum C/D authorize and E holds. The first counterexample is common-mode blindness, not an exactly-two-fault scenario (the explanatory source comment is imprecise; the actual data and executed decisions are authoritative).

Distinct identities and authenticated messages are not the same as independent underlying knowledge. For PQC-003, investigate explicit provenance dependency graphs, common upstream inventories, authority and epoch custody, and independently observable completeness. Compare equivalent conventional provenance-aware controls, including an escalation-only dissent policy. Any new advantage must survive the stronger baseline. No new theorem about cryptographic hardness follows.

## 6. Disposition and reproduction

- H1 (corroborated evidence under the stated bound): PASS in the modeled population and finite enumeration.
- H2 (additional decision-quality advantage over equivalent conventional quorum): FAIL, zero differences; candidate slower in this prototype.
- H3 (limits beyond the two-truth bound): observed and quantified; common-mode blindness defeats even unanimity.
- Actual cryptographic authentication, actual independent inventory sources, NIST algorithm security, production migrations, universal Lean proof: not tested.
- Independent recomputation from the raw CSV: PASS for all 55 arm/stratum summaries and 50,000 unique checkpoint keys.
- Same-environment separate-directory replay: PASS; all deterministic JSON fields (excluding elapsed-time measurements) match and `per_decision.csv` is byte-identical. This is not independent external replication.

Replay using Python 3.13.5 (standard library only): copy the experiment directory into a separate writable directory and run `python run.py`. Preserve original outputs before replay, since the script writes its CSV and JSON files in place. `execution.log` records the original aggregate output; `SHA256SUMS.txt` records the frozen artifacts. The raw per-decision CSV contains the modeled oracle classifications and all five policy dispositions, not actual network data. The synthetic strata and checkpoint dependence limit inference outside this experiment.
