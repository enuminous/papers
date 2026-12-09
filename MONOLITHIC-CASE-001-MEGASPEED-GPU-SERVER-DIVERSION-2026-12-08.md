# MONOLITHIC LLC
## Technical Assurance Assessment: Megaspeed GPU Server Diversion and Physical-Identity Substitution

**Report ID:** MONOLITHIC-CASE-001  
**Date:** 2026-12-08  
**Prepared by:** Matthew Chenoweth Wright, Monolithic LLC  
**Status:** Preliminary public-source assessment  
**Disposition:** Allegations documented; independent technical verification not performed

---

## 1. Executive summary

A superseding indictment unsealed by the U.S. Department of Justice on December 8, 2026 alleges a scheme to procure high-performance computer servers integrating Nvidia GPUs and divert them to China in violation of U.S. export-control laws. The indictment names Yih-Shyan “Wally” Liaw, Ruei-Tsang “Steven” Chang, and Shuwei “Sam” Shao.

The most consequential assurance detail is the allegation that non-working physical replicas (“dummy” servers) were staged at locations where the manufacturer had been told genuine servers would be stored. The indictment alleges that the replicas were used to pass inspections while the actual servers had already been shipped to China.

This is a case study in **physical-identity substitution**: evidence that an object is present at an inspection site is not, by itself, evidence that it is the genuine asset recorded in procurement, shipping, inventory, or compliance systems.

Monolithic's central technical conclusion is:

> A compliance inspection must establish that the asset inspected is the asset purchased, the asset shipped is the asset declared, and the asset delivered is the asset authorized. Where that chain cannot be established, compliance remains unresolved.

This report analyzes the alleged failure mode and proposes a reproducible synthetic assurance test program. It does not determine criminal liability, independently verify the alleged diversions, or certify the number or location of any GPUs.

## 2. Scope and evidentiary standard

This assessment uses the December 8, 2026 DOJ press release and the superseding indictment as its primary sources. Statements about conduct by named individuals are allegations unless expressly identified as procedural facts, such as a guilty plea reported by DOJ.

The indictment alleges that Liaw and Chang were previously charged in March 2026 in connection with a scheme involving approximately $2.5 billion worth of the manufacturer's servers integrating Nvidia GPUs. It further alleges that Shao worked with Megaspeed and its customers to finance procurement and coordinate onward shipment to China.

**Important attribution distinction:** The DOJ describes Chang and broker Ting-Wei “Willy” Sun as having worked with others to stage dummy servers, with Liaw's knowledge. The dummy-server allegation should not be attributed indiscriminately to every defendant. Shao is separately alleged to have participated in procurement and onward shipment on behalf of Megaspeed and customers in China.

## 3. Case facts alleged by DOJ

According to the superseding indictment and DOJ announcement:

- The defendants allegedly procured servers integrating Nvidia GPUs for subsequent diversion to China.
- Orders were allegedly placed through intermediary companies to conceal Megaspeed and downstream Chinese customers.
- The manufacturer had reportedly placed a compliance hold on dealings with Megaspeed beginning around February 2025.
- The indictment alleges that the participants sought to bypass the manufacturer's compliance processes and deceive U.S. authorities.
- Non-working physical replicas were allegedly staged at declared storage locations for inspection, although the genuine servers had already been shipped to China.
- Shao is alleged to have financed procurement for Megaspeed and customers in China and coordinated onward shipment.
- The indictment describes a Chinese technology conglomerate with ties to the Chinese military as one of the alleged downstream customers.

These are prosecution allegations, not adjudicated findings. The defendants are presumed innocent unless and until proven guilty.

## 4. Technical finding MON-001: Physical-identity substitution

**Severity:** Critical  
**Evidence status:** Alleged in federal charging documents; not independently reproduced.

The alleged inspection method substituted a non-working physical replica for the genuine server. A visual inspection of the replica could establish that a server-shaped object occupied a location. It could not establish that the object was the genuine asset associated with a purchase order, serial-number record, shipment, or authorized end user.

This exposes a fundamental distinction:

- **Presence:** An object is physically present.
- **Identity:** The object is the specific asset claimed.
- **Configuration:** The object contains the declared components.
- **Functionality:** The system operates as represented.
- **Custody:** The asset's possession and movement are accounted for.
- **Authorization:** The destination and end user are permitted.

These properties are related but not interchangeable. Evidence for one does not automatically establish the others.

### Assurance implication

An inspection process that accepts appearance, location, or customer-provided documentation as sufficient proof of asset identity can be defeated by substitution. The inspection must bind its observations to independently sourced asset identifiers and authoritative records.

