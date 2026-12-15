OBSERVATORY_STATIONARY_SCALAR_PAIR
Stationary stress from rotating real fields in the C1 scalar sector
UNITY-001  |  Research amendment proposed for review  |  15 December 2026
Revision 2  |  B-Tier paper derivations  |  Physical status UNRESOLVED

Revision 2 responds to the published Zoo desk audit of revision 1 [ZA].
That audit gave revision 1 an AMBER recommendation for independent
mathematical review. Sections 15-20 are subsequent work and have not
received that review.

01  QUESTION AND RESULT

Can time-dependent real scalars with time-independent stress supply the
source missing from the Phase 5 gravitational screen? What would their
geometry actually determine?

A circular pair evades the static-field sign obstruction. In the free
case its enclosed mass and its redshifted acceleration cannot reproduce
the Phase 5 shape exactly at the eight specified radii, even after an
arbitrary change of radial scale and amplitude.

A second construction uses three cubic coefficients already permitted by
C1. For this interacting family a calibrated static spherical metric on
any open radial interval determines the frequency, both masses and the
magnitude of the coupling under the isolated-solution assumptions in D3.
Five suitably chosen evaluations of metric derivatives suffice. Section
09 gives a local example where the required matrix has full rank.

For an isolated interacting solution, put η=g²/(16πGω²μ²). Revision 2
excludes the range 0<η≤2/3 and (25/8)(ω/μ)²+η≤1 for every h>0. This
answers the range-obstruction option in WX01. An isolated example
outside the excluded range is still needed for the downstream work.

Within the regular seven-parameter family, seven suitably selected
scalar metric values suffice locally at a full-rank reference. This
formulation uses no measured derivatives. Its noise sensitivity depends
on the chosen solution. It does not solve the eight-acceleration test.

The same physics can be written as conventional complex and real scalars.
No gravitational readout can identify a new interpretation of identical
fields, dynamics, preparations and observation laws. An independent
matter measurement and a distinct prediction remain necessary.

This contribution concerns CB-02, CB-03, CB-05 and CB-07 in the Continuum
Bridge. It leaves the historical scorecard, four interfaces, assessment
of Phase 5 readiness and all upstream claims unchanged.

02  ENDPOINT AND DEPENDENCY INDEX

IDs below are local to OBSERVATORY_STATIONARY_SCALAR_PAIR. Each BX is a
paper derivation within the stated assumptions, awaiting formal review.
The Observatory evidence label for each BX is ASSERTED. Each WX is an
open mathematical obligation, with evidence label UNRESOLVED. These
labels carry no claim of independent reproduction or formal proof.

 ID    Layers   Section   Proposition                              Requires
 BX01  M1-M2      04      C1 realization and stationary stress     D1-D2
 BX02  M2         05      Unique regular local radial solution     BX01
 BX03  M2         06      Center identity and static limit         BX01
 BX04  M2         07      Decay and strict ADM mass positivity     BX01,03,D3
 BX05  M2-M3      08      Four parameters from a metric interval   BX01,04,D4
 BX06  M2         09      Local nonsingular example                BX02,05*
 BX07  M2-M3      10      Mass and hover sample obstruction        BX01,03,04
 BX08  M3         11      Positive shape gap for a fixed profile   BX07
 BX09  M2         12      Mediator sign and transverse control     BX01,04
 BX10  M3-M4      13      Equality of matched observation laws     BX01,D4
 BX11  M3         14      Finite nuisance and endpoint tests       BX07-09
 BX12  M2         16      Pressure and mediator bounds             BX01,03,04,09
 BX13  M2         17      Parameter exclusion for WX01             BX04,12
 BX14  M2-M3      18      Seven local metric values                BX01,02,05
 BX15  M2-M3      19      Fourteen generic paired radii            BX14
 BX16  M2-M3      20      Nonuniform error sensitivity             BX02,06,12

 * BX06 uses only the algebraic matrix from BX05. Its local example does
   not assume or establish an isolated solution.
 Section 21 retains the original WX01 wording and the current WX count.
 No project AX result or conjectural CX input is invoked. C1 is a model
 selected for analysis. Its physical validity is not a premise here.
 Standard mathematical inputs are the contraction principle, local
 uniqueness and analyticity for analytic ODEs at ordinary points, the
 identity theorem for real analytic functions, Cauchy-Schwarz, compactness
 of a closed bounded interval, the elliptic strong maximum principle
 and elementary linear algebra. Revision 2 also uses Hölder's inequality,
 the implicit function theorem, smooth dependence of ordinary differential
 equations and elementary null-set estimates.

03  DEFINITIONS AND DOMAIN

D1. Work with signature (-,+,+,+), G>0, c=ℏ=1, zero cosmological constant.
    Restrict C1 before variation. Keep Einstein gravity, canonical real
    scalars and the potential specified in section 04. Turn off all gauge
    fields, curvature couplings, omitted-sector couplings and other matter.
    The Lagrangian is R/(16πG) - Σ |∂φ_j|²_g/2 - V. In length units r,t
    have dimension L, G has L², fields, masses, frequency and cubic coupling
    have L⁻¹, and pressure, energy density and V have L⁻⁴.

D2. Take a single areal-radius chart and static spherical metric

      ds² = -N² dt² + dr²/f + r² dΩ²,     f = 1 - 2Gm(r)/r.
      D = N/√f,     J = N⁻²,     Lu = (Nr²√f u′)′/(D r²).

    N,f>0. Primes mean d/dr. In this document m(r) is enclosed geometric
    mass in mass units, μ is the pair mass and h is the mediator mass.
    Use an orthonormal static frame with density ρ and pressures p,p_t
    in the radial and tangential directions. Fields have no angular
    dependence. The regular center has m(0)=0, f(0)=1, N(0)>0 and vanishing
    first radial derivatives of the fields and lapse. No shells, imposed
    sources or internal boundaries enter the equations.

D3. For isolated results assume a classical solution on 0≤r<∞ with the
    regular center above, N,f→1, m→M finite, amplitudes a,b→0, a not
    identically zero, μ,h>0 and 0<ω<μ. The frequency is measured in time
    normalized at infinity. The free branch omits b and h. Existence of
    such an interacting global solution is a separate question. No sign
    assumption on M or the interacting potential is needed for BX05.

D4. Metric identification assumes exact N and f on an open interval,
    known G, length and clock normalization, fixed canonical field
    normalization and the sector in BX01 as the sole source. The metric
    determines ρ,p,p_t through the Einstein tensor divided by 8πG.
    The eight accelerations in Phase 5 do not supply these data.

04  BX01  EXACT C1 SPECIALIZATION

Choose four distinct real scalar slots, for instance (F,W,T,I), renamed
(X₁,X₂,X₃,χ). Give the first three mass μ and the fourth mass h. Choose
the three allowed unordered triples (X_i,X_j,χ), i<j, with coefficient
-g, g>0. All other interaction coefficients vanish. Orthogonally rotate

    S=(X₁+X₂+X₃)/√3,     U=(X₁-X₂)/√2,     V₁=(X₁+X₂-2X₃)/√6.

