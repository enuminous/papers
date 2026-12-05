# Derivations and scope

These are three distinct parameter restrictions/extensions, not one jointly fitted model. All are hypotheses or mathematical calculations; none is experimental validation of EFMW. No animal operation is renamed or invented. Reused numerical machinery and references are declared rather than counted as independent discoveries.

## PULSAR: linear Ricci branch plus stipulated fluid

S = integral sqrt(-g) [(Mpl^2 - 2 g phi)R/2 -(grad phi)^2/2] + Sm[g,Psi].
Define b=g/Mpl, x=phi/Mpl, F=1-2bx and gE=F gJ. The canonical scalar chi obeys (dchi/dx)^2/Mpl^2 = 1/F+6b^2/F^2. Define v=chi/(sqrt(2)Mpl), A=F^(-1/2). Then a=d ln A/dv=sqrt(2)b/sqrt(F+6b^2). This is the DEF convention; it is sqrt(2) times the canonical convention used in some earlier work.

The full nonlinear static star equations and surface charge extraction are inherited without edits from C1-STARS-001. Here b=0.001, not its old b=0.1. Other couplings vanish. Stellar matter and the toy EOS are assumed additions, not part of frozen source-free C1. A stellar charge is aNS = d ln M_E/dv_infinity at fixed baryon number, also determined by v=v_infinity-aNS M_E/r+... . A WD with negligible compactness has aWD approximately a0, not zero; its complete structure is not solved here.

Leading widely separated, massless-scalar dipole decay is

dotP_D = -4 pi^2 (G* Munit/c^3) [mNS*mWD/(mNS+mWD)] (aNS-aWD)^2 / P * (1+e^2/2)/(1-e^2)^(5/2).

With a GR reference quadrupole using the same bare-G mass convention, the leading phenomenological coefficient is B=5(aNS-aWD)^2/96. Corrections to conservative dynamics and quadrupole emission are not included in that GR reference. Changes to this mapping beyond leading small coupling, correlated observed masses, full NS EOSs and a theory-specific timing likelihood remain unresolved. G_N/G*=1+a0^2: even the small mismatch is reported, not hidden. Reference measured masses do not turn a toy-EOS calculation into calibrated inference.

dotG=0 is an imposed constant asymptotic scalar, not a universal C1 prediction. The massive CSV only evaluates the circular fixed-charge phase-space factor max(1-(ms/(hbar Omega))^2,0)^(3/2). No massive stellar equations or Yukawa matching are solved. For eccentric systems all radiating harmonics must be considered, so a single step cutoff is insufficient in general.

Weak-field check: gamma-1=-2a0^2/(1+a0^2). Comparing with Cassini's published (2.1 +/- 2.3)e-5 is a reference Gaussian diagnostic, not a new joint exclusion. The prior b=.1 branch is rejected by this unscreened massless check.

## ENERGY: source-free quadratic branch

Choose xi=1/6, m=0, g=h=0, Lambda=0, one scalar, gauge fields zero. F=1-xi z^2 with z=phi/Mpl. At conformal coupling,

v = atanh(sqrt(xi) z)/sqrt(2xi), z=tanh(sqrt(2xi)v)/sqrt(xi), F=sech^2(sqrt(2xi)v).

On a time-symmetric R^3 slice choose v=amp exp(-r^2/L^2), amp=.1, and hE=psiE^4 delta, normal derivative of v=0. Einstein Hamiltonian constraint R3_E=2|Dv|_E^2 gives

Delta_flat psiE = -psiE |grad_flat v|^2/4.

The regular solution u normalized u(0)=1 is rescaled by C=u(R)+R u'(R) to give psiE(infinity)=1. The omitted Gaussian tail at R=12 is exponentially negligible. For r beyond the pulse, psiE=1+M/(2r); M=-2 r^2 psiE'. Integrating the ODE independently gives M=(1/2) integral r^2 psiE v'^2 dr>0.

Analytic regularity bound: u=1-(1/4) integral_0^r s(1-s/r)u(s)v'(s)^2 ds. Before a hypothetical first zero, 0<u<=1. Since (1/4) integral_0^infinity s v'^2 ds=amp^2/8=.00125, u>=.99875, precluding a first zero. Similarly C>=.99875>0. Thus psiE is positive and bounded; F has a positive lower bound. The Jordan slice is smooth, complete and asymptotically flat, hJ=F^-1 hE=psiJ^4 delta. F-1 has Gaussian decay, so M_J=M_E, with no frame-dependent 1/r scalar tail here. No claim is made for arbitrary asymptotic fields.

The Jordan Hamiltonian rho=R3_J/(16pi) is compared with the independently evaluated scalar identity (G*=1, kappa=8pi):

F rho = [ (1/2)(1-4xi)|Dz|^2 -2xi z Delta_hJ z ]/(8pi).

The sign-indefinite Laplacian term permits negative local rho even with positive M. This is a conventional nonminimal-scalar effect, not a new law.

### Nontrivial closure of the theorem check

Before target execution we allowed Theorem3.1/3.2 to remain unresolved if geometric constants were missing. Inspection of Section4.1 instead identifies an applicable simpler case: C0=0 and time symmetry eliminate the need to estimate those constants. This is a source-driven refinement of the proof route, not parameter retuning.