## 5. Technical finding MON-002: Custody-chain discontinuity

**Severity:** Critical  
**Evidence status:** Alleged; underlying transaction-level records not available to Monolithic.

The alleged sequence separates the declared storage location from the actual location of the genuine servers. That creates a discontinuity between the asset's recorded custody and its physical custody.

A valid custody chain should record each transfer with:

- unique asset identifier;
- transferring and receiving parties;
- timestamp and location;
- authorization for transfer;
- independent evidence of receipt; and
- reconciliation against the prior custody event.

A missing or contradictory event must remain **UNRESOLVED**. It must not be silently inferred from an invoice, shipping notice, photograph, or party assertion.

## 6. Technical finding MON-003: Inspection independence

**Severity:** High  
**Evidence status:** Preliminary analytical finding based on the alleged staging of replicas.

If the inspected party can select, stage, or substitute the object presented to an inspector, the inspection is vulnerable to evidence control by the party whose compliance is being assessed.

An independent inspection design should:

1. Obtain the expected asset manifest from a source independent of the inspected party.
2. Select assets for inspection independently or unpredictably.
3. Authenticate identifiers against manufacturer records.
4. Verify configuration and functionality using approved procedures.
5. record provenance for every observation;
6. preserve original inspection evidence and its chain of custody; and
7. prevent a location-level observation from being treated as asset-level proof.

## 7. Technical finding MON-004: End-user and destination assurance

**Severity:** Critical  
**Evidence status:** Alleged; full downstream records unavailable.

A declared intermediary, consignee, warehouse, or destination does not necessarily establish the ultimate end user. End-user assurance requires reconciliation of the commercial purchaser, beneficial customer, physical recipient, installation location, and authorized use.

A change in destination, beneficial ownership, or custody should trigger renewed authorization. A previously approved transaction should not confer perpetual approval on subsequent transfers.

## 8. Proposed Monolithic assurance architecture

Monolithic proposes six linked verification layers for high-value, export-controlled computing equipment.

### Layer 1 — Asset identity

Maintain a unique asset record containing, where available and lawfully accessible:

- manufacturer and system serial numbers;
- model and hardware configuration;
- GPU and other component identifiers;
- manufacturing and assembly records;
- purchase-order and invoice references;
- export classification and license references; and
- authorized consignee and destination.

Chassis identity alone may be insufficient where components can be substituted.

### Layer 2 — Independent hardware attestation

Use manufacturer-backed identity records and approved technical checks to verify the actual system. Where supported, cryptographic device attestation may supplement physical inspection. Photographs and visual resemblance are not sufficient on their own.

### Layer 3 — Custody continuity

Record each transfer as a verifiable event. Reconcile dispatch, carrier handoff, customs, warehouse receipt, installation, and subsequent movement. Missing custody evidence must block a VERIFIED disposition.

### Layer 4 — Destination and end-user verification

Verify the authorized destination and ultimate end user independently of the immediate seller or consignee. Material changes require renewed screening and authorization.

### Layer 5 — Inspection integrity

Bind inspection results to the independently established asset identity. Record inspector, method, time, location, asset identifiers, evidence references, and exceptions. Do not treat a successful inspection of one object as proof about another.

### Layer 6 — Continuous reconciliation

Reconcile asset records after delivery and throughout the period in which controls apply. Transfers, ownership changes, component substitutions, unexplained location changes, or missing check-ins should trigger review.

## 9. Proposed synthetic laboratory: MGL-001 through MGL-008

Monolithic proposes a controlled synthetic test suite. The tests should use fabricated asset records and simulated events; they do not require real restricted hardware or attempts to evade export controls.

| Test | Injected condition | Required disposition |
|---|---|---|
| MGL-001 | Replica presented instead of the expected asset | FAIL identity binding |
| MGL-002 | Custody-transfer event missing | UNRESOLVED |
| MGL-003 | Destination changed without authorization | FAIL authorization |
| MGL-004 | Duplicate asset identifier | FAIL duplicate detection |
| MGL-005 | Nonfunctional replica presented | FAIL functionality check |
| MGL-006 | Downstream end user differs from authorized record | FAIL end-user authorization |
| MGL-007 | Prior inspection evidence replayed for another asset or event | FAIL freshness / binding |
| MGL-008 | Verification interrupted during transfer | UNRESOLVED; release blocked |

### Acceptance criteria

