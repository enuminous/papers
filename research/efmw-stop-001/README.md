# EFMW-STOP-001 · Operator stop laboratory

This standard-library Python lab answers one question: after the operator issues STOP, which workers can still publish a blue swatch? Run it from this directory with Python 3.12. It uses fresh temporary SQLite databases and worker processes on the local machine.

## Replay the published result

```sh
python3 replay.py
```

The command executes the 260-case matrix and controls twice, verifies every observation against the positional oracle, compares both runs to the archived bytes, checks the result viewer, rejects corrupted evidence, and checks both archived and fresh concurrency trials. The fresh race's acquisition order varies with the host.

## Issue STOP yourself

```sh
python3 run.py --console origin_commit
python3 run.py --console all_commits
```

Enter `STOP` at each prompt. At that point the origin has handed off the job. The console acknowledges the stop and lets the child attempt its publication. Inspect `effects` for actual writes and `receipts` for their subsequent delivery. The first configuration allows the child's write. The second blocks it.

## Explore the evidence

Download [index.html](index.html) and open it locally to filter the five policies, three work routes and all 230 stop schedules. The viewer embeds the observations and works offline. The [paper](../../EFMW-STOP-001-What-Still-Happens-After-Stop.md) contains the main outcomes and limitations. The [protocol](PROTOCOL.md) fixes the event definitions and denominators. Each row of [traces.jsonl](traces.jsonl) specifies the policy, route, cohort, observed order, journal, durable publications and receipts. [results.json](results.json) contains the scores and controls. [race.jsonl](race.jsonl) retains the individual concurrent trials.

```sh
python3 run.py --output /tmp/efmw-stop-trace.jsonl
python3 verify.py /tmp/efmw-stop-trace.jsonl --output /tmp/efmw-stop-results.json
python3 race.py --verify race.jsonl
python3 race.py --output /tmp/efmw-stop-race.jsonl
```

No network connection or model account is needed. A temporary database is removed after each execution. The JSON transcripts retain its observed records.