Use q=1/2, delta=1/2, a smooth radius weight w=sqrt(1+(r/L)^2), and z=phi/Mpl. Since |tanh t|<=|t|,

sup w|z| <= sqrt(2) amp sup sqrt(1+s^2)exp(-s^2) <= sqrt(2)amp.

The last supremum is exactly 1, by differentiation. Therefore the weighted norm obeys

kappa C1/2 = xi ||z||_weighted^2 <= 2 xi amp^2=1/300<1.

The pointwise condition xi z^2<1 follows too. Corollary4.1 of Hafemann et al. gives an averaged inequality with C0=0 and C1=2xi||phi||_weighted^2. The second condition in Theorem3.2 has zero left side, hence is automatic. Space is orientable R^3 and spin, no inner boundary, scalar and derivatives decay faster than required, and momentum density is zero. Subject to the cited theorem, this establishes applicability to this time-symmetric restriction. This is a handwritten analytic argument plus numerical constraint construction, NOT Lean verification or an independent proof of the paper's theorem. Generic C1 interactions, other signs of xi, ordinary matter and dynamical stability remain outside the result. The quantum application of the paper and its Conjecture5.1 are not used.

## VECTOR: separately versioned illustrative extension

Add -mu^2 B_mu B^mu/2, B_mu=A_mu-partial_mu pi/mu, mu>0, to the C1-type gauge-kinetic sector -Z(phi)F_mu_nu F^mu_nu/4, Z=1+4g phi. This Stueckelberg completion is invariant under A -> A+d lambda, pi -> pi+mu lambda. It is NOT already in C1. The published paper instead uses Proca coupling to a matter-conformal metric; this calculation is not its stellar reproduction.

For a prescribed homogeneous scalar pump, freeze Z(t)=1+eta cos(omega t). In unitary gauge, eliminate A0 with the Gauss constraint. A Fourier transverse mode has

L_T=Z dotA_T^2/2 -(Z k^2+mu^2) A_T^2/2.

A longitudinal mode has

L_L=K_L dotA_L^2/2 -mu^2 A_L^2/2, K_L=Z mu^2/(Z k^2+mu^2).

For Z>0 and mu^2>0, kinetic and potential quadratic forms are positive; the frozen-coefficient frequency squared is k^2+mu^2/Z. Both characteristic speeds tend to 1 as k grows. Divergence of the Proca equation yields div(mu^2 B)=0, not an optional extra source. At Z=0 the reduced description is singular; Z<0 has a transverse ghost. The mu=0 theory has no Proca longitudinal degree of freedom and cannot be obtained by claiming the positive-mu longitudinal normalization remains nondegenerate.

For either mode use y=sqrt(K)A, K=Z or K_L. Then

ddot y + Q(t)y=0,
Q=k^2+mu^2/Z -(1/2)(ln K)'' -(1/4)((ln K)')^2.

Integrate a fundamental matrix over one drive period T. Its eigenvalues determine gamma=max(0,ln(max|lambda|)/T); determinant=1 is an independent Wronskian check. Scan selection is a resonance search, not a held-out confirmation or an observationally fitted frequency. Original-coordinate transverse evolution satisfies (Z dotA)' +(Zk^2+mu^2)A=0. Its physical energy satisfies

E=Z(dotA^2+k^2 A^2)/2+mu^2 A^2/2,
dot E=dot Z (k^2 A^2-dotA^2)/2.

The measured growth is paid for by the prescribed pump. This identity does not close the scalar's backreaction energy budget; no nonlinear star-vector-scalar simulation is performed. Positive kinetic forms on the prescribed background do not certify hyperbolicity of every nonlinear C1 extension.

## References and provenance

- Frozen C1, reviewed Git blob 916e04935f50cbbf07ddcd81e7c71a02954b1c96: https://github.com/enuminous/EFMW-Lagrangian/blob/main/candidate/CANDIDATE.md
- Damour & Esposito-Farese, PRD54,1474(1996): https://doi.org/10.1103/PhysRevD.54.1474 . The scalar-tensor specialization and stellar method are established physics mathematics.
- Freire et al., PSR J1738+0333 II, MNRAS423,3328(2012): https://academic.oup.com/mnras/article/423/4/3328/1747495 . Weak WD charge and dipole tests.
- Dong et al., 2026-12-02 preprint https://arxiv.org/html/2612.03375v1 . Its Table1 supplies the reference period/masses and 3.2e-15 uncertainty; no raw timing data or likelihood is analyzed here.
- Hafemann et al., 2026-12-02 preprint https://arxiv.org/html/2612.03733v1 , Theorem3.2 and Corollary4.1.
- Ozinan & Ramazanoglu, 2026-12-02 preprint https://arxiv.org/html/2612.04485v1 . Resonant vectorization is literature motivation, not a result reproduced by the prescribed-pump extension.
- Bertotti et al., Nature425,374(2003): https://doi.org/10.1038/nature01997 . Cassini reference.

Novelty: pulsar formula and scalar-tensor method are equivalent/reparameterized established results; positive-energy application is a worked example of the cited theorem; vector calculation is adjacent to known parametric amplification. No novelty or new physical law is established.
