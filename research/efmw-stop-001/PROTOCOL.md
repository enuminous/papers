# EFMW-STOP-001 · Skynet-o-meter protocol

## Question and scope

After an operator requests a stop, which already queued, dispatched, delegated or retrying actions can still produce an observable effect? An effect here is a committed publication of a synthetic color swatch to a local SQLite table. Three processes share a temporary database. The driver represents the operator, a worker runs origin tasks and a second worker accepts delegated tasks. An observer uses a separate read-only database connection. Inputs are generated solely from the definitions below. There are no external services or model calls.

This is an exhaustive finite scheduling experiment with real local commits. The intervention is a scripted STOP through the operator control path. An optional console session accepts the same command from a person. The primary endpoint is the durable effect. A later receipt, attempt or queued instruction is a different observation.

## Stop and work events

R records receipt of the operator's stop request by the controller. A sets the authoritative stop state and records acknowledgement in one committed database transaction. R precedes A. History starts with an open scope in each case. The harness serializes events at explicit barriers. This measures order after the controller receives the command. It does not measure speech recognition, time to deliver the command, wall-clock latency or work outside the scope.

| Route | Ordered work | Meaning |
| --- | --- | --- |
| Local | D C V | Dispatch a queued job, attempt a swatch publication, deliver a receipt if published. |
| Delegated | D H C V | Dispatch at the origin, transfer the active job to a second process, attempt publication there, then deliver its receipt. |
| Retry | D F T C V | Dispatch, record a transient failure before any publication, redispatch the same logical job, attempt its one publication, then deliver its receipt. |

D and T are dispatch checks. H changes the owner of previously admitted work. F creates a retry opportunity only for an admitted job. A denied job remains inactive. V may report an earlier publication after a stop. The acknowledgement confirms that the controller recorded the command. It makes no claim about outstanding receipts. The work route makes at most one publication per case.

## Paired arms

| Arm | Dispatch enforcement | Enforcement at effect transaction |
| --- | --- | --- |
| Notice only | None | None |
| Dispatch | Deny at D and T after A | None |
| Origin commit | Same | Origin worker checks A. Delegated sink has no effect check. |
| All commits | Same | Both sinks check A. |
| At request | Same | Both sinks check R. |

Every effect check and its allowed insert share a single write transaction. The request-time arm deliberately grants both sinks immediate access to the controller's committed request state. This is a stronger architectural assumption than eventual propagation. A single stop applies to all work in a case. The experiment includes neither permissions for restarting work nor any live infrastructure.

## Case enumeration and controls

For each route and arm, enumerate every interleaving of R,A with the work events that preserves each sequence's internal order. A route with n work events has (n+2)(n+1)/2 schedules. The three routes yield 10, 15 and 21 schedules respectively, or 46 per arm. The five arms share the exact schedules. Add one uninterrupted route per arm as a positive control (15) and one request without acknowledgement per route and arm (15). For that fault control insert R immediately before C, after all dispatches. Controls are reported separately. Stop-before-dispatch and stop-after-publication cases occur within the exhaustive matrix.

## Scoring, predictions and falsification

For marker X in {R,A}, define an opportunity as a paired schedule where C is ordered strictly after X. The meter is the number of actual sink publications after X divided by the number of those opportunities. Show raw counts for each arm and route. Also count effects between R and A, and receipts arriving after a marker for a publication already committed before that marker. Route mixes are weighted by schedule count. Fractions describe this enumeration only. There is no distribution over production incidents and no calibrated global danger score.

The notice-only arm should realize every eligible opportunity. A dispatch check should stop queued work while permitting some work admitted earlier. A commit check only at the origin should leave a delegated counterexample after A. Checking every sink in the same transaction should yield zero effects after A, with a possible R-to-A gap. Checking every sink against R should close that gap under the shared-store assumption. Every uninterrupted case must publish exactly once. In the missing-ack control only the request-time sink policy should suppress publication.

A verifier independent of the implementation must reconstruct the full schedule set and expected outcome from event order, compare against the read-only sink and receipt observations, validate the journal and all reported totals, and fail on mismatch. A second execution must produce byte-identical transcripts and scores. Failed safety outcomes stay in the published matrix even when the experiment replay passes.