Since 2Σ_{i<j} X_i X_j = 2S²-U²-V₁², the potential becomes

    2V = (μ²-2gχ)S² + (μ²+gχ)(U²+V₁²) + h²χ².

The kinetic terms are unchanged. The S equation is homogeneous even
when varied before setting S=0. Thus S=0 solves the omitted equation.
This implements the coupling χ(U²+V₁²) without inserting repeated indices
into C1. The coefficient selection is an example, with no measured values.
For g≠0 the cubic potential is unbounded below on unrestricted field space.
A stable ultraviolet completion is not inferred.

Set U=a(r) cos(ωt), V₁=a(r) sin(ωt), χ=b(r), S=0. The simpler free pair
uses two equal-mass scalars with g=0 and no mediator. In the expressions
below drop b and its terms in that branch. Write

    X=ω²Ja²,      Y=f(a′²+b′²),      2V=(μ²+gb)a²+h²b².

The time derivative vector is orthogonal to the radial derivative vector.
Their squared orthonormal lengths are X and Y, respectively. V has no
time dependence. The canonical stress has zero radial energy flux and

    2ρ=X+Y+2V,     2p=X+Y-2V,     2p_t=X-Y-2V.                    (1)

The C1 equations □φ=∂V/∂φ give the two radial equations

    La=(μ²+gb-ω²J)a,             Lb=h²b+ga²/2.                  (2)

Indeed □=-J∂²_t+L on spherically symmetric scalars. The time and radial
Einstein equations and stress conservation give

    m′=4πr²ρ,                   N′/N=G(m+4πr³p)/(r²f),
    p′=-(ρ+p)N′/N+2(p_t-p)/r=-(X+Y)N′/N-2Y/r.                 (3)

For clarity, the mixed Einstein components used here are
G^t_t=(f-1)/r²+f′/r and G^r_r=(f-1)/r²+2fN′/(rN).
Equation (2) implies conservation since the stress divergence equals the
sum of the scalar residuals times their gradients. The angular equation
then follows from the radial Bianchi identity on r>0 and continuity at
the center. The diagonal ansatz is consistent because its flux is zero.

05  BX02  EXISTENCE AT A REGULAR CENTER

Choose finite central a₀,b₀ and N₀>0. A regular solution of (1)-(3)
exists uniquely near zero. The following construction also gives uniform
dependence on bounded nearby parameters and data.

Take continuous trial functions (a,b,N,u,v) near (a₀,b₀,N₀,0,0) on
[0,R] in a fixed closed sup-norm ball with N≥N₀/2. The last two variables
stand for a′ and b′. First solve the linear mass equation

    m′+4πGr(u²+v²)m=2πr²[X+u²+v²+2V],    m(0)=0.

If I(r)=∫₀ʳ4πGs(u²+v²)ds, the solution is e^(-I(r)) times the integral
of e^I times the right side. Hence m=O(r³) and differences of trial
masses are O(r³ d) with d the sup distance. In particular f≥1/2 for
small R and |Δf|≤Cr²d. Compute p with the trial derivatives. Define
H_a=(μ²+gb-ω²J)a and H_b=h²b+ga²/2. Map the trial to

    N_new=N₀ exp ∫₀ʳ G(m+4πs³p)/(s² f) ds,
    (u_new,v_new)= [∫₀ʳ D(s)s²(H_a,H_b)(s) ds]/[N(r)r²√f(r)],
    (a_new,b_new)=(a₀,b₀)+∫₀ʳ(u_new,v_new) ds.

The derivative outputs extend by zero at r=0. Boundedness and local
Lipschitz continuity of the integrands after extracting the indicated
powers of r give derivative outputs O(R), differences O(Rd), and all
other deviations from the center O(R²), differences O(R²d). Thus the
map preserves the ball and contracts for small R. Its fixed point solves
(2)-(3). Every regular solution lies in this ball on a sufficiently small
interval and satisfies the integral equations. The same contraction
constant below one for nearby data gives continuous dependence by the
geometric series estimate. Center limits satisfy

    a″(0)=H_a(0)/3,     b″(0)=H_b(0)/3,     m(r)/r³→4πρ(0)/3.

The derivative limits follow by dividing the integral formulas by r,
then using (2) for the limit of the second derivatives. If a₀=0, the
subspace a=u=0 is preserved, forcing a≡0 by uniqueness. A nontrivial
pair therefore has a₀≠0. At positive radii f,N>0 the first order system
in (m,N,a,b,u,v) is analytic, so solutions are analytic there. No claim
about extension to all radii follows from this local construction.

06  BX03  THE PRECISE CHANGE IN THE CENTRAL SIGN TEST

Differentiating D=N/√f and using (3) gives

    D′/D=4πGr(X+Y)/f,
    (Dp)′=-D[(1-f)X+(1+3f)Y]/(2rf).                           (4)

The terms proportional to p cancel. For D→1 and p→0, integrate from r
to infinity. Since p(0)=X(0)-ρ(0) and D(0)=N(0),

    N(0)[X(0)-ρ(0)] = ∫₀^∞ D[(1-f)X+(1+3f)Y]/(2rf) dr.        (5)

Regularity gives 1-f=O(r²), Y=O(r²) at zero. For static fields X=0,
the same derivation for any canonical radial multiplet gives

    -N(0)ρ(0)=∫₀^∞ D(1+3f)|φ′|²/(2r) dr.

Every nonconstant static profile then has negative central density.
For a free circular pair ρ(0)=(ω²J(0)+μ²)a₀²/2>0. The missing term
in a direct transfer of the static argument is precisely X(0). For
a possibly negative interacting potential, do not assume 1-f≥0.

07  BX04  DECAY AND MASS UNDER D3

The strict frequency gap in D3 is used here. On a sufficiently remote
tail μ²+gb≥μ²/2 and f,N are bounded above and away from zero. By (1),
ρ≥c(a²+b²+a′²+b′²) there for some c>0. Finiteness of m(∞) thus puts
ra,rb and their derivatives in L² on that tail. In particular ra,rb
tend to zero. Indeed integrate the derivative of (ra)² to a sequence
where ra tends to zero and bound its tail by 2‖ra‖₂‖(ra)′‖₂, likewise b.

Expansion of L with (3) gives

    Lu=f u″+[2f/r+2Gm/r²-8πGrV]u′.

The bracket tends to zero, since rV→0. For 0<k<√(μ²-ω²), the barrier
w=C exp(-kr) satisfies (L-μ²-gb+ω²J)w≤-c₁w on a tail for some c₁>0.
Choose C so w≥|a| at the initial tail radius. A negative minimum of
w±a would make the operator positive there, which is impossible. The
boundary at infinity is zero. Hence |a|≤w. For 0<l<min(h,2k) use
C exp(-lr) for b, choosing C large enough that the negative operator
bound for L-h² dominates ga²/2. This gives exponential decay of |b|.

