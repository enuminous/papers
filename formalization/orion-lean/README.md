# ORION Lean formalization companion

**Status:** initial proof kernel, not a completed certification of MMP-002.

- Lean toolchain: 4.19.0 (pinned).
- Mathlib: imported; Lake dependency pin must be committed in `lake-manifest.json` by the reproducible build.
- `ORION.Fiber`: proves the image-restricted factorization/fiber-constancy equivalence.
- `ORION.Fivefold`: historical filename; currently proves only an abstract unique-fixed-point obstruction for an equivariant fixed-point-free map. It does not encode order-five symmetry, a five-cycle, or the concrete icosahedral action.
- Minimum recognition alphabet: specification and proof remain open.
- Concrete icosahedral action: encoding and proof remain open.

## Reproduce

```sh
lake update
lake build
```

For a frozen review, commit the generated `lake-manifest.json` and use `lake build --no-update`. The first build is not considered reproducible until that lockfile is committed and a clean CI build passes.

## Evidence boundary

The current abstract unique-fixed-point lemma does not establish an order-five or icosahedral obstruction. A successful proof of an abstract obstruction does not prove that a chosen permutation is the geometrically correct icosahedral action. The concrete action must be encoded and checked separately. The fiber theorem is exact for arbitrary types and requires no finiteness assumption. No theorem here establishes the physical Layer 6 geometry.

The recognition-alphabet theorem in MMP-002 assumes unrestricted labels and a decoder; its Lean formalization must preserve those assumptions and prove both lower and upper bounds. It is not yet certified by this package.
