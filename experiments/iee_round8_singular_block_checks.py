"""Exact-rational sanity checks for IEE Round 8.

Requires SymPy. These finite examples test the range-compatibility gate
and generalized Schur residual; they are not a proof of the theorem.
"""
from itertools import combinations
import sympy as sp


def is_psd_by_principal_minors(matrix):
    n = matrix.rows
    return all(
        matrix.extract(indices, indices).det() >= 0
        for size in range(1, n + 1)
        for indices in combinations(range(n), size)
    )


def check_case(A, B, C):
    A_dagger = A.pinv()
    full = A.row_join(B).col_join(B.T.row_join(C))
    compatible = A * A_dagger * B == B
    residual = C - B.T * A_dagger * B
    return is_psd_by_principal_minors(full), compatible, is_psd_by_principal_minors(residual)


def main():
    zero = sp.zeros(2)
    rank_one = sp.diag(1, 0)
    full_rank = sp.eye(2)
    cases = [
        (zero, sp.zeros(2, 1), sp.Matrix([[2]])),
        (rank_one, sp.zeros(2, 1), sp.Matrix([[2]])),
        (rank_one, sp.Matrix([[1], [0]]), sp.Matrix([[2]])),
        (full_rank, sp.zeros(2, 1), sp.Matrix([[2]])),
        (full_rank, sp.Matrix([[1], [0]]), sp.Matrix([[2]])),
        (sp.diag(2, 0), sp.Matrix([[sp.Rational(1, 2)], [0]]), sp.Matrix([[3]])),
    ]
    for index, case in enumerate(cases, start=1):
        full_psd, compatible, residual_psd = check_case(*case)
        assert full_psd and compatible and residual_psd, (index, full_psd, compatible, residual_psd)

    # Deliberate adversarial case: A^dagger discards the null direction.
    # The residual is PSD, but B couples into ker(A), making the full matrix
    # indefinite. This demonstrates why residual PSD alone is insufficient.
    adversarial = (
        sp.diag(1, 0),
        sp.Matrix([[0], [1]]),
        sp.Matrix([[2]]),
    )
    full_psd, compatible, residual_psd = check_case(*adversarial)
    assert not full_psd and not compatible and residual_psd

    print("PASS: 6 compatible exact-rational cases (rank 0, 1, and 2)")
    print("PASS: adversarial nullspace-coupling case rejected by range condition")

    # Deterministic exact-rational property campaign. Construct PSD A with
    # controlled rank, choose B in range(A), and choose a PSD Schur residual.
    # Then construct adversarial B components in ker(A): A^dagger erases
    # these components, so residual PSD can hold while the full block fails.
    import random

    rng = random.Random(20261212)
    compatible_count = 0
    for n in (1, 2, 3):
        for m in (1, 2):
            for rank in range(n + 1):
                for _ in range(10):
                    Q = sp.Matrix(
                        [[rng.randint(-2, 2) for _ in range(n)] for __ in range(n)]
                    )
                    if Q.det() == 0:
                        Q = sp.eye(n)
                    diagonal = [
                        sp.Rational(rng.randint(1, 4)) if i < rank else sp.Integer(0)
                        for i in range(n)
                    ]
                    A = Q * sp.diag(*diagonal) * Q.T
                    X = sp.Matrix([
                        [sp.Rational(rng.randint(-2, 2), rng.randint(1, 3))
                         for _ in range(m)]
                        for __ in range(n)
                    ])
                    B = A * X
                    Y = sp.Matrix([
                        [rng.randint(-2, 2) for _ in range(m)]
                        for __ in range(m)
                    ])
                    residual = Y.T * Y
                    C = B.T * A.pinv() * B + residual
                    full = A.row_join(B).col_join(B.T.row_join(C))
                    assert is_psd_by_principal_minors(A)
                    assert A * A.pinv() * B == B
                    assert is_psd_by_principal_minors(residual)
                    assert is_psd_by_principal_minors(full)
                    compatible_count += 1

    adversarial_count = 0
    for n in (2, 3):
        for m in (1, 2):
            for rank in range(n):
                A = sp.diag(*([1] * rank + [0] * (n - rank)))
                B = sp.zeros(n, m)
                B[rank, 0] = 1
                C = sp.eye(m) * 3
                residual = C - B.T * A.pinv() * B
                full = A.row_join(B).col_join(B.T.row_join(C))
                assert is_psd_by_principal_minors(residual)
                assert A * A.pinv() * B != B
                assert not is_psd_by_principal_minors(full)
                adversarial_count += 1

    print(f"PASS: {compatible_count} deterministic exact-rational compatible cases")
    print(f"PASS: {adversarial_count} nullspace-coupling adversarial cases rejected")



if __name__ == "__main__":
    main()