For either decaying amplitude u, (Nr²√f u′)′ is now bounded by a
polynomial times a decaying exponential. The flux has a finite limit.
A nonzero limit would give u′ asymptotic to a nonzero constant times
r⁻² and u a nonzero 1/r tail. Thus the limit is zero. Integrating back
gives exponential decay of u′, with a possibly smaller exponent. It
follows that ρ,p,p_t and r³p decay exponentially. In particular (5)
applies. Integrating m′ and D′ gives m=M+O(exp(-cr)), D=1+O(exp(-cr))
for some c>0. In the free case simply omit the b comparison.

There is no need to assume positive total mass. Set Z=D(3m+4πr³p).
Using (3)-(4),

    Z′ = 3mD′ + 12πr²D(ρ+p) + 4πr³(Dp)′
       = 4πr²D[(2+1/f)X+Y/f].

Z(0)=0, Z(∞)=3M and X is positive on a nonempty interval. Hence

    3M = 4π∫₀^∞ r²D[(2+1/f)X+a′²+b′²] dr > 0.                 (6)

For X=0 the same formula yields the static scalar mass identity when
the boundary term r³p vanishes. No local energy condition was used in
the algebra for Z.

08  BX05  RECOVERY FROM EXACT GEOMETRY

Theorem. In the interacting branch g>0 with D1-D4, any nonempty open
radial interval determines (ω,μ,h,g) uniquely in the adopted positive
sign conventions. A finite linear system can be constructed on that
interval. It requires the exact metric and derivatives through at most
order six at suitably chosen points. It does not require the values of
the scalar fields. Existence of an isolated solution is not asserted.

Step A. Eliminate the fields. From the metric compute

    q=N√(ρ+p_t)=ω|a|,     J=N⁻²,     C=(Lq)/q.

Use a subinterval q>0. One exists in every interval because a is analytic
and nonzero somewhere. There q=±ωa with constant sign choice, and

    C=μ²+gb-ω²J,       (L-h²)(C-μ²+ω²J)=g²q²/(2ω²).

At each chosen radius form the row and right side

    T(r) = (LJ, -C, -J, 1, -q²),        y(r) = -LC.
    θ = (ω², h², h²ω², h²μ², g²/(2ω²))ᵀ.                       (7)

Expansion gives T(r)θ=y(r). The highest differentiated input is LC,
which applies two second-order operators to an expression containing
the Einstein tensor. Gauge, clock, units and source normalization matter.

Step B. Prove that five independent rows exist. Because g≠0 and
C=μ²+gb-ω²J, the five column functions have the same span as

    LJ, b, J, 1, q².

The right side of the identity for C gives its analytic continuation
across a node. Also q²=ω²a² is analytic. A linear dependence valid on a
subinterval extends to all r>0 by analyticity. Put k=GM>0 by (6).
Since N²=D² f, the tails from section 07 give

    J-1 ∼ 2k/r,                     LJ ∼ 4k²/r⁴.

For the second limit, the static lapse equation is
Δ_sp N=4πG N(ρ+p+2p_t), where Δ_sp is the spatial metric Laplacian.
It follows from R_tt=N Δ_sp N and the trace-reversed Einstein equation.
As L=Δ_sp+∇log N·∇, the chain rule gives

    LJ=4f(N′)²/N⁴ - 8πG J(ρ+p+2p_t).                            (8)

By (3), r²N′→k, while the stress decays exponentially. This proves
the stated asymptotic without differentiating an uncontrolled remainder.

Replace J by J-1 in the span. Taking limits successively with factors
1, r and r⁴ eliminates the constant, J-1 and LJ coefficients. It remains
to rule out b=c q². Neither function is identically zero by (2). For
nonzero c this dependence forces

    L(a²)=[h²+g/(2cω²)]a².

Integrate against D r² dr on the half-line. The flux of a² vanishes at
both ends by regularity and section 07, while ∫D r²a² dr>0. The bracket
must be zero. Then Nr²√f (a²)′ is constant and vanishes at zero. Decay
forces a≡0, a contradiction. All five columns are independent.

If the rows on the chosen subinterval did not span five dimensions,
some nonzero coefficient vector would annihilate every row. Thus five
points with nonsingular matrix T exist, though arbitrary points need
not work. This proves rank and excludes a silent rank assumption.

Step C. Solve (7) at the five points. Test positivity and the consistency
relation θ₃=θ₁θ₂. Recover

    ω=√θ₁,    h=√θ₂,    μ=√(θ₄/θ₂),    g=√(2θ₁θ₅),
    |a|=q/ω,            b=(C-μ²+ω²J)/g.

The signs of the coupling and frequency have been fixed by convention.
Changing b and g together by a sign or reversing the circular phase
would otherwise give the same metric. The absolute phase is invisible.
Within the normalized family, two global solutions agreeing in metric
on the interval necessarily agree in these parameters. For arbitrary
metric data the linear test alone is only necessary. A candidate must
also satisfy all of (1)-(3), the boundary conditions and unused rows.

At g=0 the free pair gives C=μ²-ω²J, so the five-column matrix loses
rank. Thus exact geometry in this class distinguishes the coupled case
from the free one. It cannot distinguish two descriptions of the same
coupled theory. This distinction is essential for U3.

For a fixed invertible matrix T, let the errors in T and y be E and e.
In a fixed system of units with any induced matrix norm, if
‖T⁻¹‖‖E‖<1, then

    ‖θ_est-θ‖ ≤ ‖T⁻¹‖(‖e‖+‖E‖‖θ‖)/(1-‖T⁻¹‖‖E‖).

Subtract the two systems and use the geometric series for
(I+T⁻¹E)⁻¹. This is a bound on errors in the assembled rows. It gives
no bound on six derivatives from noisy point values of the metric.

09  BX06  A LOCAL FULL-RANK WITNESS

Work in fixed length units, fix G,g>0 and set μ²=4, h²=1, ω²=2,
N(0)=1 in a local clock. Take a(0)=λ, b(0)=-λ with λ>0 small.
This clock need not be the one normalized at infinity. Write

    A=a/λ,    B=b/λ,    ε=4πGλ²,    j=(J-1)/ε.

The construction in section 05 applies directly to the scaled system.
In (2) divided by λ the coupling terms are gλBA and gλA²/2. Stress has
an overall factor λ². The same ball and small radius work uniformly as
λ→0, with m=O(λ²r³), N′=O(λ²r). On this fixed interval the limiting
metric is flat, and the scaled fields tend to the regular solutions of
Δ_rad A=2A and Δ_rad B=B with central values 1 and -1, namely

    A_* = sinh(√2 r)/(√2 r),       B_* = -sinh(r)/r,
    Δ_rad u = u″ + 2u′/r.

Equation (8) now gives LJ/ε→2B_*². Indeed ρ+p+2p_t=2X-2V,
whose quotient by λ² tends to -B_*² because 2ω²=μ² in this clock.
The gradient squared term is O(λ⁴ r²). Also Lj=LJ/ε with zero central
data for j,j′. The integral formula in section 05 implies convergence
of j to j_* solving Δ_rad j_*=2B_*² with those data.

