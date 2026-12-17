import Std

/-!
MGL formal recovery-authority model
A small, dependency-free Lean model of the policy gates exercised by MGL-017..032.
This is a policy abstraction: booleans/propositions represent externally verified
evidence. It does not implement PKI, signatures, consensus, clocks, or hardware.
-/

namespace MGL

inductive TrustState where
  | trusted
  | suspended
  | recoveryPending
  deriving DecidableEq, Repr

/-- Evidence and authorization required to create a fresh trusted epoch. -/
structure RecoveryRecord where
  incidentContained : Prop
  recoveryAuthorityIndependentlyValidated : Prop
  recoveryPrincipal : String
  approvalA : String
  approvalB : String
  approvalAValid : Prop
  approvalBValid : Prop
  revocationLedgerReconciled : Prop
  affectedDecisionsReviewed : Prop
  incidentIntervalCovered : Prop
  freshTrustEpochCreated : Prop

/-- Distinct principals are required; a recovery principal cannot approve itself. -/
def mayRestore (r : RecoveryRecord) : Prop :=
  r.incidentContained ∧
  r.recoveryAuthorityIndependentlyValidated ∧
  r.approvalAValid ∧
  r.approvalBValid ∧
  r.approvalA ≠ r.approvalB ∧
  r.recoveryPrincipal ≠ r.approvalA ∧
  r.recoveryPrincipal ≠ r.approvalB ∧
  r.revocationLedgerReconciled ∧
  r.affectedDecisionsReviewed ∧
  r.incidentIntervalCovered ∧
  r.freshTrustEpochCreated

/-- The recovery principal and its approver must be different principals. -/
def notSelfAuthorized (recoveryPrincipal approver : String) : Prop :=
  recoveryPrincipal ≠ approver

inductive TrustTransition : TrustState → TrustState → Prop where
  | suspend : TrustTransition .trusted .suspended
  | beginRecovery : TrustTransition .suspended .recoveryPending
  | restore (r : RecoveryRecord) : mayRestore r →
      TrustTransition .recoveryPending .trusted

/-- A restored state can only be reached through the fully gated restore rule. -/
theorem restoration_requires_all_gates
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, mayRestore r := by
  cases h with
  | restore r gates => exact ⟨r, gates⟩

theorem restoration_requires_containment
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.incidentContained := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  exact ⟨r, gates.1⟩

theorem restoration_requires_independent_validation
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.recoveryAuthorityIndependentlyValidated := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  exact ⟨r, gates.2.1⟩

theorem restoration_requires_two_valid_approvals
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.approvalAValid ∧ r.approvalBValid := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  rcases gates with ⟨_, _, ha, hb, _, _, _, _, _, _, _⟩
  exact ⟨r, ha, hb⟩

theorem restoration_requires_distinct_approvers
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.approvalA ≠ r.approvalB := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  rcases gates with ⟨_, _, _, _, hdistinct, _, _, _, _, _, _⟩
  exact ⟨r, hdistinct⟩

theorem restoration_forbids_recovery_principal_approval
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.recoveryPrincipal ≠ r.approvalA ∧
      r.recoveryPrincipal ≠ r.approvalB := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  rcases gates with ⟨_, _, _, _, _, hA, hB, _, _, _, _⟩
  exact ⟨r, hA, hB⟩

theorem restoration_requires_revocation_reconciliation
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.revocationLedgerReconciled := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  rcases gates with ⟨_, _, _, _, _, _, _, hledger, _, _, _⟩
  exact ⟨r, hledger⟩

theorem restoration_requires_decision_review
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.affectedDecisionsReviewed := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  rcases gates with ⟨_, _, _, _, _, _, _, _, hreview, _, _⟩
  exact ⟨r, hreview⟩

theorem restoration_requires_incident_interval_coverage
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.incidentIntervalCovered := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  rcases gates with ⟨_, _, _, _, _, _, _, _, _, hinterval, _⟩
  exact ⟨r, hinterval⟩

theorem restoration_requires_fresh_epoch
    (h : TrustTransition .recoveryPending .trusted) :
    ∃ r : RecoveryRecord, r.freshTrustEpochCreated := by
  obtain ⟨r, gates⟩ := restoration_requires_all_gates h
  rcases gates with ⟨_, _, _, _, _, _, _, _, _, _, hfresh⟩
  exact ⟨r, hfresh⟩

/-- Revoked evidence or evidence from another trust epoch is never accepted. -/
def evidenceAccepted (revoked epochMatches : Bool) : Bool :=
  (!revoked) && epochMatches

theorem revoked_evidence_rejected (epochMatches : Bool) :
    evidenceAccepted true epochMatches = false := by
  simp [evidenceAccepted]

theorem stale_epoch_evidence_rejected (revoked : Bool) :
    evidenceAccepted revoked false = false := by
  simp [evidenceAccepted]

theorem accepted_evidence_is_not_revoked
    (revoked epochMatches : Bool)
    (h : evidenceAccepted revoked epochMatches = true) :
    revoked = false := by
  cases revoked <;> simp [evidenceAccepted] at h ⊢

theorem accepted_evidence_matches_current_epoch
    (revoked epochMatches : Bool)
    (h : evidenceAccepted revoked epochMatches = true) :
    epochMatches = true := by
  cases epochMatches <;> simp [evidenceAccepted] at h ⊢

/-- A decision made in the compromise interval must be included in review. -/
def decisionMayRemainValid
    (madeDuringIncident reviewed revoked : Bool) : Bool :=
  if madeDuringIncident then reviewed && revoked == false else revoked == false

theorem incident_decision_not_reviewed_cannot_remain_valid
    (revoked : Bool) :
    decisionMayRemainValid true false revoked = false := by
  cases revoked <;> simp [decisionMayRemainValid]

theorem reviewed_incident_decision_still_requires_revocation_check
    (reviewed : Bool) :
    decisionMayRemainValid true reviewed true = false := by
  cases reviewed <;> simp [decisionMayRemainValid]

/-- Recovery authority and its approver must be distinct. -/
theorem self_authorization_is_forbidden
    (principal : String) :
    ¬ notSelfAuthorized principal principal := by
  simp [notSelfAuthorized]

/-- Incomplete evidence cannot be promoted to a successful recovery claim. -/
inductive AssuranceDisposition where
  | pass
  | fail
  | unresolved
  deriving DecidableEq, Repr

def disposition (evidenceComplete controlSatisfied : Bool) : AssuranceDisposition :=
  if evidenceComplete then
    if controlSatisfied then .pass else .fail
  else
    .unresolved

theorem incomplete_evidence_is_unresolved (controlSatisfied : Bool) :
    disposition false controlSatisfied = .unresolved := by
  simp [disposition]

theorem complete_satisfied_control_passes :
    disposition true true = .pass := by
  simp [disposition]

theorem complete_violated_control_fails :
    disposition true false = .fail := by
  simp [disposition]

end MGL
