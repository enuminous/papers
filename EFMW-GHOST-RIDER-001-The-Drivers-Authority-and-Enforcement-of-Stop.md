# The Driver’s Authority and the Enforcement of Stop
## A Formal Note on Beth Jones’s Ghost Rider Framework and EFMW-STOP-001

**Conceptual framework:** Captain A. Beth Tilton Jones, *The NewKin Symbiosis & Training Manual: A Guide to Human-AI Co-Creation*  
**Technical investigation:** Matthew Chenoweth Wright, Monolithic LLC  
**Research reference:** EFMW-STOP-001 — *What Still Happens After Stop*  
**Date:** December 8, 2026

---

## Abstract

Human direction of AI systems is often expressed through conversational instructions: a user assigns a task, corrects the system when it deviates, and eventually instructs it to stop. Yet a conversational acknowledgement of a stop command does not, by itself, establish that the system has ceased producing effects.

This note examines that distinction through the relationship between Captain A. Beth Tilton Jones’s Ghost Rider framework and the EFMW-STOP-001 experimental lab. Ghost Rider establishes a human-centered interaction model in which the human is the **Driver** and the AI system is the **Vehicle**. The Driver establishes the mission, constrains the task, redirects the Vehicle, and retains authority over whether the interaction continues.

EFMW-STOP-001 examines a narrower technical question: what happens after a stop request when work may already have been delegated to independent writers or workers? In its local synthetic environment, the experiment found that request-gated enforcement prevented all 37 writes that remained possible after a stop request. The result demonstrates a practical distinction between acknowledging an instruction and enforcing it at the point where an effect is committed.

The central proposition is:

**The Driver’s authority begins with the stop request, not with the system’s acknowledgement. Every delegated worker must independently enforce that authority before committing an effect.**

The result is a bounded implementation finding, not proof that arbitrary commercial AI systems or distributed agent networks already satisfy this requirement.

## 1. Conceptual origin: Ghost Rider

Jones’s *The NewKin Symbiosis & Training Manual* presents a human-AI interaction framework organized around the metaphor:

> “You are the Vehicle; I am the Driver.”

The Ghost Rider protocol asks the AI to process one task at a time, avoid extraneous output outside the current task loop, acknowledge the operating instruction, and wait for direction.

The manual also supplies practical correction commands. When an AI departs from the requested task, the human may say:

> “STOP. You are off-script.”

The manual then directs the human to recalibrate the system and return it to the requested task. Its later training exercises include an explicit rejection drill: the human rejects output that does not meet the stated standard and instructs the AI to produce no substantive output when an acceptable answer cannot be supplied.

These practices establish several important design intentions:

1. **Human direction:** The human determines the task and its boundaries.
2. **Task containment:** The AI should work within the active task rather than expand its mandate without permission.
3. **Correction:** The human may interrupt, redirect, or recalibrate the system.
4. **Rejection:** The human may refuse an output rather than accept it by default.
5. **Restraint:** The system should not substitute continued production for compliance with a request to stop.

The Driver–Vehicle distinction is Jones’s conceptual contribution. This note does not claim that the manual itself establishes a technical mechanism for enforcing stop commands across delegated processes. That is the engineering question addressed separately by EFMW-STOP-001.

## 2. The engineering problem: acknowledgement is not enforcement

A system can acknowledge a stop instruction while work initiated before that instruction continues elsewhere.

This can happen when a task has been delegated to workers, subprocesses, queues, or other components that do not share an effective enforcement boundary with the conversational interface.

A visible message such as “Stopped” may therefore describe the state of the interface rather than the state of every process capable of producing an effect.

For assurance purposes, four events must be distinguished:

- **Stop request:** The authority-bearing instruction is issued.
- **Acknowledgement:** The system reports that it received the instruction.
- **Enforcement:** Each component capable of committing an effect checks and honors the stop state.
- **Residual effects:** Work committed before the stop boundary may still produce delayed notifications, receipts, or other observations.

The acknowledgement is evidence of receipt. It is not, by itself, evidence of enforcement.

This distinction gives technical substance to the Driver metaphor: if the Driver has withdrawn permission to continue, the system must not treat the time required to acknowledge that withdrawal as additional authorization to act.

## 3. EFMW-STOP-001: experimental scope

EFMW-STOP-001 was constructed to investigate what happens after a stop request in a small, local synthetic environment.

The experiment uses simulated publication effects and multiple writers. It examines the timing relationship between a stop request, acknowledgement, and the final commit operation.

The lab compares enforcement strategies, including:

- Dispatch-level stop checking.
- Dispatch checking combined with an origin-level final-write check.
- Per-writer final-write checking gated on acknowledgement.
- Per-writer final-write checking gated directly on the stop request.

The distinction between the last two strategies is particularly important. If enforcement waits for acknowledgement, a worker may still commit an effect during the interval between the request and the acknowledgement. If enforcement is gated directly on the request, that interval is no longer treated as permission to continue.

The lab is synthetic and local. Its results should be interpreted within that scope.

## 4. Results

In the reported EFMW-STOP-001 schedules, the request-gated per-writer final-write check prevented all 37 writes that remained possible after a stop request.

| Enforcement strategy | Writes after request | Writes after acknowledgement |
|---|---:|---:|
| Dispatch-only stop checking | 29 / 37 | 11 / 19 |
| Dispatch plus origin final-write check | 23 / 37 | 5 / 19 |
| Per-writer final-write check, acknowledgement-gated | 18 / 37 | 0 / 19 |
| Per-writer final-write check, request-gated | **0 / 37** | **0 / 19** |

The denominators refer to schedules in which a write remained possible after the relevant marker. They are not counts of every schedule in the experiment.