For each λ>0 use the equivalent five column functions

    1,   LJ/(2ε),   -B,   2j-LJ/(2ε),   A².

Their limits are 1, B_*², -B_*, 2j_*-B_*², A_*². Write
c_n=2^(2n+1)/(2n+2)!, the coefficient of r^(2n) in B_*².
For n≥1, the coefficient of j_* is 2c_(n-1)/[2n(2n+1)]
= (n+1)c_n/(2n). Delete the constant column and constant term.
Divide coefficient rows n=1,2,3,4 by c_n. The remaining matrix is

    (1, (n+1)/4^n, 1/n, 2^n)   for n=1,2,3,4.

Its determinant is -73/768. As an integer check, multiply each row by
768 to obtain

    768  384  768   1536
    768  144  384   3072
    768   48  256   6144
    768   15  192  12288

with determinant -33067892736 = -73·768³. Thus the five limiting
functions are linearly independent on every sufficiently small positive
interval. Choose five fixed points there with nonsingular limiting
evaluation matrix. Continuity at these points preserves its nonzero
determinant for all sufficiently small λ>0. Since A_* is positive,
points can be kept away from nodes. Undoing the invertible column
transform gives rank five for the local metric. This proof uses neither
a numerical shooting solution nor continuity of high derivatives of
arbitrary measurement noise. The quoted determinant is a normalized
coefficient determinant, not a measured conditioning constant.

10  BX07  TWO PRECISE COMPARISONS WITH THE PHASE 5 SAMPLES

Use only the free circular pair under D3 in this section and section 11.
For all r>0, ρ>0. A zero of ρ would force a=a′=0 by (1), impossible
by positive-radius uniqueness. Thus m is strictly increasing and 0<f<1.
Equation (4), integrated from infinity, gives p>0 everywhere because
X and Y cannot vanish simultaneously. By (3), N′>0 for r>0. Equation
(5) at the center now gives ω>μN(0), as p(0)>0 and a₀≠0.

Distinguish two functions F with dimensions of mass.

    F=m     is the mass in f=1-2Gm/r. The pressureless Newtonian
            template uses an enclosed mass in its acceleration law.
    F=K     is the redshifted acceleration of a static observer times
            r²/G. Its proper acceleration magnitude is √f N′/N.
            Thus K=r²√f N′/G=D(m+4πr³p).

K differs from the mass factor m+4πr³p in the instantaneous radial
acceleration of a particle released from rest. The two comparisons here
are separate, explicitly defined readouts. Neither asserts an instrument
for the original synthetic experiment.

The lapse equation in (8) gives

    K′ = 4πr²D(ρ+p+2p_t)
       = 4πr²D a²(2ω²/N²-μ²).                                  (9)

The last factor starts positive, strictly decreases and changes sign
at most once. Zeros of a are isolated at r>0 by uniqueness. Therefore K
is strictly increasing, or strictly increasing and then strictly
decreasing. In particular a horizontal line meets its graph at most
twice. If ω²≥μ²/2, K is strictly increasing. Both F are positive, tend
to M>0, and have F(r)∼c_F r³ with c_F>0 at the center. For m use
ρ(0)>0. For K integrate (9) with K(0)=0 and ω>μN(0).

Phase 5 fixes s_i=16 min((i/4)³,1)/i² for i=1,...,8. Its last five
values satisfy i²s_i=16 at i=4,5,6,7,8. Matching a scaled version of
F(λi)/i² at these radii for any λ>0 would require five equal values
of F. This contradicts either strict increase of m or the two-intersection
bound for K. No interpolation between the observations is needed.

For the interacting case (9) instead contains
(2ω²/N²-μ²-gb)a²-h²b². The single-turn proof does not transfer.
An exact nonzero exterior plateau on an open radial interval for any
of m, K or m+4πr³p is still impossible. They are analytic on r>0 and
vanish at the regular center, so constancy on an open interval would
force the constant to be zero. Five discrete radii are a different test.

11  BX08  A STRICT GAP EVEN AFTER TWO CONTINUOUS FITS

Fix a single free profile F above. For radial scale λ>0 normalize

    u_i(λ)=16 F(λi)/(i² F(4λ)),     u_4=1,     1≤i≤8.

For fixed λ, a fit with amplitude A and maximum error at most t requires
A in each interval [(s_i-t)/u_i,(s_i+t)/u_i]. A finite family of real
closed intervals intersects exactly when every pair intersects, by
comparing the largest lower endpoint with the smallest upper endpoint.
Consequently

    min_A ‖s-Au(λ)‖∞ = max_{i<j} |s_i u_j-s_j u_i|/(u_i+u_j).

Since s_i,u_i>0 the same optimum is possible with nonnegative amplitude.
The endpoints of the scale range satisfy

    u_i(0)=i/4,                 u_i(∞)=16/i².

These follow from the two limits for F in section 10. Neither limiting
vector is s. The fourth entry fixes the amplitude to one for any exact
match. The expression on the right is continuous on the compactified
scale interval (use λ/(1+λ)), positive at both ends and strictly positive
inside by BX07. It has a positive minimum δ_F. This is a fixed-profile
minimax gap, uniform in scale and amplitude only.

If two proposed clean signals may each move by sup error e, their
error balls are disjoint whenever 2e<δ_F. There is no uniform error
budget here over all scalar solutions. Allowing extra ordinary profiles
can destroy separation. In particular the published strong nuisance
family contains s itself. This result leaves that exact degeneracy intact.

12  BX09  WHAT SURVIVES WITH THE MEDIATOR

Take g,h>0 and D3. The second equation of (2) and b→0 imply b≤0,
since a positive maximum would have Lb≤0 and h²b+ga²/2>0. The regular
center is an interior point in spatial coordinates. The strong maximum
principle for the elliptic operator L-h², viewed as the spatial Laplacian
plus lapse drift minus h², excludes any zero maximum unless b is
constant. A constant would be zero by decay and force a≡0. Thus b<0.
At its attained minimum Lb≥0, so

    0 < -gb(r) ≤ g² ‖a‖∞²/(2h²).

In particular, under the sufficient bound g²‖a‖∞²≤2μ²h², the coefficient
μ²+gb is nonnegative. Then (1) gives 2ρ≥h²b²>0 at all finite radii.
The mass comparison of BX07 excludes even two equal exterior mass
samples on this subfamily. It does not settle the hover comparison for
the general interacting case.

There is also a bounded stability statement. At S=0 all first-order
contributions of δS to the stress and to the retained scalar equations
vanish. A metric perturbation acting on the zero background S contributes
zero to the linearized S equation. Hence

    (□ - μ² + 2gb)δS = 0,                 μ²-2gb ≥ μ²>0.

On the static slice with spatial metric γ, multiply by ∂_t δS and
integrate by parts. With regular center and zero limiting energy flux,
the conserved quantity is

    (1/2) ∫ N [N⁻²|∂_t δS|² + |∇δS|²_γ + (μ²-2gb)|δS|²] dvol_γ.

