# ORION: A World Taking Shape — Inside the Game's Pre-Alpha

**14 December 2026**  
**Architecture and narrative:** A. Beth Jones / TGS:ATE  
**Software integration:** Monolithic LLC  
**Development status:** Local pre-alpha; not a production multiplayer game.

ORION is beginning to move from an extensive design and source archive into something that can be explored as software. The current project is best understood as a developing world-system with two related experiences: an introductory sandbox and a separate, broader local platform preview. Both now share a canonical engine entry point, while retaining distinct progression and save boundaries.

That distinction matters. ORION is not being presented as a finished massively multiplayer online game, nor as a complete implementation of every idea in its archive. It is a pre-alpha: a working, testable foundation whose rules, journeys and interfaces are being integrated in stages.

## Two experiences, one developing engine

The player-facing introductory sandbox follows a deliberately constrained route:

1. The ORION Global Project landing page introduces the larger vision.
2. The player enters the Singularity Room.
3. UIAR introduces its four device concepts: watch, earpiece, glasses or lenses, and pod.
4. Orion's Guide to the Galaxy opens as a searchable encyclopedia of recovered lore and definitions.
5. The player enters one KRION tutorial room, where five practices introduce the relationship between Kronos and Orion.

The five practices are First Breath, Disturbance, Sustained Balance, Purposeful Imbalance (with a kinetic or flow choice), and Mastery. Players gather potential, direct a current, carry out a visible intent and meditate to integrate. An incomplete attempt can be reconsidered and retried without losing integrated progress.

This is an introduction, not the entire world. The sandbox does not open every destination described in the broader ORION vision. In particular, Elder's Garden is the ancestral tree associated with opening ceremonies and the real game tutorials; it is not a destination in this introductory sandbox.

Alongside it sits a separate local platform preview. Its progression is broader:

**Engine → Singularity → Elder's Garden → Playground → Ascent or Chronicles → ORION's Gate.**

The platform preview brings multiple world systems into one persistent local experience. The two routes are related, but completing the introductory sandbox does not grant access, credentials or authority in the separate platform preview. Their save histories remain separate.

## What can be explored in the platform preview?

The unified engine record describes a substantial set of local executable systems:

- **Engine and home:** ordered navigation, character nodes, training, meditation, energy redistribution, KRION practice and a searchable Guide.
- **UIAR:** interchangeable device renderings, a simulated safety gate, Raw Feed, location views and a local glossary.
- **Elder's Garden:** cultivation, crop cycles, environmental recovery, micro-worlds, sanctuary and safe return.
- **Playground:** arena movement and elemental practice, Zoo morph encounters, triad defense, an ECHOSpiral detour, a Second Apple sequence, route patterns and a schematic workshop.
- **Ascent:** lessons, a sample assessment with three routes, a mastered-node forge, a Hidden Key and safe meditation.
- **Chronicles:** Port Sable, character species, a Modular Altar, resource cycles, creature handling, companion outcomes, portals, construction and recovery.
- **Dragon dominion:** species selection, training and locks, earned seeds, star claims, incubation and hatching, travel gates, orbital exploration, a local lobby and further ability missions.
- **ORION's Gate:** evidence trials, clustered evidence, local council choices, explicit human approval, rework and a mock eligibility check.

These are implemented as local software systems and simulations. Their presence in the preview should not be confused with a live online world or with real-world authority. For example, local council choices are fictional game decisions, not independently obtained votes or civic permission. The mock Governor eligibility check does not actuate a real office or external system.

## The role of UIAR

UIAR is presented as optional, removable assistive technology within the ORION design. The current software provides simulated device interfaces and local demonstrations; it does not connect to physical wearables, collect biometrics or operate as a deployed autonomous agent.

That boundary is important to the project's development approach: a concept can be represented in an interface before its real-world hardware, safety, governance or deployment questions have been solved. The pre-alpha makes some of those ideas inspectable without pretending the production systems already exist.

## Built to be inspected, not merely imagined

The project has a canonical browser entry module, `orion-engine.mjs`, shared by the sandbox and platform preview. The integration work brings the source-backed rules, KRION practice engine and archive together, while composing the platform's world systems into a persistent local state.

The repository includes deterministic engine tests and UI tests that exercise event handlers through a DOM fixture. The recorded full journey includes thousands of training actions, character locks, morph nodes, platform stages and Gate trials. A resource shortage encountered during one test was resolved by gathering the required materials in the simulation—not by removing the resource gate.

These are meaningful engineering checks, but their scope should be described precisely. A deterministic test is not the same as broad human playtesting, full browser-rendering validation, production load testing or independent verification of every source document. The archived Lean material has not been fully kernel-replayed, and a complete individual review of all 4,180 archived source files remains outstanding.

## What pre-alpha means here

The current build is intentionally bounded. It does not claim:

- actual multiplayer hosting or production accounts;
- a production MMO or complete 3D online world;
- accredited schooling or a deployed educational service;
- biometric acquisition or real wearable hardware;
- real-money transactions;
- live autonomous agents or external execution;
- a complete novel campaign or implementation of every archived proposal.

The platform also has finite local limits, and its journal is replayed through the local reducer rather than authenticated server state. Historical proposals and unresolved contradictions are not automatically activated as gameplay.

The introductory sandbox and platform preview can be run locally using the repository's instructions. The sandbox is available as a public browser experience; the separate platform preview is also linked from the repository. The code, source ledger and integration notes provide a way to inspect what is implemented and what remains open.

- [ORION introductory sandbox](https://enuminous.github.io/Orion-Game/)
- [Separate platform preview](https://enuminous.github.io/Orion-Game/platform/)
- [ORION-Game source repository](https://github.com/enuminous/Orion-Game)
- [Unified engine integration record](https://github.com/enuminous/Orion-Game/blob/main/docs/UNIFIED_ENGINE.md)
- [Governing sandbox sequence and open source questions](https://github.com/enuminous/Orion-Game/blob/main/docs/SANDBOX_SEQUENCE.md)

## Authorship, collaboration and what comes next

ORION's architecture and narrative are attributed to A. Beth Jones / TGS:ATE. Monolithic LLC is responsible for software integration and technical implementation. Keeping those roles explicit is part of keeping the project legible: implementation work does not rewrite the origin of the architecture, and a link between a design concept and an executable prototype does not by itself prove that every proposed rule has been validated.

The next stage is not to declare the world complete. It is to keep reconciling implementation against the source material, make unresolved decisions visible, test the systems that have been built, and obtain review where the design or evidence requires it. The introductory route must remain faithful to its approved scope; new destinations and mechanics should not be inferred from silence.

ORION is now more than a collection of descriptions and mockups: it has a shared engine, an ordered introductory experience, and a broader local platform preview with many interacting systems. But it is still pre-alpha. That is not a disclaimer to hide at the bottom. It is the most accurate description of the work—and an invitation to explore what is already real while helping distinguish it from what is still being built.

---

**Project status note:** This article describes the repository state and integration record available on 14 December 2026. Features, tuning and source reconciliation may change as the pre-alpha develops. See the linked repository for the current implementation and test evidence.
