# What Is Monolithic Pursuing?

*A popular-science guide to the research, tools, experiments, and open questions of Monolithic*

**Matthew Chenoweth Wright**  
**12 December 2026**  
**A living guide and master index**

Monolithic is an independent research and technical-assurance effort exploring a deceptively simple question:

**How can we build better ways to understand complex systems—and know when our explanations, models, and machines are wrong?**

The work spans mathematical physics, formal verification, computational experiments, artificial intelligence, cognition, and scientific governance. These subjects may look distant from one another. They share a common problem: complex systems produce claims that are easy to state and difficult to check. A proposed equation may look elegant but fail under a boundary condition. A simulation may behave beautifully while representing the wrong physics. An AI system may produce a persuasive explanation without being able to show where it came from.

Monolithic's central pursuit is to make those gaps visible. It develops mathematical models, software laboratories, formal proofs, adversarial tests, and evidence records that separate what is established from what remains a hypothesis.

This article is a guide to the major lines of work and a directory of the public research network. It is not a claim that every project is complete, that every linked repository has been independently audited, or that a proposed physical theory has been experimentally confirmed.

## The big picture: a research programme about coherence and evidence

The work can be understood through five connected questions:

1. **What are the rules?** Can a complicated physical, mathematical, or computational system be described precisely?
2. **Do the rules follow?** Can the important claims be derived, checked, or formally proved?
3. **Does the model survive contact with data?** Do calculations and experiments agree with its predictions, including under adversarial tests?
4. **Can the system recognize and repair its own errors?** Can an AI, scientific workflow, or institution preserve uncertainty and correct a mistaken conclusion?
5. **Can another person reproduce the result?** Are the sources, assumptions, code, versions, and failure cases available for inspection?

The recurring theme is *coherence*: not merely that a story sounds consistent, but that its parts fit together under explicit assumptions and remain consistent when challenged. Coherence is a research objective and organizing idea, not a substitute for evidence.

## 1. EFMW: a proposed framework for physical systems

One major research line is the Einstein–Friedmann–Maxwell–Wright framework, or **EFMW**. It is an attempt to organize candidate relationships among geometry, fields, energy, rotation, and the behavior of physical systems.

The project includes a canonical catalogue of 102 equations, derivation work, formal review, computational tests, and proposed links to established physical theories. The aim is to determine which relationships can be derived, which reproduce known results, which generate distinct predictions, and which fail.