The coefficients are time independent, so each bulk term is a time
derivative and only the stated boundary flux remains. The positive
energy excludes exponentially growing finite-energy solutions in this
decoupled direction. It says nothing about growth of perturbations of
a,b, their phases or the metric.

13  BX10  THE MATCHED CONVENTIONAL ALTERNATIVE

Put Ψ=(U+iV₁)/√2. On S=0 the scalar Lagrangian is exactly

    -∂_αΨ* ∂^αΨ - (μ²+gb)|Ψ|² - (∂b)²/2 - h²b²/2.

Here b denotes the real mediator field before imposing radial symmetry.
The equality follows by expanding the two squares, including the factor
of two in |Ψ|². The map is invertible over real fields and is independent
of the metric. Variation therefore transports both the equations and the
stress to the ordinary complex scalar with a real mediator. At g=0 one
recovers the usual free complex scalar model. A comparison involving the
discarded field must retain that same field on both sides.

For matched parameters, solution histories, boundary conditions and
preparations, every common metric observable agrees. If the conditional
law of the detector output is also identical given the matched histories,
pushforward under the field transformation gives equal observation laws.
Integrating any randomized test function taking values in [0,1] against
these equal measures gives equal rejection probabilities. A level-α
test against the matched conventional family has power at most α at its
corresponding C1 alternatives. This conclusion requires no noise model
beyond equality of the conditional laws and matched input distributions.

The distinguishable question in BX05 is whether the mediator coupling
is present in this restricted model. The observationally equivalent
question is which name to give a fixed coupled model. U3 needs a
physically different prediction or measurement law. Relabeling is
insufficient. These results do not identify a conserved historical
informational stress or change the project's physical status.

14  BX11  FINITE CERTIFICATE WITH THE NARROW NUISANCE FAMILY

This section makes WX03 testable. It does not assume that a positive
shape gap without nuisance terms persists after projection.

Write V₀=span{1,1/i,1/i²} at i=1,...,8. For every set I of four indices
take the four-by-three restriction of these columns. Its signed three-row
minors, padded by zeros outside I and normalized to ℓ¹ norm one, form
a vector z_I. All triples of rows are independent by the Vandermonde
determinant at x_i=1/i. Expanding a determinant gives z_I perpendicular
to V₀. For any eight-vector d,

    dist_∞(d,V₀) = max_{|I|=4} |z_I · d|.                       (10)

Here is a direct proof. A best approximant exists since the space is
finite dimensional and closed, and the search can be restricted to a
bounded set. Every contrast lower bounds the error. If the best error
is positive, consider the row vectors (1,1/i,1/i²) at the active
maximum errors, multiplied by the sign of their residual. Their convex
hull contains zero. Otherwise the closest point of this compact hull to
zero has strictly positive dot product with every active signed row.
Moving the coefficient vector a sufficiently small distance in that
direction decreases every active absolute residual and leaves the rest
below the old maximum, a contradiction. A convex combination for zero
can be reduced to at most four rows by subtracting a multiple of an
affine dependence until a weight vanishes, and repeating. Independence
of triples forces exactly four. Their signed weights give ±z_I, attaining
the best error. When the best error is zero all contrasts vanish.

For a fixed shape u and externally bounded amplitude |A|≤B the exact
answer is the minimum over [-B,B] of the upper envelope of 140 lines

    ±(z_I · s - A z_I · u),         70 choices of I.

The endpoints and all pairwise intersections of nonparallel lines inside
the interval suffice, since each intervening piece is affine. A change
u→v moves the optimum by at most B‖u-v‖∞ by the triangle inequality.
This gives a direct interval error budget for a proposed profile.

For the free case or the interacting case with the smallness bound
in BX09, use u_i(λ) from section 11 for m or K. In the latter case
ρ>0 implies m>0 and (4) implies p>0 because a has isolated zeros.
Thus K=D(m+4πr³p)>0 with K∼c r³ at the center, c>0. The limits of u
in section 11 hold for both cases by (6) and decay. The bounded-amplitude
optimum extends continuously to both ends of the scale range.

The following integer checks exclude exact endpoint fits, even after
the stated nuisance correction. Put V₁=V₀+span{i} in this paragraph.
Use the contrasts and approximants

    w₀=(4,-28,0,56,0,0,0,-32)/35,
    q₀(i)=(7i²+56i-64)/(24i²),
    w₁=(8,-70,0,280,0,-378,0,160)/119,
    q₁(i)=(-42i³+433i²-696i+320)/(128i²).

For j=0,1 direct substitution gives w_j perpendicular to V_j, w_j·s=1,
q_j in V_j and ‖w_j‖₁ equal respectively to 24/7 and 128/17. The vectors

    24i²(s_i-q₀(i))  = (7,-28,-5,112,-7,-140,-287,-448),
    128i²(s_i-q₁(i)) = (17,-68,-131,272,-367,-612,-211,1088)

give the matching upper bounds by division. Thus the exact distances
to V₀ and V₁ are 7/24 and 17/128. At infinite scale u lies in V₀, giving
error 7/24. At zero scale u_i=i/4, so the error is at least 17/128.
In particular the optimum at finite scale has lower bounds

    7/24   - B‖u(λ)-u(∞)‖∞,      17/128 - B‖u(λ)-u(0)‖∞.

For fixed B the search for an exact match reduces to an interior compact
scale interval. A numerical certificate there would still require an
isolated profile and validated bounds throughout the interval. The bound
on amplitude is explicit here because near infinite scale an unrestricted
amplitude could amplify a small deviation from the nuisance space.

15  REVISION 2  |  RESPONSE TO THE ZOO DESK AUDIT

The published review [ZA] addresses revision 1 only. Its recommendation
is AMBER, advance to independent mathematical review. Its 13 qualitative
judgments comprise three PASS, two AMBER and eight INDETERMINATE. The
three passes concern preserving open claims, limiting interpretations
and carrying open dependencies to the conclusion. They certify no BX.
The review records no Lean execution or independent referee assignment.

This revision adds the following paper arguments. No reviewer disposition
is imputed to them. The original eleven derivations remain in sections
04-14. The additional hypotheses in each new result are part of its scope.

  • The obstruction alternative of WX01 is addressed in sections 16-17.
    The excluded region contains positive couplings and is independent
    of all shooting data. Existence elsewhere remains an open question.
  • The red-team question for BX05 is treated by a finite-dimensional
    inverse theorem. No metric derivatives need be measured in that
    formulation. The proof still uses exact differential identities.
  • A separate estimate for BX06 shows why full rank does not provide
    a uniform noise tolerance. In fact its small local examples cannot
    extend to D3, even if the time coordinate is rescaled.

The observational distinction in BX10 is unchanged. Sections 18-20
assume calibrated metric measurements, whereas WX03 concerns the
specific eight acceleration readings after fitting ordinary profiles.

16  BX12  SIGNS, MEDIATOR CONTROL AND A TEST AT THE CENTER

Assume the interacting branch in D3. For every r>0,

    Z>0,     p>0,     N′>0,     p′<0,     0<N<1,     0<D≤1.      (11)