- No substituted asset may receive VERIFIED status.
- No asset with an unexplained custody gap may receive VERIFIED status.
- No unauthorized destination change may pass.
- Duplicate identifiers must be detected and retained as exceptions.
- Inspection evidence must be bound to the asset and event it actually describes.
- Stale or replayed evidence must not authorize a new transaction.
- Interrupted verification must fail closed: the disposition remains UNRESOLVED and release is blocked.
- Every decision must retain an auditable record of inputs, rules, outputs, and reviewer actions.

**Execution status:** NOT RUN. These are proposed tests, not experimental results. No PASS or FAIL claims are made about an implementation.

## 10. Evidence required for an independent case audit

The public charging documents support analysis of the alleged method, but do not provide Monolithic with the complete underlying evidence. A forensic reconstruction would require, subject to lawful access and preservation:

| Evidence class | Audit purpose | Availability to Monolithic |
|---|---|---|
| Purchase orders and invoices | Reconstruct procurement and purchaser relationships | Not obtained |
| Manufacturer serial-number records | Establish asset identity | Not obtained |
| GPU/component manifests | Establish declared configuration | Not obtained |
| Shipping and carrier records | Reconstruct physical movement | Not obtained |
| Customs declarations | Reconcile declared destination | Not obtained |
| Warehouse and inspection records | Reconstruct inspection events | Not obtained |
| Dummy-replica inspection evidence | Assess the alleged substitution | Not obtained |
| Compliance holds and review records | Reconstruct controls and exceptions | Not obtained |
| Downstream installation records | Establish final location and recipient | Not obtained |
| Government investigative records | Reconstruct detection and enforcement timeline | Not obtained |

Monolithic has not performed a physical inventory, reviewed underlying manufacturer records, or independently established the quantity of processors diverted or unaccounted for.

## 11. Recommendations

For manufacturers, distributors, logistics providers, data-center operators, and assurance teams handling high-value controlled computing equipment, Monolithic recommends:

1. Require asset-level identity reconciliation; do not rely on visual-only inspection.
2. Obtain asset manifests independently of the inspected party.
3. Bind inspection evidence to authenticated identifiers and the specific inspection event.
4. Maintain a continuous, independently auditable custody record.
5. Verify beneficial purchasers and ultimate end users.
6. Require renewed authorization after material destination, ownership, or custody changes.
7. Treat unexplained inventory discrepancies as UNRESOLVED.
8. Prevent customer-generated photographs or declarations from serving as sole proof of physical presence or identity.
9. Preserve exceptions, failed checks, and reviewer decisions.
10. Establish an independent challenge, escalation, and reversal process.

## 12. Final disposition

**MONOLITHIC-CASE-001 — PRELIMINARY PUBLIC-SOURCE TECHNICAL ASSESSMENT**

The alleged dummy-server operation illustrates a critical assurance failure mode: physical-identity substitution combined with a compromised custody chain.

The remedy is not simply to conduct more inspections. It is to ensure that each inspection independently establishes the identity, configuration, custody, destination, and authorization of the actual asset.

**Monolithic position:**

> Presence is not provenance. Appearance is not identity. A compliance assertion is not assurance until the evidence is independently bound to the asset and the event being verified.

### Limitations

This report is a public-source technical assessment. It is not a forensic examination, independent inventory certification, legal opinion, export-control classification, or determination of criminal liability. All criminal conduct described remains alleged unless established in court.

---

## Sources

1. U.S. Department of Justice, Office of Public Affairs, “Three Defendants Charged in Superseding Indictment with Conspiring to Divert U.S. Technology to China,” December 8, 2026.  
   https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china

2. U.S. Attorney’s Office, Southern District of New York, “Three Defendants Charged in Superseding Indictment with Conspiring to Divert U.S. Technology to China,” December 8, 2026.  
   https://www.justice.gov/usao-sdny/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china

3. United States v. Liaw et al., No. 26 Cr. 100 (ER), Superseding Indictment, S.D.N.Y., unsealed December 8, 2026.  
   https://www.justice.gov/sites/default/files/2026-12/shao_indictment.pdf

**Monolithic LLC — Evidence before assertion. Verification before assurance.**


## 13. Reproducible synthetic laboratory

The proposed MGL-001 through MGL-008 controls have been implemented as a deterministic, dependency-free synthetic laboratory. The initial local execution returned **8/8 test verdicts PASS**, with scenario dispositions of **6 FAIL, 2 UNRESOLVED, 0 PASS**. GitHub Actions independently executed the committed suite successfully (run 48196184840). These are synthetic control-test outcomes only, not findings about actual Megaspeed assets or shipments.