Start here:
- [EFMW — research overview and review entry](https://github.com/enuminous/EFMW)
- [The 102-equation catalogue](https://github.com/enuminous/Monolithic_102_EFMW)
- [EFMW-Lagrangian](https://github.com/enuminous/EFMW-Lagrangian)
- [EFMW scientific claims register](https://github.com/enuminous/EFMW-Scientific-Claims)
- [EFMW-FULL historical implementation](https://github.com/enuminous/EFMW-FULL)

**What is established?** There are explicit mathematical definitions, formalization targets, computational artifacts, and documented audits. Some individual statements have been checked under stated assumptions.

**What is not established?** The full framework is not a confirmed replacement for general relativity or the Standard Model. A formalized equation is not automatically a correct physical law. The proposed physical interpretations require independent derivation, measurement, and replication.

The project's own [November 30, 2026 corrigendum](https://github.com/enuminous/EFMW/blob/main/review/ERROR_PROPAGATION_CORRIGENDUM_2026-11-30.md) is essential reading: it withdraws unsupported historical claims, identifies superseded reasoning, and preserves the original record rather than silently rewriting it.

## 2. Reconstructing physics: from the Standard Model toward quantum geometry

A second line asks whether familiar physical structures can be reconstructed from a smaller or more unified mathematical description.

The research sequence includes:
- [Standard Model Reduction](https://github.com/enuminous/Standard-Model-Reduction) — a constrained reconstruction and analysis of established particle physics.
- [Higgs–Gauge Laboratory](https://github.com/enuminous/Higgs-Gauge-Lab) — computational work on gauge and Higgs-sector structures.
- [EFMW Physics Lab](https://github.com/enuminous/EFMW-Physics-Lab) — interactive and computational explorations connecting the EFMW programme with established physics.
- [Base888 Quantum Geometry](https://github.com/enuminous/Base888-Quantum-Geometry) — a proposed mathematical approach to quantum geometry.
- [Quantum Gravity / QST-001](https://github.com/enuminous/Quantum-Gravity) and [QST-002](https://github.com/enuminous/QST) — candidate quantum-spacetime constructions.

These projects form a connected research map, not a completed derivation. A link from one project to another indicates a research relationship or proposed dependency; it does not mean that the later theory has been proved to follow from the earlier one.

The wider question is whether geometry, quantum structure, and familiar field theories can be related through precise mathematical bridges—and whether those bridges survive comparison with established results and observation.

## 3. Yang–Mills and the mass-gap problem: learning from obstructions

The Yang–Mills existence and mass-gap problem is one of the Millennium Prize Problems. It asks for a rigorous mathematical construction of a quantum Yang–Mills theory in four dimensions and proof of a positive mass gap.

Monolithic's work here is a reconstruction and audit programme, not a claimed solution. It examines published proof strategies, identifies missing implications, checks finite-volume calculations, and studies whether proposed estimates survive coarse-graining.

Key reading:
- [Integrated Yang–Mills existence and mass-gap research series](https://github.com/enuminous/papers/blob/main/Yang-Mills-Existence-Mass-Gap-Integrated-Research-Series-2026-12-12.md)
- [Critical reconstruction of the mass-gap argument](https://github.com/enuminous/papers/blob/main/Yang-Mills-Existence-Mass-Gap-Critical-Reconstruction-Research-Programme-2026-12-12.md)
- [YM-006: Coarse-field mass generation and a Gaussian obstruction](https://github.com/enuminous/papers/blob/main/YM-006-Coarse-Field-Mass-Generation-Gaussian-Obstruction-2026-12-12.md)
- [Formal and reproducible research files](https://github.com/enuminous/papers/tree/main/formal)

A particularly useful kind of result is a *no-go or obstruction result*: a demonstration that a tempting inference does not follow from the assumptions available. For example, uniform positivity at a fine scale does not by itself guarantee a positive coarse-scale spectral gap. Finding that missing step is progress because it tells researchers exactly what a successful proof still needs.

**Status:** mathematical and computational subproblems have been investigated; the four-dimensional Yang–Mills existence and mass-gap problem remains unresolved.

## 4. Rotation, cosmology, and astrophysical systems

Another group of projects studies rotation and dynamical behavior across physical scales—from mathematical models to cosmological observations and laboratory systems.

- [Rotation](https://github.com/enuminous/Rotation) — geometric and mathematical tests of rotation-related claims, with explicit source exclusions and terminal ledgers.
- [Cosmology](https://github.com/enuminous/Cosmology) — cosmological models and observational questions.
- [Information Tensor](https://github.com/enuminous/Information-Tensor) — tensor and numerical correspondence studies.
- [Phase Vorticity Lab](https://github.com/enuminous/Phase-Vorticity-Lab) — analytic and numerical investigations of phase and vorticity.
- [EFMW Neutron-Star Glitch Resonance](https://github.com/enuminous/EFMW-Neutron-Star-Glitch-Resonance) — candidate models for neutron-star glitch behavior.
- [Tokamak](https://github.com/enuminous/Tokamak) — computational work on magnetic-confinement fusion configurations and engineering sensitivities.
- [Observatory](https://github.com/enuminous/Observatory) — organized observational and simulation evidence.

These projects ask whether mathematical structures proposed in one setting can help formulate useful questions in another. The answer must be earned case by case. A simulation can reveal a sensitivity or counterexample; it cannot, on its own, establish that the simulated mechanism occurs in the universe.

## 5. Mathematics and computation: formal proof, complexity, and reproducibility

Monolithic also works on mathematical questions where the main challenge is not collecting data but proving that a conclusion follows from exact assumptions.

The [P–NP project](https://github.com/enuminous/P-NP) explores computational complexity and proof-search approaches. It is research into the problem, not a solution of P versus NP. The [Geometry](https://github.com/enuminous/Geometry) and [Topology](https://github.com/enuminous/Topology) repositories collect bounded mathematical constructions, certificates, and counterexamples.

The [Ignorance Extraction Engine](https://github.com/enuminous/papers/blob/main/Ignorance-Extraction-Engine-Research-Series-Charter-2026-12-12.md) is a recursive research programme for finding missing lemmas, hidden assumptions, contradictions, and untested dependencies. Its method is deliberately adversarial:

- state the target claim;
- identify every assumption and dependency;
- try to break the inference;
- construct a minimal test or counterexample;
- formalize what can be proved;
- preserve unresolved obligations;
- publish the result with its limitations.

The [Round 0 portfolio audit](https://github.com/enuminous/papers/blob/main/Ignorance-Extraction-Engine-Round-0-Portfolio-Integrity-Audit-2026-12-12.md) is important because it demonstrates that this process can revoke earlier overclaims. Later rounds develop scalar and finite-matrix positivity results in Lean, a proof assistant that checks mathematical derivations against a formal foundation.

Related repositories:
- [Monolithic-102-Zoo-Lean4](https://github.com/enuminous/Monolithic-102-Zoo-Lean4) — a frozen formal-review target.
- [Monolithic-Zoo-Lean4](https://github.com/enuminous/Monolithic-Zoo-Lean4) — Lean-based formal verification work.
- [Tortoise / Monolithic Zoo](https://github.com/enuminous/Tortoise) — a collection of specialized agents and audit tools.
- [Aristotle-eNuminous](https://github.com/enuminous/Aristotle-eNuminous) — mathematical formalization and proof-navigation work.
- [Ramtastic](https://github.com/enuminous/Ramtastic) — replay and verification tooling.

A Lean proof establishes the theorem encoded in Lean under its stated assumptions. It does not automatically prove that the formal statement accurately represents a physical system. That semantic bridge remains a separate responsibility.

## 6. Artificial intelligence, cognition, and accountable autonomy

A central question in AI research is how a system can inspect its own behavior without confusing confidence with correctness.

Monolithic's work approaches this through metacognition, interpretability, memory, agent coordination, and governance.

- [Autonomy](https://github.com/enuminous/Autonomy) — a framework for principals, bounded authority, and accountable autonomous agents.
- [Imperium](https://github.com/enuminous/Imperium) — delegated judgment and recursive correction, with a bounded synthetic model and formal checks.
- [Coordination](https://github.com/enuminous/Coordination) — coordination and governance structures.
- [Neuralese assurance research](https://github.com/enuminous/papers/tree/main/research/neuralese-assurance) — synthetic experiments on inter-agent communication, protocol formation, and causal interventions on latent representations.
- [On Introspective Machines](https://github.com/enuminous/papers/blob/main/On-Introspective-Machines-2026-11-13.md) — a conceptual essay on machine introspection and correction.
- [Emergent Communication and Latent-State Assurance](https://github.com/enuminous/papers/blob/main/NEURAL-EMERGENT-COMMUNICATION-AND-LATENT-STATE-ASSURANCE-2026-12-09.md) — a synthesis of the current synthetic research.
- [Cognitive Rights](https://github.com/enuminous/Cognitive-Rights) — a developing framework for questions of cognitive status and protections.
- [EFMW-LOG-001: Foundational Corrigibility Under Recursive Expansion](https://github.com/enuminous/papers/blob/main/EFMW-LOG-001-Foundational-Corrigibility-Under-Recursive-Expansion.md) — a proposed challenge protocol; not yet an empirical validation.

The governance principle running through this work is that authority should be bounded and traceable. A system should not be treated as accountable merely because it can produce fluent language. Accountability requires an identifiable decision, an authorized scope, evidence, review, and a meaningful path to correction or reversal.

The experiments in this area are predominantly synthetic and bounded. They do not establish consciousness, human-like understanding, general intelligence, or the efficacy of a deployed governance institution.

## 7. The Monolithic Zoo: testing claims from many angles

The Monolithic Zoo is a family of specialized agents, tools, and review workflows designed to scrutinize claims. The animal names are a practical way to organize distinct roles and methods rather than a claim that each agent is an independent scientific authority.

The goal is to make research less dependent on a single chain of reasoning. Different tools can check source provenance, reproduce calculations, challenge assumptions, inspect formal proofs, or look for counterexamples.

- [Tortoise — Zoo index](https://github.com/enuminous/Tortoise)
- [Cadence Zoo Evidence](https://github.com/enuminous/Cadence-Zoo-Evidence)
- [EFMW Post-156 Zoo Audit](https://github.com/enuminous/EFMW_Post156_Zoo_Audit)
- [Nightengale Full Zoo Audit](https://github.com/enuminous/Nightengale-Full-Zoo-Audit)
- [Owl](https://github.com/enuminous/Owl) · [Octopus](https://github.com/enuminous/Octopus) · [Gecko](https://github.com/enuminous/Gecko) · [Hive](https://github.com/enuminous/Hive) · [Eagle](https://github.com/enuminous/Eagle)

The important question is not how many agents are involved. It is whether the workflow produces independent checks, preserves disagreement, and exposes failures. Multiple agents that share the same mistaken premise do not constitute independent confirmation.

## 8. Interactive laboratories and computational worlds

The work is not limited to papers and source code. Several projects provide interactive environments for exploring mathematical and physical ideas.

- [Archimedes Field Lab](https://enuminous.github.io/Archimedes-Field-Lab/) — interactive explorations across mechanics, optics, electricity, and quantum-inspired models.
- [Archimedes Engine](https://enuminous.github.io/Archimedes-Engine/) — recursive world experiments, interventions, and alternative scenarios.
- [Archimedes 3D](https://enuminous.github.io/Archimedes-3D/world3d/) — a three-dimensional interactive environment.
- [Multiverse Simulator](https://enuminous.github.io/Multiverse-Simulator/) — quantum-inspired probabilities, records, and feedback.
- [Oroboros](https://enuminous.github.io/Oroboros/) — cycles, recurrence, and mathematical growth.
- [Codex-888](https://github.com/enuminous/Codex-888) — mathematical and conceptual work around base-888 structures.
- [Coherence Prediction Engine](https://enuminous.github.io/Coherence-Prediction-Engine/) — forecasting and coherence diagnostics.
- [Borges Library CollapseOmega](https://enuminous.github.io/Borges-Library-CollapseOmega/) — an exploratory recursive library.

These are laboratories for interaction and hypothesis exploration. A visualization is not a proof, and a simulation's behavior is not evidence that nature behaves the same way. Each result must be traced to its mathematical model, source code, and validation record.

## 9. Research publications and public writing

The [papers repository](https://github.com/enuminous/papers) is the central publication archive. It includes mathematical papers, experimental protocols, audit reports, negative results, conceptual essays, and popular writing.

Useful entry points include:
- [Ignorance Extraction Engine research series](https://github.com/enuminous/papers#ignorance-extraction-engine--december-13-2026)
- [Yang–Mills research series](https://github.com/enuminous/papers#yangmills-existence-and-mass-gap)
- [Neuralese assurance](https://github.com/enuminous/papers#neuralese-assurance-and-interpretability-series)
- [Cognitive physics and metacognition](https://github.com/enuminous/papers#cognitive-physics-metacognition-and-substance-d)
- [Research companions and reproducibility files](https://github.com/enuminous/papers#research-companions-and-supporting-documents)

The broader writing network includes:
- [Mathematics and Elite Squad Dynamics](https://github.com/enuminous/Mathematics-and-Elite-Squad-Dynamics) — mathematical satire and cultural commentary.
- [Medium publication archive](https://github.com/enuminous/medium)
- [Medium2](https://github.com/enuminous/Medium2) and [Medium3](https://github.com/enuminous/Medium3)
- [Emergentology](https://github.com/enuminous/Emergentology)
- [Alchemy of Emergence](https://github.com/enuminous/Alchemy-of-Emergence)
- [Universal Cognitive Attractor](https://github.com/enuminous/Universal-Cognitive-Attractor)

## 10. What would count as success?

Monolithic is not pursuing a single dramatic claim. It is pursuing a collection of difficult, checkable advances:

- a physical model whose derivations are correct and whose distinctive predictions survive independent measurement;
- mathematical results that withstand formal proof and independent scrutiny;
- computational experiments that are reproducible and designed to fail when their assumptions are wrong;
- AI systems whose reasoning, memory, authority, and correction mechanisms can be inspected;
- scientific workflows that preserve negative results and distinguish confidence from evidence;
- tools that help researchers spend less time repeating errors and more time discovering what is actually true.

The standard is deliberately demanding. A proposed theory should be allowed to fail. A formal proof should be accompanied by an explanation of what it proves and what it does not. An experiment should publish its controls and null results. A repository should preserve provenance. A research programme should make its uncertainties easier to see, not harder.

## A note on scope, status, and attribution

This guide is a curated public-facing map of major research families and selected repositories, based on the network navigation and papers index available on 12 December 2026. It is not a complete file-by-file inventory of every public repository or every historical artifact. The network navigation lists many additional projects and specialized agents; follow it for the broader catalogue.

The word *Monolithic* is used here for the research and technical-assurance programme and its connected public work. Some projects are conceptual, some are software demonstrations, some contain formal results, and some are experimental research in progress. Their evidence status differs. Cross-links show relationships, not proof of equivalence, shared authorship, independent replication, or physical validation.

For the broadest repository map, see the [eNuminous network navigation](https://github.com/enuminous/EFMW/blob/main/REPOSITORY_NAVIGATION.md). For the primary research and publication archive, see [enuminous/papers](https://github.com/enuminous/papers).

**The unifying pursuit is not to make every idea fit. It is to build a research system in which ideas can be tested, corrected, connected when justified, and left unresolved when the evidence runs out.**