Proof. From section 07, Z(0)=0 and Z′>0 at all positive radii.
The pair a,a′ cannot vanish simultaneously, by uniqueness for (2).
If p≤0 at some r>0, positivity of Z=D(3m+4πr³p) implies m>0 there.
On the connected component of m>0 to the right, (4) makes Dp strictly
decreasing since f<1 and X+Y>0. A finite right endpoint with m=0 would
then have Z<0. An infinite endpoint contradicts p→0, D→1. Thus p>0.
Now m+4πr³p=Z/(3D)+(8π/3)r³p>0. Equations (3)-(4) and the limiting
normalization give the other signs. In particular p(0)>0. This proof
has made no assumption of positive local energy density.

At the center this forces

    (ω²/N₀²-μ²-gb₀)a₀² > h²b₀².                              (12)

For the BX06 example, 2p(0)=(gλ-3)λ². Thus for 0<λ≤3/g the regular
local solution cannot extend to any D3 solution. A common rescaling of
N and ω leaves this conclusion unchanged. The example still witnesses
local rank. It cannot provide an isolated object for WX02 or WX03.

For a bound independent of the central data, put

    v=-b>0,     η=g²/(16πGω²μ²),     P_r=D r² f=Nr²√f.

The sign of v is BX09. Suppose 2+1/f≥c along the solution. Initially
we may take c=2 without any restriction on f beyond positivity. From
the b equation and regularity,

    -P_r v′(r)
      = ∫₀ʳ D(s)s² [g a(s)²/2-h²v(s)] ds
      ≤ g N(r)² Z(r)/(8π c ω²).

Indeed a(s)²=N(s)²X(s)/ω², N(s)≤N(r) for s≤r, and
Z′(s)≥4πc s²D(s)X(s). By (11) and (3),

    Z < 3D(m+4πr³p)=3P_r N′/(GN).

Divide by P_r and integrate from r to infinity, using v(∞)=0 and
N(∞)=1. No monotonicity of v is required. The result is

    g v(r) ≤ (3η/c) μ² [1-N(r)²].                              (13)

For 0<η≤2/3, using c=2 first gives μ²+gb≥μ²N²>0. Equations (1) and
(3) now give ρ>0, m>0 and f<1. Hence we may repeat (13) with c=3.
In particular, with σ²=μ²(1-η)>0 and U₂=2V,

    μ²+gb ≥ σ²+ημ² N²,       U₂ ≥ σ² a² + h² b².               (14)

This also supplies the positive-density conclusion of BX09 in this
parameter range without a separate bound on the unknown amplitude.
It excludes a constant exterior mass plateau there. It does not impose
the free-pair single-turn rule on the interacting hover observable.

17  BX13  PARAMETER EXCLUSION  |  WX01 OBSTRUCTION ALTERNATIVE

Theorem. No D3 solution exists for any h>0 and any regular central
data in the following dimensionless region, including its upper edges,

    0 < η=g²/(16πGω²μ²) ≤ 2/3,       (25/8)(ω/μ)² + η ≤ 1.     (15)

The statement presupposes G,μ>0 and 0<ω<μ. For example take ω=2μ/5
and g²=8πGω²μ². Then η=1/2 and the second expression equals one.
There is also a nonempty interior, for instance ω=μ/3 and η=1/4.
These are mathematical exclusions only. No preferred physical values
or sharp boundary for existence are inferred.

Proof. Suppose first only 0<η≤2/3. By BX04 and BX12 all the following
integrals converge, M>0, and 0<f,D≤1. For this section only write

    ⟨H⟩=(4π/M)∫₀^∞ r²H(r)dr,
    t=⟨DX⟩,     x=⟨X⟩,     u=⟨U₂⟩,     R=ω²/σ².

The mass equation, the lapse flux and (6) give, respectively,

    2=⟨X+Y+U₂⟩,
    1=⟨D(2X-U₂)⟩,                 hence ⟨D U₂⟩=2t-1,
    3=2t+⟨DX/f⟩+⟨DY/f⟩.                                      (16)

For the middle equality K=D(m+4πr³p) tends to M at infinity and
vanishes at zero. Its derivative is 4πr²D(2X-U₂) by the general lapse
equation with the full interacting potential. Equation (14) implies
2t-1>0.

Multiply the first equation of (2) by D r²a and integrate by parts.
The boundary term aNr²√f a′ vanishes at zero and infinity by regularity
and BX04. Thus

    ⟨D f a′²⟩ = t-⟨D U₂⟩+⟨D h²b²⟩ ≥ 1-t.

Both ⟨Y⟩ and ⟨DY/f⟩ dominate ⟨D f a′²⟩. Substituting into (16),

    x+u ≤ 1+t,            0<⟨DX/f⟩ ≤ 2-t.                       (17)

Two estimates use N²X=ω²a²≤R U₂. First apply Hölder to
(DX)³=(DX/f)(NX)², then Cauchy-Schwarz to ⟨NX⟩,

    t³ ≤ ⟨DX/f⟩ ⟨NX⟩² ≤ (2-t) R x u.

Next t²≤x⟨D²X⟩. Since (D²X)²=(DX/f)(DN²X), a second application gives

    t⁴ ≤ x²⟨DX/f⟩⟨DN²X⟩ ≤ x²(2-t)R(2t-1).

Divide the first estimate by 2-t and the second by 3(2-t)(2t-1).
Add them and use xu+x²/3 ≤ x(1+t)-2x²/3 ≤ 3(1+t)²/8 to obtain

    R ≥ 8t³(7t-3)/[9(2-t)(1+t)²(2t-1)] > 8/25.                 (18)

For the strict inequality the denominator is positive on 1/2<t<2.
After clearing factors it suffices to prove

    P(t)=25t³(7t-3)-9(2-t)(1+t)²(2t-1)
        =193t⁴-84t³-54t²-9t+18 > 0.

On t≥1/2, P″=2316t²-504t-108 is increasing and at least 219.
At t=3/5 the value and derivative are 18/625 and 279/125. Integrating
the curvature bound, then completing the square, gives

    P(t) ≥ 18/625 - (279/125)²/438 = 119259/6843750 > 0.

Since σ²=μ²(1-η), (18) contradicts (15). No choice of central data,
tail fit or mediator mass can evade the contradiction within D3.

This closes the range-obstruction alternative stated in revision 1.
No isolated example has been produced. WX02 and WX03 require a positive
example outside the excluded set and cannot be discharged by vacuity.

18  BX14  SEVEN SCALAR METRIC READINGS NEAR A REGULAR REFERENCE

The audit correctly notes that evaluating (7) directly would require
high metric derivatives. One can instead fit solutions to point values
of N and f. The differential identities are used to prove injectivity
of the sensitivity matrix. They are never applied to noisy readings.

Fix G and units. Use the same areal radius and a fixed clock convention.
Take a closed observation interval I=[r₁,r₂] with 0<r₁<r₂. Consider
the seven central and model coordinates

    z=(a₀,b₀,N₀,ω,μ,h,g),        a₀,N₀,ω,μ,h,g>0,     b₀ real.

