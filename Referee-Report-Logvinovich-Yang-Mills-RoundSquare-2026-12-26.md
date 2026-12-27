# Referee Report: The Logvinovich Dichotomy on Pure \(\mathbb{R}^4\)

**Subject:** Victor Logvinovich, *The Yang–Mills Mass Gap on \(\mathbb{R}^4\) Is Ill-Posed, and on a Compact Constructible Manifold It Is Automatic*; repository `Dr-Logvinovich/round-square`, including `RoundSquare.lean`, `RoundSquare_v21.lean`, repository README, and GitHub Actions workflow.

**Review date:** 26 December 2026  
**Reviewer:** Monolithic / EFMW technical review  
**Recommendation:** **Major revision**  
**Review type:** Documentary and source-level referee assessment. This is not an independent Lean build, a full line-by-line review of the 56-page monograph, or a mathematical-physics peer review.

---

## 1. Summary and overall assessment

The work advances a class-relative incompatibility thesis: within a declared “canonical” constructive framework for pure non-compact \(\mathbb{R}^4\), the full Osterwalder–Schrader/Wightman package and a strict spectral mass gap cannot both hold. The repository attempts to support this thesis with an abstract logical layer, a concrete Lean model layer, separating witness models, analytic arguments concerning infrared and ultraviolet behavior, and an extensive formalization. The current README describes 47 sections and 224 `#print axioms` checks in the extended file.

There is genuine work here. In particular, the author is right to distinguish a universal theorem over a declared class from a few illustrative examples, and to make the class boundary and the logical form of the claim explicit. The use of Lean to expose the exact shape of implications, witnesses, and assumptions is potentially valuable. The repository also preserves a historical baseline file separately from its expanded development, which is a sensible provenance practice.

The central difficulty is not whether Lean can check a proposition once its definitions and hypotheses have been supplied. It is whether the definitions and hypotheses faithfully represent the intended physical domain, and whether the key incompatibility follows from independently justified mathematical-physics premises rather than from restrictions built into the class definition. The repository’s own statements make clear that the result is class-relative and that the extended file is not yet a required CI target. Those qualifications are decisive.

**My present recommendation is major revision, not rejection.** The formal framework and portions of the analytic programme merit continued examination. The stronger language of a “negative resolution” of the canonical Yang–Mills mass-gap formulation is not warranted until the physical class, bridge assumptions, and analytic lemmas have been independently justified and the complete formal artifact is reproducibly built.

## 2. What is established by the inspected artifact

The following are repository-level observations, not independent mathematical verification:

1. The source formalizes a general `ProblemFormulation` with a framework predicate and two target predicates, then defines a five-part `IsNegativeResultResolution`: abstract compatibility, non-emptiness of the framework, a witness satisfying the first target without the second, a witness satisfying the second without the first, and universal mutual exclusion within the framework.
2. The source states a universal incompatibility theorem for every object in its declared concrete class. This is logically stronger than testing two hand-picked examples, provided the class and its predicates have the intended interpretation.
3. The README explicitly limits the central claim to a declared canonical constructive apparatus on pure non-compact \(\mathbb{R}^4\), and says it does not construct a Yang–Mills measure, claim a Clay prize, or claim an unconditional refutation of the physical Clay problem.
4. The README reports that the extended file’s 224 checks were kernel-confirmed on Lean 4.37.0-rc1 in a live environment, while the workflow currently audits `RoundSquare.lean` as the normative build and runs `RoundSquare_v21.lean` under `continue-on-error: true`.
5. The CI workflow installs the repository-pinned Lean toolchain through elan and runs `lake build`. It then invokes Lean on the baseline file and performs a text-based scan of the output. The extended file is diagnostic and its failure does not fail the job.

These observations support a meaningful formalization effort. They do not establish the physical interpretation of the class, the correctness of every analytic argument in the manuscript, or the reproducibility of the full extended development in the repository’s required CI environment.

