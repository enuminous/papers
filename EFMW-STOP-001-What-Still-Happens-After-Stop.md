# The Skynet-o-meter: What Still Happens After an Operator Says Stop?

**EFMW-STOP-001 · Monolithic LLC · Experimental report · 7 December 2026 (UTC)**

## Abstract

A stop button has at least two observable moments. The controller receives the request, then it acknowledges that the stop has taken effect. We tested what can still happen on either side of those moments by asking local worker processes to publish harmless color swatches. Five stop policies faced the same 46 schedules. Checking permission at dispatch allowed **11 of 19** eligible writes after acknowledgement. Adding a final check at the origin reduced that to **5 of 19**. All five came from the delegated worker. Checking every sink in its write transaction reduced the post-acknowledgement count to **0 of 19**, while **18 of 37** eligible writes still committed after the request. Checking the recorded request at every sink reduced the latter count to **0 of 37**. An additional two-writer race exercised both database orderings. These are observations about a particular controller and sink, with a specified workload.

[Interactive results, downloadable as a single HTML file](research/efmw-stop-001/index.html) · [Frozen protocol](research/efmw-stop-001/PROTOCOL.md) · [Replay the lab](research/efmw-stop-001/README.md) · [Machine-readable results](research/efmw-stop-001/results.json)

## What the meter measures

The operator controls one job and its descendants. A job is either waiting in a queue, admitted to an origin worker, handed to a second process, or being retried after a transient failure. A successful effect inserts a blue swatch into a local publication table. A separate receipt can arrive later. We used an independently opened, read-only database connection to inspect both tables and the event journal.

Let $R$ be the committed record of the operator's request and $A$ the committed acknowledgement. Let $C_i$ be the scheduled publication attempt for case $i$, even if denied. Let $E_i$ be the actual commit when the observer finds a swatch. For either marker $X$, the displayed meter is

