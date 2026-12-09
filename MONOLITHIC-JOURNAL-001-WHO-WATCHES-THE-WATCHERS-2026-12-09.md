# Who Watches the Watchers? Monolithic Builds a Formal Model of Trust Recovery

*An investigation into AI-era infrastructure assurance has produced 32 adversarial scenarios, a recursive recovery laboratory, and a Lean formal model built around a deceptively difficult question: what happens when the authority responsible for restoring trust can no longer be trusted?*

**By Matthew Chenoweth Wright**  
**Monolithic LLC**  
**December 9, 2026**

The central problem in infrastructure assurance is often presented as a question of whether a system can be trusted. But that question is incomplete. A more difficult question follows: when trust is lost, who has the authority to restore it—and how can anyone verify that the restoration process itself has not been compromised?

Monolithic LLC has been developing a research laboratory around that problem. The Megaspeed GPU-server diversion case study, or MGL, began as a bounded assurance exercise: how should a reviewer reason about the identity, custody, destination, end user, and inspection evidence associated with high-value computing hardware? It has since expanded into a study of recursive assurance: the conditions under which an assurance system can detect, contain, and recover from compromise of its own verification and recovery machinery.

The result is a public synthetic laboratory containing 32 adversarial scenarios, a Python evaluator, a test suite, and a Lean 4 formal model of recovery authority. The work is a research artifact—not an investigation finding about any real company or person.

## The assurance problem is recursive

A conventional checklist might ask whether a shipment record is authentic, whether a device identity matches its paperwork, or whether the declared destination is consistent with the authorized end user. Those checks matter, but they assume that the systems and authorities performing them remain trustworthy.

That assumption is precisely what an adversary would target.

If a verifier is compromised, its earlier approvals may no longer be reliable. If a revocation mechanism is compromised, invalid credentials may continue to be accepted. If cached decisions survive a trust failure, downstream systems may continue acting on approvals that should have been withdrawn. And if the same authority that caused or concealed the compromise can unilaterally authorize recovery, the recovery process becomes circular.

The MGL laboratory therefore treats assurance as a dependency problem. It asks not only whether a particular piece of evidence appears valid, but also whether the authority that validated it was trustworthy at the relevant time, whether revocations propagated, whether affected decisions were revisited, and whether a fresh trust epoch was established before normal operation resumed.

This is the difference between checking a document and checking the conditions under which the document was accepted.

## Thirty-two scenarios, three dispositions

The current laboratory contains 32 synthetic cases, MGL-001 through MGL-032. The later cases extend the exercise into recovery-authority failure modes, including a compromised recovery controller, uncertainty about revocation-ledger integrity, witness equivocation, self-authorization, omitted decisions from the compromise interval, incomplete approval quorums, and conflicts involving trusted time.

The evaluator assigns one of three dispositions:

- **PASS** — the defined control is satisfied by the available fixture evidence.
- **FAIL** — the fixture contains evidence that the defined control is violated.
- **UNRESOLVED** — the evidence is insufficient or contradictory, so the control cannot responsibly be declared satisfied or violated.

Across the 32 expected scenario outcomes, the current fixture set contains 2 PASS, 21 FAIL, and 9 UNRESOLVED dispositions. The test suite reports 32/32 passing evaluator tests. That last number needs careful interpretation: it means the evaluator returned the expected disposition for each test fixture. It does **not** mean that all 32 scenarios passed assurance review, nor does it establish anything about real-world conduct.

The laboratory is deliberately strict about the distinction. A missing record is not proof of misconduct; neither is it evidence of compliance. Where the evidence cannot support a conclusion, the correct disposition is UNRESOLVED.

## Recovery must not be self-authorizing

One positive fixture, MGL-026, models a recovery process that satisfies the laboratory's required gates. The Python fixture requires incident containment, independent validation of the recovery authority, two valid and distinct approvals, reconciliation of the revocation ledger, review of affected decisions, and creation of a fresh trust epoch.

The point is not that a particular number of approvals is universally sufficient. The point is that restoration must be supported by evidence independent of the authority being restored. The recovery principal cannot approve its own restoration, and the two approvers cannot collapse into one identity.

The other recovery scenarios probe what happens when one or more of these conditions is absent, compromised, or unverifiable. They are designed to expose a familiar failure pattern: a system may announce that it has recovered while leaving the original trust failure unresolved in its dependencies.

A recovery process that cannot establish who authorized it, what was revoked, which prior decisions were affected, and when the new trust state began should not silently return to trusted operation.

## From executable policy to a formal model

The next step was to express the recovery rules in Lean 4, a theorem-proving environment in which propositions and proofs are checked by a small trusted kernel.