## 3. Major issue I — the class-relative theorem is not yet a physical no-go theorem

The central logical form is approximately

\[
\forall M,\quad M\in\mathcal C_{\mathbb R^4}^{\mathrm{declared}}
\;\Longrightarrow\;
\neg\bigl(OS(M)\land Gap(M)\bigr).
\]

That is a legitimate kind of theorem. But its significance depends on the relationship between \(\mathcal C_{\mathbb R^4}^{\mathrm{declared}}\) and the class of physically admissible four-dimensional Yang–Mills theories relevant to the Clay problem.

The author acknowledges the class-relative nature of the result. The referee concern is therefore precise: the manuscript must demonstrate that the declared class is not made artificially restrictive by assumptions that already encode the desired incompatibility, and that any omitted theories are excluded for independently defensible reasons.

The README’s own account identifies a bridge from the physical Clay formulation into the declared canonical class as an open or non-established step. Without that bridge, universal quantification over the formal class does not imply universal quantification over all physically admissible Yang–Mills theories. A theorem can be fully general over a class and still have limited external scope.

**Required revision:** state the exact physical target, the exact formal class, and the bridge proposition between them as separate objects. Give a premise-by-premise argument for why every theory within the intended physical target must satisfy the class predicates. If that bridge is a conjecture, hypothesis, or modelling choice, label the result accordingly throughout the abstract, title, conclusion, and public-facing summary.

## 4. Major issue II — assumptions must not do the work of the theorem

The repository describes structural assumptions connecting a strict gap to obstruction properties and connecting the OS/Wightman package to an infrared continuum condition. Such assumptions may be mathematically reasonable candidates, but their physical validity is the central burden of the paper.

A formal theorem of the form

\[
(A_1\land A_2\land\cdots\land A_n)\Rightarrow\bot
\]

does not independently establish the premises. Nor does placing premises inside a structure or class predicate convert them into derived facts about Yang–Mills theory.

The manuscript should make it impossible for a reader to confuse:
- a theorem proved from explicit assumptions;
- an assumption adopted to define the canonical class;
- a lemma established analytically from standard QFT hypotheses;
- a claim about all physically admissible Yang–Mills theories.

**Required revision:** provide an assumption ledger. For every premise used in the incompatibility theorem, list its formal Lean name, mathematical statement, source or derivation, status (proved / imported theorem / hypothesis / definition), and physical scope. In particular, the infrared-continuum implication and the asserted consequences of a strict gap need standalone proofs or explicit conditional status. Then prove the central result from that ledger without hiding premises inside the class definition.

## 5. Major issue III — the physical model layer needs stronger semantics

The repository includes concrete Lean structures for quantum-field models and spectral properties. The formalization is useful for checking implication structure, but a type called a Hilbert space or an operator does not by itself provide the analytic structure required of a quantum field theory.

The physical bridge must account, at the appropriate level of rigor, for such features as:
- a complex Hilbert space with a genuine inner product and completeness;
- densely defined operators, domains, self-adjointness, and spectral measures;
- the relation between the Hamiltonian spectrum and the mass-gap definition;
- the OS axioms and their reconstruction consequences;
- locality, Euclidean covariance, gauge invariance, and the relevant correlation functions;
- the continuum and infinite-volume limits.

The audit previously identified simplified surrogate structures in the repository, including arithmetic test fixtures. Such fixtures can be useful for testing logical independence or demonstrating that a Lean definition is inhabited. They are not constructions of non-abelian Yang–Mills quantum field theories.

**Required revision:** separate logical witness models from physical witness models in both code and exposition. For each surrogate, state exactly which axioms it satisfies and which physical requirements it omits. Do not describe a surrogate as a concrete QFT witness unless the required analytic and gauge-theoretic structures are actually constructed.

## 6. Major issue IV — analytic claims require independent, transparent derivations

