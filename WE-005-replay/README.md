# WE-005 replay

This directory archives the two Python programs and the original WE-004 numerical witness used in WE-005. The witness is zlib-compressed and base64-encoded to permit text-only GitHub upload. Decode it losslessly before running. Generated CSV and JSON results are recreated by the scripts; they are not all separately committed here.

From this directory, use Python 3 with NumPy 2.3.5 and SciPy 1.17.0 (the local replay versions). For example, in an isolated virtual environment:

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0
python -c "import base64,zlib,pathlib; p=pathlib.Path('.'); (p/'we004_hidden_witness.npz').write_bytes(zlib.decompress(base64.b64decode((p/'we004_hidden_witness.npz.zlib.b64').read_text())))"
OPENBLAS_NUM_THREADS=1 python discrete.py
OPENBLAS_NUM_THREADS=1 python spectral.py
sha256sum -c SHA256SUMS
```

The witness must have SHA-256 0d7867e872bdd8c2c116e160013a8074b49a36129e4d7d1ab62af7cf23cf9d42. The manifest records original archive file hashes; numerical outputs may differ in their final floating-point digits across platforms. The full local archive SHA-256 is 0b1b0558383965aa183d74f299659ca1958a0f912eecc4aa9d1b45b38eaab9bf.

Read the [paper](../WE-005-Reversibility-Reachability-and-Observer-Completeness-2026-12-04.md) for assumptions, conditional conclusions and counterexamples. This is an exploratory synthetic study, not independent replication or proof of canonical ORION physics.
