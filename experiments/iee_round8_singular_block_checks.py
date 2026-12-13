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


if __name__ == "__main__":
    main()
