# The Ignorance Extraction Engine
## Recursive Research Programme and Evidence-Control Charter
**Date:** 12 December 2026  
**Status:** Programme initiated; no new theorem or scientific discovery claimed by this charter.

## 1. Mission
Build and operate a reproducible research process that identifies consequential gaps in mathematical, physical, computational, and cognitive knowledge; decomposes claims into explicit dependencies; attempts proofs and counterexamples; runs bounded computational tests; formalizes surviving results; and publishes positive and negative findings.

The objective is not to maximize generated conjectures or impressive-looking papers. It is to maximize independently checkable knowledge gained per unit of time and compute.

## 2. Eight research fronts
### F1 — Missing-lemma frontier
Audit published arguments for hidden assumptions, unsupported transitions, circular dependencies, and unproved intermediate claims. Output: claim/dependency graphs, minimal missing lemmas, counterexamples, and formalized surviving results.

### F2 — Theorem-connection frontier
Search for structural correspondences across mathematical fields. Every proposed bridge must specify domains, hypotheses, maps, inverse or equivalence conditions, and a proof. Similar notation or analogy is not evidence of equivalence.

### F3 — Physics-obstruction frontier
Separate local stability, global stability, finite-volume behavior, continuum limits, and observable predictions. Prioritize Yang–Mills coarse-scale mass generation, gauge-invariant bounds, and reproducible diagnostics. Simulations are exploratory unless tied to a validated model and error analysis.

### F4 — Computational-complexity frontier
Investigate restricted instances, reductions, lower bounds, proof complexity, and formal proof-search methods. No claim about P vs NP follows from failed search, benchmark performance, or a restricted-case result.

### F5 — Anomaly frontier
Maintain a provenance-aware catalogue of discrepancies between theory, computation, and observation. For each anomaly: reproduce, quantify uncertainty, test numerical and modeling artifacts, identify independent data, and state what would falsify each explanation.

### F6 — Formalization frontier
Identify important claims without machine-checked proofs; formalize definitions and dependencies before attempting large theorems. Track trusted axioms, admitted assumptions, placeholder count, dependency versions, and exact build results.

### F7 — Cognition and metacognition frontier
Test whether evidence-preserving memory, uncertainty states, provenance, and adversarial self-correction improve measurable reasoning reliability. EFMW/SAM mechanisms remain hypotheses until evaluated against preregistered baselines and independent data.

### F8 — Negative-knowledge frontier
Preserve failed approaches, counterexamples, non-results, and boundary conditions in searchable form. A failure is reusable knowledge only when its scope and assumptions are recorded precisely.

## 3. Five initial investigation tracks
1. **YM-COARSE-001:** Determine sufficient conditions under which fine-scale gauge-theory control yields a nontrivial coarse-scale spectral bound. The Gaussian Schur-complement example is a logical warning, not a Yang–Mills counterexample.
2. **PVSNP-SEARCH-001:** Build a proof-search benchmark on restricted complexity statements with explicit formal targets and no extrapolation to the full P vs NP question.
3. **SAM-EVAL-001:** Test whether signed-memory/evidence-state mechanisms reduce unsupported claims and improve calibrated abstention under controlled conditions.
4. **CONJECTURE-MINE-001:** Build a source-checked corpus of genuinely open, precisely stated, tractable mathematical questions, with duplicate and solved-status checks.
5. **XDOMAIN-001:** Search for cross-domain structural correspondences and require explicit maps and formal equivalence proofs before claiming a connection.

## 4. Recursive operating loop
Each candidate passes through: (1) source acquisition and provenance; (2) claim extraction; (3) open/solved/ambiguous status verification; (4) dependency-graph and circularity audit; (5) adversarial counterexample search; (6) cheapest decisive experiment; (7) Lean formalization or computational reproduction; (8) independent review; (9) scoped publication; (10) recursive revision.

Stop or park a branch when solved, contradicted, duplicated, ill-posed, blocked by unavailable evidence, or exhausted under a predeclared budget without information gain. Do not continue recursion merely to generate activity.

## 5. Evidence-state vocabulary
- **VERIFIED:** proof or computation independently reproduced against a frozen specification.
- **CONTRADICTED:** a valid counterexample or reproducible result refutes the stated claim under its stated assumptions.
- **UNRESOLVED:** insufficient evidence to decide.
- **HYPOTHETICAL:** a proposed mechanism, conjecture, or research direction.
- **ASSERTED:** a sourced claim not independently checked.
- **SUPERSEDED:** replaced by a later version or result.
- **REVOKED:** withdrawn because its evidentiary basis failed.
- **SEALED:** frozen record whose contents are not silently altered.

A source's theorem may be described as the source's theorem without being represented as independently verified by this programme.

## 6. Mandatory anti-circularity and proof controls
- State the target theorem before constructing its proof.
- List every hypothesis and imported result.
- Build a dependency graph and check that no path from a conclusion returns to itself through an equivalent assumption.
- Distinguish conditional implications from unconditional existence claims.
- In Lean, inspect axioms, imports, placeholders, and the exact theorem statement.
- A formal proof of a formal statement does not establish that the statement faithfully captures the intended problem; semantic correspondence requires separate review.
- Numerical tables require executable source, environment, tolerances, and recorded output.
- Simulations do not establish continuum theorems or physical reality.
- Never call an unresolved research target a result.

## 7. Compute and resource policy
Use staged budgets rather than open-ended search. Begin with literature/source review and symbolic reasoning; then small counterexample searches; then low-cost formalization; scale compute only when a measured bottleneck justifies it. Record model/version, settings where available, runtime, inference expenditure, hardware, and reproducibility limits. Distinguish marginal inference cost from total model-development and infrastructure cost.

## 8. Initial execution order
**Round 0 — integrity and inventory:** audit existing Yang–Mills series claims and the recently published integrated synthesis; verify scripts before reusing numerical results.  
**Round 1 — parallel pilots:** start one bounded task in each of F1–F8, using the five initial investigations as anchor projects.  
**Round 2 — adversarial replication:** attempt to break every candidate result with a different method or independent checker.  
**Round 3 — publication:** publish only completed, scoped findings; keep the programme ledger current.  
**Round 4 onward:** recursively select the next highest expected information-gain task, not the most prestigious headline.

## 9. Initial success metrics
- Independently verified claims per dollar and per researcher-hour.
- Fraction of candidate claims rejected before publication.
- Number of circular dependencies or hidden assumptions detected.
- Formalization coverage and zero-placeholder status for claimed formal results.
- Independent reproduction rate.
- Number of reusable counterexamples, negative results, and minimal verified lemmas.
- Calibration: whether the system correctly labels its own uncertainty.

## 10. First deliverables
- Machine-readable claim and dependency ledger.
- Source/provenance registry.
- Benchmark of open-question status and tractability.
- Reproducible scripts and Lean projects for each pilot.
- Public series index distinguishing plans, experiments, results, and unresolved questions.

## 11. Current status
This charter establishes the programme and its controls. It does not claim that the eight fronts have been completed, that any Millennium problem has been solved, or that any EFMW mechanism has been validated. Each workstream must earn its status through evidence.

**Governing principle:** reduce ignorance by making uncertainty explicit, testing the cheapest decisive question first, and preserving what the evidence actually establishes.