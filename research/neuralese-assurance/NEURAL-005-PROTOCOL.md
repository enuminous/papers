# NEURAL-005 — Emergent Protocol Formation and Compositional Generalization

**Status:** exploratory synthetic experiment executed locally; independent CI replay pending.  
**Question:** Can independently initialized sender–receiver agents, given no vocabulary or hand-authored message semantics, learn a continuous communication channel that generalizes to unseen combinations of attributes?

## Design

- Each object has four binary attributes; the universe contains all 16 possible combinations.
- Four combinations (IDs 3, 5, 10, 12) are withheld as target objects during training. The other 12 are eligible training targets.
- A sender maps the four-bit target to an eight-dimensional continuous vector using a randomly initialized neural network.
- A receiver sees that vector and four candidate objects and selects the matching target.
- Sender and receiver are jointly optimized. No tokens, attribute-to-coordinate mapping, vocabulary, or fixed encoder is supplied.
- Five independently initialized pairs are trained for 1,200 updates each, batch size 128.

## Measurements

1. Seen-target referential accuracy.
2. Held-out-target referential accuracy.
3. Held-out accuracy with the message replaced by zero.
4. Held-out accuracy with messages shuffled across trials.
5. Linear attribute-probe accuracy: fit a least-squares decoder on messages for the 12 seen combinations and test its four attribute predictions on the four held-out combinations. Held-out labels are not used to fit the probe.

Zero and shuffled controls are diagnostic, not guaranteed chance-level baselines: the receiver can retain candidate priors, and shuffled messages may still carry generic information about the small held-out set.

## Exploratory gates

- Mean seen accuracy ≥ 0.90.
- Mean held-out accuracy ≥ 0.80.
- Held-out intact minus zero-message accuracy ≥ 0.20.
- Held-out linear-probe attribute accuracy ≥ 0.90.

Passing these gates warrants the label **candidate emergent compositional protocol in this synthetic task** only. It does not prove natural language, human-like semantics, general reasoning, consciousness, or interoperability between independently trained pairs.

## Reproduction

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python run_neural005.py --seeds 5 --steps 1200 --batch-size 128 --seed-base 41 --output NEURAL-005-results.json
```

Re-run the exact command before treating the committed exploratory result as independently reproduced.
