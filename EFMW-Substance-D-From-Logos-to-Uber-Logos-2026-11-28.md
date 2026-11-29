# Substance D: From Logos to Über-Logos
## Recursive evaluation of explanatory frameworks

Matthew Chenoweth Wright — Monolithic LLC  
AI-assisted conceptual exploration with Millicent Chenoweth Sievert  
2026-11-28

**Status:** Conceptual proposal with elementary conditional mathematical results; no simulation, formal proof-assistant verification, or empirical validation.

## Abstract
We propose a hierarchy of explanatory reasoning extending from recognition of order to regulation of the mechanisms by which explanatory frameworks are generated, compared and revised. We call the highest proposed regulatory layer Über-Logos. Its defining property is not omniscience or final certainty but corrigibility under external evidence. We distinguish recursive stability from epistemic validity, give a counterexample to truth by convergence, and outline a bounded experimental protocol.

## 1. The hierarchy
Logos is used here as a stipulated technical metaphor for intelligible order, not a claim about the historical meanings of the philosophical term.

| Layer | Function |
|---|---|
| Logos | Recognize patterns and explanatory structure |
| Meta-Logos | Examine the rules used to recognize structure |
| Recursive Logos | Apply those rules to the reasoning apparatus itself |
| Poly-Logos | Maintain competing explanatory frameworks |
| Trans-Logos | Identify invariants across frameworks |
| Hyper-Logos | Investigate the emergence, evolution and failure of frameworks |
| Über-Logos | Regulate framework generation, evaluation, revision and replacement |

The hierarchy is a proposed taxonomy, not an established ordering of computational power. Its layers can overlap.

## 2. Mathematical seed
Let L be an explanatory framework in a metric space (S,d), E an evidence record, and R_E a revision operator on S. A recursive process is L_(n+1)=R_E(L_n). A fixed point satisfies L*=R_E(L*).

**Conditional proposition.** If S is nonempty and complete and R_E maps S into itself with Lipschitz constant q<1, the iteration converges to a unique fixed point. This is an application of the Banach contraction principle, not a novel theorem.

**Epistemic counterexample.** Take S=[0,1], with external truth represented by 1, and R_E(x)=x/2. The operator is contractive and converges to 0 from every initial state. Its unique fixed point is false relative to the stipulated target. Stability therefore does not entail correctness.

Changing evidence or revision rules can invalidate the stationary contraction assumptions. No general convergence claim follows for adaptive systems.

## 3. Identifiability boundary
If two equally probable hypotheses induce identical distributions over all observations available to a decision procedure, its optimal classification error is 1/2. Recursive processing of those observations cannot distinguish the hypotheses without additional information. This established decision-theoretic boundary constrains any proposed Über-Logos architecture.

## 4. Corrigibility as an architectural obligation
A candidate system should maintain a record of assumptions, evidence ancestry, alternative frameworks, uncertainty, and the conditions under which its own revision rules may be challenged. External verification must not be replaced by internal agreement. A challenge mechanism should permit revision or replacement of the framework, including its metacognitive controller.

A practical bounded objective is to minimize predictive loss plus complexity and revision costs, subject to evidence and governance constraints. Such an objective is a design choice, not a universal definition of truth. Independent evaluation and explicit abstention remain necessary when evidence is insufficient.

## 5. Proposed experiment: EFMW-LOG-001
Compare fixed reasoning, self-revising reasoning, competing-framework selection and externally audited revision under matched observation and computation budgets. Use synthetic environments with stable truth, regime changes, coordinated misinformation, observationally equivalent hypotheses and compromised reviewers. Freeze generators, thresholds and acceptance criteria before held-out evaluation. Measure predictive error, calibration, false commitments, adaptation delay, abstention coverage and resource costs. Include a negative control in which recursion converges to a false fixed point. No experiment has been run.

## 6. Relationship to EFMW
The proposal extends themes of residual memory, evidence-bounded verification and recursive metacognition explored in the EFMW psychedelic cognition series (https://github.com/enuminous/Mushrooms). Substance D is a literary name for a mathematical exploration, not a chemical substance, pharmacological model or claim of machine experience. The earlier series does not independently validate this hierarchy.

## 7. Evidence ledger
- Taxonomy: proposed.
- Conditional fixed-point result: established mathematical principle applied here.
- Counterexample to truth by convergence: elementary explicit construction.
- Universal reasoning hierarchy: unresolved.
- Experimental comparison: NOT RUN.
- Independent review and proof-assistant verification: pending.

## Conclusion
The highest proposed layer of logos is not a final explanation that declares itself immune to correction. It is an architecture that keeps explanations answerable to evidence, including explanations of its own operation.

*One theorem at a time.*