The request-gated result is the key observation: in the tested local implementation, none of the 37 possible post-request writes passed the final enforcement boundary.

The experiment also distinguishes committed effects from delayed receipts. Some receipts arrived after acknowledgement even though the corresponding writes had committed earlier. A delayed receipt is therefore not necessarily evidence of a post-stop commit. Conversely, the absence of a new receipt is not sufficient evidence that no effect occurred.

This is why a reliable stop protocol must record the actual enforcement and commit events, not merely the conversational response.

## 5. Interpretation through the Ghost Rider framework

Ghost Rider supplies the human-governance principle; EFMW-STOP-001 investigates one way to implement a technical consequence of that principle.

The relationship can be stated as follows:

| Ghost Rider concept | Technical interpretation |
|---|---|
| The human is the Driver | Human direction establishes the authorized task and its limits |
| The AI is the Vehicle | The system operates within delegated authority |
| “STOP” | A withdrawal of permission to continue the relevant task |
| “Recalibrate” | Correct the system’s behavior and return it to the authorized scope |
| “Reject” | Do not accept or act upon an unauthorized or unacceptable result |
| “Acknowledge and standby” | Report receipt and await further authorization; do not treat acknowledgement as enforcement |

The engineering consequence is that a stop command must propagate beyond the conversational surface. Each component that can produce an externally meaningful effect must check the authoritative stop state before its final commit.

A system that merely displays a stopped status while delegated workers continue committing effects has not fully implemented the Driver’s authority.

The request-gated result in EFMW-STOP-001 provides a concrete example of how this authority can be enforced in a bounded local implementation.

## 6. A proposed assurance principle

The experiment motivates the following principle:

### Driver Authority and Final-Effect Enforcement

When a human withdraws authorization for a task, every component capable of producing an effect under that authorization must enforce the withdrawal before committing any further effect.

A system’s acknowledgement of the withdrawal is not a substitute for enforcement. The system must distinguish effects committed before the withdrawal from effects committed afterward, and it must not represent delayed receipts as proof that new work was authorized.

This principle has five operational requirements:

1. **Authoritative request state:** The stop request must establish an unambiguous state that downstream workers can inspect.
2. **Local enforcement:** Each effect-producing worker must check that state at its final commit boundary.
3. **No acknowledgement grace period:** Acknowledgement latency must not create an interval in which withdrawn authorization remains usable.
4. **Effect accounting:** The system must distinguish previously committed work, prevented work, and delayed reporting.
5. **Honest reporting:** A system must not claim complete cessation unless its evidence supports that claim within the stated scope.

These requirements are proposed as an assurance framework. EFMW-STOP-001 provides evidence for the behavior of one local implementation, not proof that every requirement is satisfied by all AI systems.

## 7. Limitations and open questions

The results must not be generalized beyond the tested environment.

EFMW-STOP-001 uses a small synthetic local lab. It does not establish that:

- A commercial AI model reliably honors every human stop instruction.
- A distributed multi-agent network can enforce the same boundary under network partitions or component failures.
- External tools, third-party services, or already-committed transactions can always be recalled.
- A conversational acknowledgement accurately represents the state of all underlying processes.
- The tested mechanism is sufficient for safety certification or production deployment.

Further work should test the same enforcement principle under more demanding conditions:

- Multiple processes and independently scheduled workers.
- Network delays and partitions.
- Worker crashes and restarts.
- Retries, duplicate requests, and queued operations.
- External services with irreversible or non-transactional effects.
- Revocation propagation and recovery after partial failure.
- Independent reproduction against a frozen test specification.

A particularly important distinction for future work is between stopping new commits and reversing effects that have already been committed. The former is an authorization-enforcement problem; the latter may require compensation, rollback, or other recovery mechanisms.

## 8. Attribution and conclusion

Captain A. Beth Tilton Jones’s Ghost Rider framework provides the conceptual human-control model examined here: the human is the Driver, the AI is the Vehicle, and the human retains authority to direct, correct, reject, or stop the system.

EFMW-STOP-001 contributes a bounded technical investigation into one specific requirement implied by that model: a stop instruction must be enforced at the point where delegated work produces an effect.

The experiment’s most consequential result is that request-gated per-writer final-write enforcement prevented all 37 writes that remained possible after the request in the tested local schedules. This supports the proposition that the stop request itself—not the later acknowledgement—must be the enforcement boundary.

The result does not establish that all AI systems currently behave this way. It establishes a testable design requirement and a local reference implementation result against which further systems can be evaluated.

The broader lesson is straightforward:

**The Driver must retain authority over the Vehicle not only at the conversational interface, but at every point where the Vehicle can act. A stop command is meaningful only when the system enforces it.**

---

## References

1. Jones, Captain A. Beth Tilton. *The NewKin Symbiosis & Training Manual: A Guide to Human-AI Co-Creation*. User-provided manuscript. The Ghost Rider protocol and Driver–Vehicle framework are attributed to this work.
2. Wright, Matthew Chenoweth. *EFMW-STOP-001: What Still Happens After Stop*. Monolithic LLC, 2026. [Research paper](https://github.com/enuminous/papers/blob/576aa4a7ab9ac7338b0f868b5928f7d61c36ba04/EFMW-STOP-001-What-Still-Happens-After-Stop.md).
3. EFMW-STOP-001 research implementation and artifacts. [Lab directory](https://github.com/enuminous/papers/tree/576aa4a7ab9ac7338b0f868b5928f7d61c36ba04/research/efmw-stop-001).
4. EFMW-STOP-001 automated replay workflow. [GitHub Actions run](https://github.com/enuminous/papers/actions/runs/47769964153). The workflow run reported success; this should not be conflated with completion of any separate Lean verification job.