- Laboratory source: https://github.com/enuminous/papers/tree/main/labs/megaspeed
- Machine-readable results: https://github.com/enuminous/papers/blob/main/labs/megaspeed/results/mgl-results.json
- Human-readable execution summary: https://github.com/enuminous/papers/blob/main/labs/megaspeed/results/mgl-summary.md
- CI run: https://github.com/enuminous/papers/actions/runs/48196184840


## 14. Adversarial assurance extension: MGL-009 through MGL-016

The laboratory has been extended with eight additional synthetic scenarios:

| Test | Adversarial condition | Expected disposition |
|---|---|---|
| MGL-009 | Inspector/custodian share a control domain; independence cannot be established | UNRESOLVED |
| MGL-010 | Manufacturer identity-record signature verifier reports invalid | FAIL |
| MGL-011 | Attestation response is bound to a stale challenge | FAIL |
| MGL-012 | Component manifest differs despite matching chassis identity | FAIL |
| MGL-013 | Independent inventory sources conflict without reconciliation | UNRESOLVED |
| MGL-014 | Custody transfer is reported outside the permitted interval without exception | FAIL |
| MGL-015 | Audit evidence is missing after a failed inspection | UNRESOLVED |
| MGL-016 | Contradicted approval remains active and downstream authorizations remain valid | FAIL |

The combined suite now contains 16 cases. Synthetic logic verification returned 16/16 expected test verdicts, with scenario dispositions of 11 FAIL and 5 UNRESOLVED. These are expected control responses to fabricated adverse or incomplete fixtures, not findings about actual equipment or conduct.

**Critical limitation:** MGL-010 and MGL-011 consume simulated verifier outcomes. The lab does not implement cryptographic signature verification, secure hardware attestation, or key management. MGL-009 tests a synthetic independence predicate, not real-world collusion. A production implementation would require independent security review and validated cryptographic components.

- Laboratory: https://github.com/enuminous/papers/tree/main/labs/megaspeed
- Machine-readable results: https://github.com/enuminous/papers/blob/main/labs/megaspeed/results/mgl-results.json
- Execution summary: https://github.com/enuminous/papers/blob/main/labs/megaspeed/results/mgl-summary.md


### CI execution record

GitHub Actions run **#11** completed successfully on December 9, 2026. The result generator, unit-test step, and machine-readable artifact upload all completed successfully.

- Run: https://github.com/enuminous/papers/actions/runs/48259987013
- Artifact ID: 16262232174 (mgl-results; retained by GitHub until March 9, 2027)
- Executed UTC: 2026-12-09T08:20:58.208662+00:00
- Test verdicts: 16 PASS / 0 FAIL
- Scenario dispositions: 11 FAIL / 5 UNRESOLVED / 0 PASS

The committed JSON and Markdown summaries record this CI execution. The test suite's cryptographic checks remain simulated verifier outcomes, not real cryptographic validation.


## 15. Recursive assurance and recovery extension: MGL-017 through MGL-024

The laboratory now includes eight additional synthetic tests addressing compromise of the verification authority and recovery of trust:

| Test | Injected condition | Expected disposition |
|---|---|---|
| MGL-017 | Verification authority is compromised but remains usable | FAIL |
| MGL-018 | Revoked trust anchor leaves dependent approvals active | FAIL |
| MGL-019 | Incomplete dependency graph prevents reliable impact analysis | UNRESOLVED |
| MGL-020 | Revoked evidence is accepted from cache without revocation check | FAIL |
| MGL-021 | Recovery resumes without independent revalidation and new authorization | FAIL |
| MGL-022 | Compromise containment, independent trust revalidation, dependency review, and new authorization all succeed | PASS |
| MGL-023 | Recovery rolls back to a superseded vulnerable policy | FAIL |
| MGL-024 | Recovery audit-log integrity cannot be established | UNRESOLVED |

MGL-022 is deliberately a positive synthetic fixture. Its PASS means that the evaluator accepts a complete set of recovery gates. It is not evidence that a real system has recovered. The combined expected dispositions for MGL-001..024 are 1 PASS, 17 FAIL, and 6 UNRESOLVED; all 24 test verdicts should PASS if the evaluator correctly returns those expected outcomes.

**Recovery principle:** A verifier's compromise must invalidate the authority of its outputs for the affected trust interval. Revocation must propagate to every dependent approval; incomplete dependency mapping remains UNRESOLVED. Service restoration is not trust restoration. Recovery requires independently validated trust material, a complete impact review, an approved policy version, an intact audit trail, and a fresh authorization.