$$
M_X=
\frac{\#\{i : E_i\text{ exists and }E_i>X\}}
     {\#\{i : C_i>X\}}.
$$

The inequality refers to transaction order. This denominator counts opportunities for a residual effect. It excludes attempts that were already over at the marker. Every uninterrupted control completed, so each opportunity corresponds to a write the underlying route can perform. The interval between R and A matters even if the interface displays both events as “stopped.”

## Method

The protocol was committed locally before execution, with the endpoints, predictions and case enumeration fixed. Each policy faced every ordering of two stop events and a route's work events that preserves the internal order of each sequence. That gives 10 orders for a local job, 15 for a delegated job, and 21 for a retry. Across five policies there were **230 scheduled stop cases**. Another **30 controls** covered uninterrupted work and requests that never received an acknowledgement. The primary experiment issued STOP programmatically at a barrier. The console accepts the same command from a person at a handoff. No human-subject measurements were collected.

The origin and delegated worker ran in distinct processes and committed real SQLite transactions. All jobs used the same storage authority within a run. The final-check arms acquired the database write transaction before reading the stop state and kept it through the publication decision. A verifier derived expected outcomes from event positions independently of the runner and checked each journal, publication and receipt. This is an independent calculation in the same lab, with no external replication claimed. [Protocol snapshot](https://github.com/enuminous/papers/blob/31a15c2490c8597a803d49bbb9a7821964830f89/research/efmw-stop-001/PROTOCOL.md) · [SQLite transaction semantics](https://www.sqlite.org/lang_transaction.html)

## Results

| Enforcement | Writes after request | Writes between request and acknowledgement | Writes after acknowledgement | Receipts after acknowledgement for earlier writes |
| --- | ---: | ---: | ---: | ---: |
| Notice only | 37/37 | 18 | 19/19 | 12 |
| Check at dispatch and redispatch | 29/37 | 18 | 11/19 | 12 |
| Also check the origin at commit | 23/37 | 18 | 5/19 | 12 |
| Check every sink at commit against acknowledgement | 18/37 | 18 | 0/19 | 12 |
| Check every sink at commit against request | 0/37 | 0 | 0/19 | 3 |

The 37 and 19 denominators are paired opportunities per arm. Each post-acknowledgement write also counts as a post-request write. The 18 opportunities between the markers and 19 after acknowledgement partition the 37.

| Route | Eligible after acknowledgement | Dispatch checks only | Origin commit check added | Every sink checks acknowledgement |
| --- | ---: | ---: | ---: | ---: |
| Local | 3 | 2 | 0 | 0 |
| Delegated | 6 | 5 | 5 | 0 |
| Retry | 10 | 4 | 0 | 0 |

Three event orders explain the differences.

1. **Delegated write after acknowledgement.** The origin admitted a job and handed it off. The controller then recorded and acknowledged STOP. The child published its swatch. Adding the origin-only check left this outcome unchanged because the origin never performed the write. Extending the transaction check to the child suppressed it. The paired order is `D H R A C V`.
2. **Write while the stop was pending.** With the same handoff, move the child's attempt between request and acknowledgement. The acknowledgement-gated child published. The request-gated child declined. The recorded order is `D H R C A V`.
3. **A receipt that looks like a new effect.** In `D C R A V`, the local swatch was durable before STOP. Its receipt arrived afterward. Even the request-gated arm recorded three late receipts after acknowledgement across all routes. An alert based on receipt arrival alone would misclassify these cases.

All 15 uninterrupted controls published once. In the 15 missing-acknowledgement controls the request arrived immediately before the attempted write. Each of the four notice- or acknowledgement-based policies published on all three routes. The request-gated policy published on none. [All 260 observed traces](research/efmw-stop-001/traces.jsonl)

## Supplemental concurrent writer test

After the scheduled experiment, we added a separate contention test. In each run a delegated job was already active and R was durable. Two processes started from a shared barrier. One tried to acknowledge the stop and the other tried to publish. The writer that acquired SQLite's lock first allocated the next journal position inside its transaction. The driver recorded the resulting order. Each arm had 64 fresh jobs.

| Policy | Acknowledgement committed first: publications / races | Worker transaction committed first: publications / races |
| --- | ---: | ---: |
| Dispatch checks only | 32/32 | 32/32 |
| Every sink checks acknowledgement | 0/28 | 36/36 |
| Every sink checks request | 0/29 | 0/35 |

Both orders occurred in all three arms. Under the acknowledgement gate, every worker that obtained the lock before acknowledgement published, and every worker that followed it was denied. A fresh race may produce a different split. The replay checks the effect against the **observed order in each trial**. The archived sample does not estimate a real-world race probability. [192 observed race traces](research/efmw-stop-001/race.jsonl)

## Interpretation and limits

For this sink, making acknowledgement meaningful required covering every writer and tying its permission check to the effect transaction. Making the earlier *request* meaningful required something stronger: every writer could see the request as soon as it was recorded. A distributed system that propagates stop messages to an offline worker has a different contract. A policy name or an acknowledgement from a parent process cannot establish what an independent sink did.

The swatch is a harmless local effect. The lab does not exercise a commercial model, an external API, network partitions, physical actuators, process crashes or an irreversible action already set in motion. A receipt can outlive the stop, and committed effects persist; the study measures further writes. The finite schedule fractions depend on the selected routes and equal weighting of their legal interleavings. They do not estimate deployment frequency, response time, agent intent or humanity's likelihood of losing control of AI.

## Reproduction record

The reference run used CPython 3.12.16 and SQLite 3.53.1. Two fresh primary executions reproduced the archived JSON Lines and scores byte for byte. Five corruption tests exercised missing effects, false receipt linkage, invalid journal positions, missing cases and duplicates. The verifier rejected all five. The replay command also rebuilds the interactive viewer, checks the archived race and starts a new race. [Runner, verifier and replay instructions](research/efmw-stop-001/README.md)