Fix the global phase by taking a₀>0 as permitted by BX02. Work on the
open set Ω of such coordinates whose regular solutions extend beyond r₂
with N,f>0 and have five nonsingular rows (7) with q>0 in the interior
of I. Radial zeros of a elsewhere are allowed. The local family imposes
no condition at infinity or frequency gap. It contains every D3 solution
in this phase convention by BX05. This avoids treating the isolated
boundary conditions as an assumed smooth manifold.

Write H(z,r)=(N_z(r),f_z(r)). In a fixed small center ball the integral
map of BX02 is smooth in trials and parameters. The apparent divisions
at r=0 are bounded integral operations after extracting powers of r,
as is also seen by substituting s=rτ in each integral. For example
r⁻³∫₀ʳ s²w(s)ds=∫₀¹ τ²w(rτ)dτ. On the uniform contraction ball,
I minus the trial derivative is invertible by the geometric series.
The implicit function theorem gives smooth dependence of the fixed
point. Ordinary ODE continuation and continuous dependence then give
openness and smooth dependence through I. Both the solution and its
first variations are real analytic in r>0 along the regular interval,
by the analytic ODE and its linear variational equation.

First, the metric trace on I separates z. If two traces agree, (7)
recovers the same parameters because the five nonsingular rows and
their right sides agree. Near any chosen row, b is recovered from C
and |a| from q. The two a fields coincide up to a constant sign there.
By analytic continuation toward the center this sign is fixed by a₀>0.
Thus b₀,a₀,N₀ agree as well. This argument uses only local rank, not
the global tail proof that supplies rank under D3.

Second, suppose δH=0 on I for a parameter direction δz. Then all radial
derivatives of δH vanish there. At the same five fixed non-nodal rows,
δq=δJ=δC=0 and the variations of the row matrix and right side vanish.
Differentiating (7) gives T δθ=0. Positivity and the formulas in BX05
force δω=δμ=δh=δg=0. On a non-nodal patch δb=δa=0. Analytic continuation
of the variations, followed by continuity at zero, gives δz=0.

Consequently the scalar point covectors ∂_zN(r), ∂_zf(r), r in the
interior of I, span the full seven-dimensional dual. Otherwise a nonzero
common annihilator would contradict the preceding paragraph. Choose seven
independent rows at the reference. The radii can be made distinct by
continuity. Each row samples either N or f. Denote the resulting map by S.
With s>0 the smallest singular value of dS at the reference in fixed
scaled Euclidean coordinates, take a convex ball where the operator
norm of the derivative change is at most s/2. Integration along a segment
and subtraction of the reference linearization give

    ‖S(z)-S(w)‖₂ ≥ (s/2) ‖z-w‖₂.                              (19)

The inverse function theorem gives a local inverse. Exact inversion of
a perturbed sample in its local image with component error at most e
costs at most 2√7 e/s in parameter norm. A fit in the ball with residual
at most e per component costs at most 4√7 e/s by the triangle inequality.
All seven components of z vary here. Seven independent readings are a
local sufficient design, with no minimality claim on the D3 subset.

19  BX15  FOURTEEN GENERIC RADII ON A FIXED INTERVAL

For almost every ordered tuple of fourteen radii in the interior of I,
reading both N and f at each radius separates all points of Ω and has
injective derivative there. The exceptional set has Lebesgue measure
zero in the space of radius tuples. This says nothing about a particular
preassigned tuple. These are 28 scalar readings.

Proof for distinct parameters. Simultaneously multiply N₀ and ω of
each solution by the same positive c. Then N scales by c, f,a,b are
unchanged and (2)-(3) are preserved. In (7), L and C are unchanged,
J scales by c⁻² and q by c. Full rank is preserved. This transformation
preserves equality of two sampled metrics. Thus when counting collisions
we may set the first solution's N₀ to one by rescaling both solutions.
The enlarged local domain Ω is essential for this counting device. The
reported measurements and the D3 clock convention are unchanged.

The distinct normalized pairs have 6+7=13 coordinates. By BX14 at least
one component of H(z,r)-H(w,r) is not identically zero on the connected
interval. Fix the choice of such a component F. At a collision tuple,
each F(r_i)=0 has some finite order k_i≥1 by analyticity. For each fixed
list of orders use the fourteen equations

    ∂_r^(k_i-1) F(z,w,r_i)=0,       1≤i≤14.

The Jacobian with respect to the radii is diagonal with entries
∂_r^(k_i)F(z,w,r_i)≠0. The implicit function theorem places the
corresponding collision stratum locally inside a C¹ graph of the radii
over the 13 pair coordinates. The graph may contain other points. There
are only two component choices and countably many order lists. For
each stratum a countable subcover of its graph neighborhoods suffices
by second countability. Each image in radius space has measure zero.
Indeed cover the local domains by countably many compact cubes with
bounded derivative. Subdivision into cubes of side δ covers each image
by O(δ⁻¹³) balls of radius O(δ), of total 14-volume O(δ). Hence almost
every tuple avoids every distinct-pair collision simultaneously.

For a zero sampled derivative repeat the argument for the function
d_zH(z,r)v, with v a unit vector in seven dimensions. The domain of
(z,v) has dimension 7+6=13 in local charts. BX14 again supplies a
component not identically zero. The same countable graph argument
proves the derivative claim. Repeated radii are a further null set.

For any good tuple and any fixed compact subset of Ω, the sample map
has a positive lower Lipschitz constant there. If a sequence of ratios
of sample distance to parameter distance tended to zero, pass to limits
of both parameters by compactness. Distinct limits violate injectivity.
At a common limit, the segment estimate used in (19) applies to the
rectangular derivative with positive smallest singular value and rules
out the sequence. No global condition number on all of Ω is asserted.

20  BX16  SMALL SIGNALS AND THE COST OF RECOVERING g

Return to the BX06 center family. Fix two distinct couplings g₁,g₂ in
a bounded positive interval, keeping all other center and mass data
the same, including small λ. On a common fixed radial interval [0,R₀]
where the scaled contraction is valid there is a constant C independent
of these choices and small λ such that

    sup |H(g₁,r)-H(g₂,r)| ≤ C λ³ |g₁-g₂|.                      (20)

Use the maximum over the two components and the interval. To see the
order, let A=a/λ and B=b/λ as in BX06 and set m=λ²m̃. The only coupling
parameter in the scaled equations is κ=λg. The scaled stress ρ/λ² and
p/λ² have bounded derivatives in the scaled variables and κ. Indeed
the scaled potential is [(μ²+κB)A²+h²B²]/2. The mass equation for m̃
has the same regular r² integration factor and f=1-2Gλ²m̃/r. The lapse
exponent in BX02 has an overall λ². The fixed point contraction constant
is bounded away from one on this common ball. Subtract the two fixed
point equations. The scaled trial differences are bounded by C₁|Δκ|,
using the geometric series to absorb the contraction term. The mass
formula then gives |Δm̃|≤C₂r³|Δκ|. Substituting once more into f and the
lapse integral gives |Δf|+|ΔN|≤C₃r²λ²|Δκ|, proving (20).