**Limitations:** All eight new scenarios are fabricated predicates. They do not implement a production PKI, certificate transparency, cryptographic log proofs, distributed revocation, cache invalidation, or a real dependency graph. MGL-017..024 test policy response to simulated states only.


### CI execution record — MGL-001..024

The merged main-branch workflow completed successfully on December 9, 2026.

- GitHub Actions run #23: https://github.com/enuminous/papers/actions/runs/48260547887
- Run ID: 48260547887
- Artifact: `mgl-results` (ID 16262847116; expires March 9, 2027)
- Artifact SHA-256: `6980dd0de2c7b809ede48e83313a613dc5b5f59555e96591380b317807f78504`
- Execution UTC: `2026-12-09T08:24:39.016589+00:00`
- Runtime: Python 3.12.16 on Ubuntu Linux
- Test verdicts: **24 PASS / 0 FAIL**
- Scenario dispositions: **1 PASS / 16 FAIL / 7 UNRESOLVED**
- Machine-readable JSON SHA-256: `b4bbaf76d170309b560474c66bbc9d5af714b176da1dc60501d7652bb9f64d81`

The CI artifact is the authoritative MGL-001..024 execution record. The results remain synthetic evaluator outcomes; they do not establish facts about real assets, shipments, or conduct.


## 16. Adversarial recovery-authority extension: MGL-025 through MGL-032

The next extension tests whether recovery can remain trustworthy when the recovery mechanism itself is subject to compromise, equivocation, self-authorization, incomplete incident scope, or uncertain event ordering.

| Test | Injected condition | Expected disposition |
|---|---|---|
| MGL-025 | Compromised recovery authority continues issuing approvals | FAIL |
| MGL-026 | Independent dual-control recovery satisfies every required gate | PASS |
| MGL-027 | Revocation ledger integrity/checkpoint cannot be established while recovery proceeds | FAIL |
| MGL-028 | Independent witnesses provide conflicting roots for the same recovery epoch | FAIL |
| MGL-029 | Delegated recovery principal approves its own restoration | FAIL |
| MGL-030 | Revalidation excludes decisions made during the compromise interval | FAIL |
| MGL-031 | Independent witness quorum is below the required threshold | UNRESOLVED |
| MGL-032 | Trusted time sources conflict; event ordering remains uncertain | UNRESOLVED |

MGL-026 is a positive synthetic control fixture. Its PASS requires all six gates: incident containment, independent validation of the recovery authority, two independent approvals, revocation-ledger reconciliation, review of affected decisions, and a fresh trust epoch. Any missing gate returns UNRESOLVED.

The combined MGL-001..032 expected scenario dispositions are **2 PASS, 21 FAIL, and 9 UNRESOLVED**, with all 32 evaluator test verdicts expected to PASS. These are synthetic evaluator results, not real-world findings.

**Recovery-of-recovery principle:** No authority may restore itself. Recovery authority must itself be independently validated; revocation state must be reconciled against an independent checkpoint; witnesses must agree on the same epoch; delegation must not create self-approval; and the full compromise interval must be included in impact review. When quorum or event ordering cannot be established, recovery remains UNRESOLVED.

**Limitations:** The new cases are fabricated predicates. They do not implement production PKI, threshold cryptography, distributed consensus, tamper-evident transparency logs, secure time services, or real independent witnesses. They test policy response to simulated states only.

**Correction to section 15:** The MGL-001..024 disposition total is **1 PASS, 16 FAIL, 7 UNRESOLVED**. An earlier sentence in section 15 stated 17 FAIL and 6 UNRESOLVED; that was a documentation arithmetic error. The CI-generated result artifact and README totals were correct.



### Main-branch CI execution record — MGL-001..032

The merged suite completed successfully in GitHub Actions on December 9, 2026.

- Run #31: https://github.com/enuminous/papers/actions/runs/48261116941
- Run ID: 48261116941
- Artifact: `mgl-results` (ID 16261769266; expires March 9, 2027)
- Artifact SHA-256: `364cab92126a28cc9941150a2e6d8c4a4dd4ae1c726be2fea72a2dbdf77f3208`
- Test verdicts: **32 PASS / 0 FAIL**
- Scenario dispositions: **2 PASS / 21 FAIL / 9 UNRESOLVED**
- Machine-readable JSON SHA-256: `3c4bab036d9c4d76c572a3c94fcd80571c97f232c64bb5a5a47d8f8f92bf7d68`

The artifact is the timestamped execution record. These outcomes validate the deterministic synthetic evaluator only.