The README advertises a substantial collection of analytic results, including reflection-positivity criteria for refined Gribov–Zwanziger propagators, ultraviolet constraints, complete-monotonicity arguments, contact-term analyses, and infrared/ultraviolet obstruction arguments.

These may be valuable results. However, a referee cannot validate them from a list of theorem names, a browser visualization, or a Lean declaration alone. Their correctness depends on the derivations, regularity assumptions, domains of validity, treatment of distributions and contact terms, gauge dependence, and the precise relation between propagator-level statements and gauge-invariant Yang–Mills observables.

A propagator-level obstruction is not automatically a theorem about the full non-perturbative gauge theory. The paper must avoid transferring conclusions from a selected ansatz, gauge, or truncation to all physical formulations without a proved bridge.

**Required revision:** for every advertised analytic theorem, supply a self-contained derivation with hypotheses and a clear conclusion. Separate statements about a particular propagator family from statements about gauge-invariant observables and from statements about the full Yang–Mills theory. Include counterexample searches and independent checks of delicate sign, positivity, distributional, and limiting arguments.

## 7. Major issue V — reproducibility and formal verification

The repository’s formal verification story is promising but presently split across two standards:

- The baseline `RoundSquare.lean` is the required CI audit target.
- The extended `RoundSquare_v21.lean` file is run with `continue-on-error: true`, so a failure in the extended artifact does not fail the workflow.

The README reports 224 checks for the extended file and says the later sections are queued for strict GitHub Actions CI gating. That is not equivalent to a clean, mandatory, pinned-toolchain build of the complete artifact in the repository.

In addition, a grep-based check for strings such as `sorryAx`, `Classical.choice`, `propext`, or `Quot.sound` is weaker than a robust machine-readable audit of the compiled theorem dependencies. The actual kernel output and the exact set of checked declarations should be retained as build artifacts.

**Required revision:**
1. Make the full extended file a required CI target, or clearly label it experimental and exclude its checks from the headline verification count.
2. Pin and report the exact Lean and Mathlib versions used for the full build.
3. Run the complete build from a clean checkout in GitHub Actions.
4. Capture `#print axioms` output for every advertised theorem in a machine-readable artifact.
5. Add a test that fails if any declared theorem is missing from the expected audit list.
6. Preserve the successful run URL, commit SHA, toolchain, and build logs with the release.

Until this is done, the correct status is: **extended formalization reported as externally/kernel checked by the author; complete repository CI gate not yet established.**

## 8. Major issue VI — the title and framing overstate what the formal result currently supports

The title *The Yang–Mills Mass Gap on \(\mathbb{R}^4\) Is Ill-Posed* invites readers to infer a conclusion about the physical Clay problem. The README contains important qualifications, but the title and some “negative resolution” language remain stronger than the demonstrated bridge.

A more accurate title would be:

**“A Lean-Formalized Conditional Incompatibility Result for a Declared Constructive Yang–Mills Class on \(\mathbb{R}^4\)”**

The manuscript can retain the author’s broader conjecture as motivation, but it should state in the abstract and conclusion that the result is conditional on the declared class and its physical admissibility assumptions. It should not imply that the Clay problem is solved, disproved, or shown to be ill-posed in the accepted mathematical sense.

## 9. Positive contributions worth preserving

The following parts should not be discarded during revision:

1. **Explicit logical architecture.** The separation of universal class exclusion from non-vacuity and separating witnesses is a useful formal pattern.
2. **Assumption visibility.** The project’s willingness to state a class boundary and list its premises is a strength, even where those premises remain unproved.
3. **Formalization as an audit instrument.** Lean can expose circularity, hidden assumptions, inconsistent definitions, and gaps between a theorem statement and its intended interpretation.
4. **Analytic subproblems.** The propagator-level positivity and ultraviolet analyses may contain independent publishable results if their hypotheses, proofs, and scope are made precise.
5. **Reproducibility ambition.** Retaining source, toolchain, workflow, and theorem-level audit output is the right direction.