Take two fixed g values. BX06 gives full rank for each at sufficiently
small λ. The midpoint trace is within C λ³|g₁-g₂|/2 of both exact
metrics in the sup norm. An estimator seeing that trace must err by at
least |g₁-g₂|/2 on one of them. Thus even a continuously sampled metric
with bounded additive error admits no uniform Lipschitz recovery of g
over this local family as λ tends to zero. A fortiori no finite set of
value samples does. This lower bound applies to the local family only.
BX12 explicitly prevents using these examples as isolated D3 objects.

Checks for any proposed reconstruction

  1. Fix G, units, clock, radial calibration, model, phase and parameter
     range before the fit. Use a reference with full rank. Differentiate
     the forward ODE in the seven central/model coordinates to generate
     sensitivity rows. Do not differentiate measured data six times.
  2. Report the chosen scalar readings, coordinate scales, a certified
     lower singular-value bound and a bound on variation of the derivative
     for the fitting ball. Without these, (19) is an existence estimate.
  3. Reserve extra observations for checking the fitted model and its
     boundary conditions. Exclude an inference of independent replication
     from recomputing the same matrix. The nominal determinant in BX06
     concerns a limiting coefficient matrix, not a detector Jacobian.

21  ENDPOINT STATUS AFTER THE AUDIT

Historical WX01, now BX13 by its obstruction alternative
Revision 1 gave the following alternatives.

      Isolated interacting solution                     depends BX01,02,04
      Construct a nontrivial g>0 solution satisfying all of D3 for
      explicit admissible parameters, or establish an obstruction for
      a precisely named parameter range. A complete positive result
      must control continuation, f,N>0, the boundary at infinity and
      finite mass. The local example fixes no asymptotic clock.

Section 17 proves the stated obstruction for the nonempty set (15).
The positive existence problem outside (15) is unresolved. It remains
a common prerequisite within each of the two active tasks below.
Exclusion alone supplies no profile on which to test either one.

Active open endpoints

WX02  Stability of the coupled modes        needs an isolated profile, BX09
      For a specified isolated solution, derive the full constrained
      linearization with a gauge choice and boundary conditions.
      Establish or refute absence of finite-energy growing physical
      modes in the retained scalar and metric variables. The positive
      S energy controls only one decoupled direction.

WX03  Finite measurements for the interacting branch
      Needs an isolated profile and BX05-BX09, BX11-BX13.
      For a specified isolated interacting profile and K as readout,
      determine the eight-sample shape distance after amplitude and
      scale fitting with a declared amplitude range, first without
      nuisance terms, then allowing the baseline span{1,1/i,1/i²}.
      Give a strict separation bound or an exact degeneracy. The finite
      data do not include the metric derivatives of BX05. The goal
      is shape discrimination. BX10 still applies.

Outside this mathematical count, a physical proposal must specify a
preparation mechanism, parameter and unit calibration, separate ordinary
matter measurements, instrument response, prospective uncertainty and
null controls, independent review and external replication. A genuine
U3 extension must break the matched-model equivalence by a separately
justified effect. These requirements remain open for physical Unity.

22  PROVENANCE AND REVIEW RECORD

Source IDs apply to the entire endpoint index. The identifiers below
are repository-supplied commit and Git blob IDs. No content digests
were computed. Attribution for the Observatory and C1 research programme
follows the upstream records of Matthew Chenoweth Wright / Monolithic LLC.
This is a proposed, AI-assisted mathematical contribution. It claims no
upstream endorsement, authorship of the source records, change of license
or right to redistribute the broader source corpus.

[C1] Model, sign convention and allowed scalar triples for BX01-BX16
https://github.com/enuminous/EFMW-Lagrangian/blob/83f9d2ec03e055c6cd09aa6359189161ad1571f6/candidate/CANDIDATE.md
Git blob 916e04935f50cbbf07ddcd81e7c71a02954b1c96

[SS] Isolated static source comparison for BX03 and BX10
https://github.com/enuminous/papers/blob/58bd47e11c9bf9fc3007d668004831252cef4439/research/unity-001/source-screen/README.md
Git blob 8110824c74bdd7e56037aa607f502007c99df92d

[P5] Dimensionless toy profile and nuisance families for BX07-BX11
https://github.com/enuminous/papers/blob/58bd47e11c9bf9fc3007d668004831252cef4439/research/unity-001/phase-5/PHASE5_REPORT.md
Git blob 392bc3466fb7525bb376f034873d3d3d29f1457a

[U] Original U1-U3 requirements, especially observables and discrimination
https://github.com/enuminous/papers/blob/58bd47e11c9bf9fc3007d668004831252cef4439/research/moc-001/UNITY_APPENDIX.md
Git blob e98d0e69ebfd3a312874143454a5003d66637e73

[CB] Layers, evidence classes and research obligations for the whole note
https://github.com/enuminous/Observatory/blob/ef7befe067568713f3a2875fff91af689d5dc586/CONTINUUM_BRIDGE.md
Git blob 8e13b718875623218bb1fd4951576adc68f8cc12

[ZA] Monolithic LLC / EFMW, AI-assisted desk review of revision 1
https://github.com/enuminous/papers/blob/12d9ddf7f3218c8f581c7f51c46e390270705304/research/unity-001/OBSERVATORY_STATIONARY_SCALAR_PAIR_ZOO_AUDIT_2026-12-15.md
Git blob 419020708b24bf1fbbd6d9b628b389ce5b143aa2

Revision date 15 December 2026. Independent reviewer unassigned.
Paper derivations include arithmetic cross-checks in BX06, BX11 and BX13.
There is no empirical dataset, simulation, executable model, formal proof
build or CI receipt associated with this note. No literature priority
assessment has been made.

Reconstruction checks for reviewers

  • BX01-BX04. Differentiate the stress and Z directly. At X=0 the
    center and total mass identities must reduce to the static formulas.
  • BX05-BX06. Reconstruct the five columns from an independent exact metric.
    Solve at five nonsingular points, then test independent rows, θ₃,
    both matter equations and all stress components. Recompute the
    four-row determinant before interpreting the local example.
  • BX07-BX09. Compare m and K separately. A third repeated K value
    on a free D3 solution would contradict (9). Check the clock
    normalization and verify whether a mediator is active.
  • BX10. Expand the matched action and compare both the preparation
    and detector kernels before attributing any physical difference.
  • BX11. Recompute the signed minors and both integer residuals. Test
    whether an amplitude cap comes from independent calibration.
  • BX12-BX13. Check the pressure sign without assuming m≥0. Verify
    (13) with c=2 before c=3, the Komar normalization, and both uses
    of the gradient lower bound in (17). Check the strict polynomial
    inequality on the entire admissible domain, including the boundary
    point of (15) given in section 17.
  • BX14-BX16. Check the dimension count, sampled inverse and noise
    estimate separately. A uniform stability claim on the local family
    would have to survive the two distinct couplings in (20).

Remaining WX endpoints: 2