The model in `formal/megaspeed/MGLRecovery.lean` defines three trust states: `trusted`, `suspended`, and `recoveryPending`. It represents recovery evidence as a record and defines a restoration predicate, `mayRestore`, that requires the relevant gates to hold. The transition relation permits movement from a recovery-pending state back to trusted operation only when that predicate is satisfied.

The file also states theorems expressing consequences of the model: restoration requires containment and independent validation; approvals must be valid and distinct; the recovery principal cannot authorize itself; revocation reconciliation and affected-decision review are required; incident-period decisions must be covered; and accepted evidence must not be revoked or belong to a stale trust epoch.

This matters because prose requirements are easy to interpret differently across implementations. A formal model makes the chosen assumptions and logical dependencies explicit. It can help identify missing conditions, contradictory requirements, and invalid transitions before those rules are embedded in a production system.

But formalization is not the same as deployment, and writing a Lean file is not the same as having a verified Lean build. At the time of publication, the model has been authored and submitted for review in GitHub pull request #6, but a successful kernel compilation has **not** been confirmed. The source contains no intentional `sorry` or `admit` placeholders, but that observation does not substitute for compilation. The Lean model should therefore be treated as a formalization candidate pending build validation—not as a completed machine-checked assurance result.

## What this work does not establish

The MGL cases are fabricated test fixtures. They do not inspect Megaspeed equipment, Nvidia GPU serial numbers, shipment records, corporate systems, individuals, or actual conduct. They do not establish that diversion occurred, that any named organization participated in wrongdoing, or that any particular shipment was misrepresented.

The Python evaluator models policy responses to simulated evidence states. The current laboratory does not implement production cryptography, public-key infrastructure, threshold signatures, distributed consensus, tamper-evident production logs, secure clocks, independently authenticated witnesses, or physical hardware inspection. Those are substantial engineering and operational requirements, not details that can be assumed into existence by a test suite.

The distinction is especially important because the case study takes its framing from public reporting and allegations concerning technology diversion. The laboratory is not an evidentiary investigation into those allegations. Its purpose is to examine how an assurance process should behave under specified hypothetical conditions.

## The broader question for autonomous systems

The recovery problem extends beyond hardware logistics. As AI systems gain the ability to initiate actions, delegate work, preserve state, and operate through other services, the authority to stop, revoke, review, and restore those systems becomes increasingly consequential.

A stop command is meaningful only if downstream writers honor it. A revocation is meaningful only if dependent decisions stop relying on the revoked authority. A recovery declaration is meaningful only if the recovery process can demonstrate that it was authorized independently and that the interval of compromise has been accounted for.

These are governance questions, but they are also technical questions. They can be represented as state transitions, evidence dependencies, and invariants. The formal model is an attempt to make those obligations precise enough to test.

The next research step is to connect the Python evaluator and Lean model through shared fixtures and cross-checks, then validate the Lean source in a pinned Lean/Mathlib environment. A later engineering phase would need to address the production mechanisms deliberately excluded from this laboratory: cryptographic identity, durable revocation, trusted time, witness independence, audit-log integrity, and the operational handling of compromised authorities.

Until then, the most important result is not a claim that the problem has been solved. It is a rule for how an assurance system should behave when it cannot demonstrate that recovery is safe:

**If recovery cannot be demonstrated, the correct result is UNRESOLVED—not PASS.**

## Research materials

- [MGL synthetic laboratory](https://github.com/enuminous/papers/tree/main/labs/megaspeed)
- [Python evaluator](https://github.com/enuminous/papers/blob/main/labs/megaspeed/mgl_lab.py)
- [Evaluator test suite](https://github.com/enuminous/papers/blob/main/labs/megaspeed/test_mgl_lab.py)
- [Laboratory README and scope limitations](https://github.com/enuminous/papers/blob/main/labs/megaspeed/README.md)
- [MGL case report](https://github.com/enuminous/papers/blob/main/MONOLITHIC-CASE-001-MEGASPEED-GPU-SERVER-DIVERSION-2026-12-08.md)
- [Lean recovery model](https://github.com/enuminous/papers/blob/mgl-formal-recovery-model/formal/megaspeed/MGLRecovery.lean)
- [Formal model README](https://github.com/enuminous/papers/blob/mgl-formal-recovery-model/formal/megaspeed/README.md)
- [Pull request #6: Lean formal model for MGL recovery authority](https://github.com/enuminous/papers/pull/6)
- [CI run for the synthetic laboratory](https://github.com/enuminous/papers/actions/runs/48261116941)

*Monolithic LLC describes this work as bounded technical research. Scenario results apply only to the stated synthetic fixtures and assumptions. They are not a certification, a forensic finding, or an independent validation of real-world hardware, organizations, or events.*