A failed physical bridge would not erase these contributions. It would change the claim from a negative resolution of a physical problem to a conditional theorem and a programme for investigating whether the premises apply.

## 10. Essential revision programme

I recommend that the author address the following in order:

| Priority | Required action | Acceptance criterion |
|---|---|---|
| P0 | Publish a formal-to-physical assumption ledger | Every premise classified as theorem, hypothesis, definition, or modelling assumption |
| P0 | Prove or sharply delimit the physical-class bridge | No inference from the declared class to all physical Yang–Mills theories without proof |
| P0 | Separate surrogate models from physical QFT models | Explicit list of physical axioms each model does and does not satisfy |
| P1 | Make the complete extended Lean build mandatory | Clean, pinned CI run succeeds; theorem-level axiom output retained |
| P1 | Supply full derivations for the analytic obstruction results | Independent checking possible from stated hypotheses and equations |
| P1 | Add countermodel and sensitivity analysis | Identify which premises are necessary and whether weaker alternatives suffice |
| P2 | Obtain independent mathematical-physics review | Reviewer examines the physical bridge and analytic arguments, not only Lean syntax |
| P2 | Revise title, abstract, and conclusion | Claims match the proven conditional scope |

## 11. Questions the author should answer directly

1. What exact definition of “canonical constructive Yang–Mills theory on pure \(\mathbb{R}^4\)” is intended, and why is it exhaustive for the target problem?
2. Which assumptions imply that OS/Wightman admissibility forces the asserted infrared continuum property?
3. Which assumptions imply that every strict positive mass gap triggers the structural obstruction?
4. Can either implication be weakened while preserving the incompatibility theorem?
5. Are there models satisfying the accepted OS/Wightman and mass-gap requirements that fall outside the declared class? If so, what excludes them from the physical target?
6. Does the full v21 artifact compile from a clean checkout under the pinned repository toolchain, with all 224 checks required by CI?
7. Which advertised analytic results are independent of the class assumptions and can stand as separate theorems?

## 12. Final recommendation

**Major revision.**

The project contains a serious formalization effort and a potentially useful conditional incompatibility framework. Its strongest contribution at present is the explicit formal treatment of a declared class and the attempt to make the assumptions behind a no-go argument inspectable.

The decisive physical conclusion remains unestablished by the inspected repository evidence. The class-to-physics bridge, the status of the infrared and gap premises, the semantics of the concrete model layer, and the mandatory reproducibility of the extended Lean artifact all require further work.

This is not a finding that the author has no result. It is a finding that the result currently supported is narrower than the strongest public framing. The right next step is a focused independent examination of the bridge assumptions and analytic lemmas, alongside a required full CI build.

**Bottom line:** preserve the formal work; narrow the claim; expose every premise; make the complete artifact reproducible; and submit the physical bridge to independent mathematical-physics scrutiny.

---

## Scope and limitations of this report

This report is based on the public repository README, the opening portions of `RoundSquare.lean` and `RoundSquare_v21.lean`, the current GitHub Actions workflow, and the previously inspected repository structure and declarations. The complete 56-page PDF monograph and all companion preprints were not independently re-derived line by line for this report. No local Lean compilation was performed. No independent proof of the analytic or physical claims is asserted. The report is therefore a documentary/source-level referee assessment and should not be represented as a formal journal referee report or as an independent mathematical-physics certification.

## Primary sources

- Repository: https://github.com/Dr-Logvinovich/round-square
- Extended Lean source: https://github.com/Dr-Logvinovich/round-square/blob/main/RoundSquare_v21.lean
- Baseline Lean source: https://github.com/Dr-Logvinovich/round-square/blob/main/RoundSquare.lean
- CI workflow: https://github.com/Dr-Logvinovich/round-square/blob/main/.github/workflows/ci.yml
- Author-listed Zenodo preprint: https://doi.org/10.5281/zenodo.22674891
- Author-listed concept DOI: https://doi.org/10.5281/zenodo.21555360
