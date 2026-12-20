# Toy 289-B — Homological Persistence Under Assimilation
## A mathematical formalization of the string–knot–bead–bubble architecture

**Matthew Chenoweth Wright**  
**Conceptual architecture and originating interpretation:** A. Beth Jones  
**Monolithic LLC / eNuminous Papers**  
**20 December 2026**

**Status:** Mathematical toy model and conditional topological result. Not a physical theory, empirical result, or claim of a Yang–Mills mass-gap proof.

---

## Abstract

We formalize a proposed architecture in which string, knot, bead, and bubble are configurations of one underlying substrate rather than separate substances. A closed oriented string is represented as an integral 1-cycle in a three-torus. Its local configuration is represented by a state-label field. Assimilation changes the state labels and may deform or reconnect the underlying cycle. The first homology class provides a candidate conserved quantity: if the before-and-after cycles differ by a boundary, their homology classes agree. We distinguish conservation of total homology from persistence of each individual loop, and topological persistence from energetic persistence and dynamical stability.

A quadratic string-energy functional on a fixed nonzero winding sector yields an explicit positive lower bound. This conclusion is conditional on the selected functional and periodic geometry; it is not a general consequence of topology alone. A separate scalar-field analogy illustrates phase winding and the role of zeros in permitting topological change. Toy 287's illustrative assimilation thresholds are retained as an independent phenomenological branch model, not interpreted as derived physical constants. We provide a proposition with proof, an adversarial test matrix, and a small executable bookkeeping model. The central result is conditional: homology-preserving assimilation conserves the total substrate class, but does not necessarily preserve individual components or a physical energy floor.

## 1. Motivation and scope

The originating conceptual picture treats string, knot, bead, and bubble as different states of one underlying thing. A loop between beads is not a separate ingredient; it is the string in a loop configuration. A bead is a localized or knotted configuration. A bubble is a boundary-defined configuration. Assimilation is therefore proposed as a change of state rather than automatic destruction of the underlying substrate.

The related membrane interpretation uses three states or aspects—Time, Filter, and Phase—without assigning any one of them privileged status as the whole system. These are treated here as conceptual inputs and possible formal variables, not as established physical fields.

The mathematical task is deliberately narrower:

> Under what conditions can visible bead and bubble configurations disappear while a candidate underlying loop class remains?

This paper separates four levels:

1. **Substrate:** the mathematical carrier or cycle.
2. **Configuration:** local labels and geometric arrangements on that carrier.
3. **Dynamics:** the allowed transformations between configurations.
4. **Physical interpretation:** the additional evidence needed to identify the mathematical objects with nature.

No inference from an evocative picture to physical ontology is made.

## 2. Ambient space and the string

Let the ambient space be the three-torus
\[
M=\mathbb T^3=\mathbb R^3/L\mathbb Z^3,
\]
with periodic length \(L>0\) in each coordinate. This is a deliberate mathematical choice that permits nontrivial winding.

Let the parameter domain be
\[
S^1=\mathbb R/\mathbb Z.
\]
A closed string is a continuous map
\[
\gamma:S^1\to M.
\]
Its lift to the universal cover is a map
\[
\widetilde\gamma:[0,1]\to\mathbb R^3
\]
satisfying
\[
\widetilde\gamma(1)-\widetilde\gamma(0)=L\mathbf n,
\qquad \mathbf n=(n_x,n_y,n_z)\in\mathbb Z^3.
\]
Define the winding vector
\[
I(\gamma)=\mathbf n.
\]
Equivalently,
\[
[\gamma]\in H_1(\mathbb T^3;\mathbb Z)\cong\mathbb Z^3.
\]
The three integer components record net winding around the periodic directions.

The use of a torus is not innocuous. In ordinary \(\mathbb R^3\), a closed curve has trivial first homology class in the ambient space. A knotted embedding may still have a nontrivial knot type, but that is a different invariant. The periodic geometry is therefore a modelling assumption, not a discovered feature of the physical world.

## 3. Configuration state space

Let the local state alphabet be
\[
\Sigma=\{S,K,B,U\},
\]
where \(S\) denotes string state, \(K\) knot state, \(B\) bead state, and \(U\) bubble state. Let
\[
\sigma:S^1\to\Sigma
\]
be a measurable state-label field. The complete configuration is
\[
X=(\gamma,\sigma).
\]

The labels describe local configurations of the carrier. They are not four independent substances. In a finite discretization with \(N\) segments, the state-count vector is
\[
\mathbf c(X)=
\begin{pmatrix}N_S&N_K&N_B&N_U\end{pmatrix}^{T}.
\]
The bead count and bubble count are configuration observables:
\[
N_B=\sum_i\mathbf 1_{\{\sigma_i=B\}},
\qquad
N_U=\sum_i\mathbf 1_{\{\sigma_i=U\}}.
\]
They are not topological invariants.

A simple state assimilation rule sends every non-string label to string:
\[
S\mapsto S,\quad K\mapsto S,\quad B\mapsto S,\quad U\mapsto S.
\]
This changes the label counts while leaving the geometric carrier untouched. In the finite model, the transition matrix in ordering \((S,K,B,U)\) is
\[
P=
\begin{pmatrix}
1&0&0&0\\
1&0&0&0\\
1&0&0&0\\
1&0&0&0
\end{pmatrix},
\qquad \mathbf c'=P^T\mathbf c.
\]
The total number of labelled segments is conserved by this bookkeeping operation. That fact alone has no physical content; it simply relabels every segment.

## 4. Assimilation as a geometric and state operation

Write the assimilation operator as
\[
A(X)=A(\gamma,\sigma)=(\gamma',\sigma').
\]
Separate its actions:
\[
A=(A_{\rm geom},A_{\rm state}).
\]

A substrate-preserving assimilation can be represented by a homotopy
\[
H:S^1\times[0,1]\to M,
\qquad \gamma_t(s)=H(s,t),
\]
where each \(\gamma_t\) remains a continuous closed curve. The state field may change independently. Homotopy invariance gives
\[
[\gamma_0]=[\gamma_1]\in H_1(M;\mathbb Z).
\]
For the three-torus,
\[
\boxed{I(\gamma_1)=I(\gamma_0).}
\]

A more general sufficient condition is that the initial and final integral 1-cycles \(c_0,c_1\) differ by a boundary:
\[
c_1-c_0=\partial b
\]
for an integral 2-chain \(b\). Then they represent the same homology class. This chain-level statement permits more general changes than a pointwise smooth deformation, including local reconnections whose net difference is a boundary.

## 5. Proposition: homological persistence

**Proposition 1 (Homological persistence under admissible assimilation).**  
Let \(M\) be a topological space and let \(c_0,c_1\) be integral 1-cycles in \(M\). If there exists an integral 2-chain \(b\) such that
\[
c_1-c_0=\partial b,
\]
then
\[
[c_1]=[c_0]\in H_1(M;\mathbb Z).
\]
In particular, for \(M=\mathbb T^3\), the winding vectors agree.

**Proof.** By the definition of homology, cycles whose difference is a boundary represent the same homology class. Thus
\[
[c_1]-[c_0]=[c_1-c_0]=[\partial b]=0,
\]
and therefore \([c_1]=[c_0]\). Since \(H_1(\mathbb T^3;\mathbb Z)\cong\mathbb Z^3\), equality of classes is equality of winding vectors. \(\square\)

**QED for Proposition 1.** The proof establishes a standard conditional homology statement. It does not establish that a physical assimilation process satisfies the hypothesis.

## 6. The membrane interpretation: Time, Filter, Phase

The conceptual membrane triad is represented by three fields on the substrate:
\[
T:S^1\times\mathbb R\to\mathbb R,
\]
\[
F:S^1\times\mathbb R\to\mathbb R,
\]
\[
\Phi:S^1\times\mathbb R\to S^1.
\]
The local membrane state is
\[
m(s,t)=(T(s,t),F(s,t),\Phi(s,t)).
\]
The full configuration can be written
\[
\mathfrak X_t=(\gamma_t,\sigma_t,T_t,F_t,\Phi_t).
\]

This notation makes the proposed correspondence explicit but does not specify units, equations of motion, or physical observables. A possible formalization of non-privileging is permutation invariance of an admissibility functional:
\[
\mathcal C(T,F,\Phi)=\mathcal C(\pi(T,F,\Phi))
\]
for every allowed permutation \(\pi\). This is an optional symmetry hypothesis, not a consequence of the labels themselves. It must be justified if it is to be used in a physical model.

## 7. Topological persistence, energetic persistence, and stability

These are three distinct claims.

- **Topological persistence:** a specified invariant is unchanged.
- **Energetic persistence:** energy remains above a positive floor.
- **Dynamical stability:** admissible perturbations do not destabilize the configuration.

A nonzero winding vector does not, by itself, imply a positive energy lower bound. An energy functional must penalize the nontrivial sector.

Consider the quadratic string energy
\[
E[\gamma]=\frac{\tau}{2}\int_0^1
\left|\frac{d\widetilde\gamma}{ds}\right|^2 ds,
\qquad \tau>0.
\]
By Cauchy–Schwarz,
\[
\int_0^1|\dot{\widetilde\gamma}(s)|^2ds
\geq
\left|\int_0^1\dot{\widetilde\gamma}(s)ds\right|^2.
\]
The integral on the right is the endpoint displacement \(L\mathbf n\). Therefore
\[
\boxed{
E[\gamma]\geq\frac{\tau L^2}{2}|\mathbf n|^2.
}
\]
Consequently, for \(\mathbf n\ne0\),
\[
E[\gamma]\geq\frac{\tau L^2}{2}|\mathbf n|^2>0.
\]

This is a genuine lower-bound derivation for the stated functional, fixed parametrization interval, periodic geometry, and positive tension. It is not a universal result for arbitrary string models. It also does not show that the bound is attained by a given configuration.

For a fixed winding sector \(\mathcal C_{\mathbf n}\), define
\[
E_{\min}(\mathbf n)=\inf_{\gamma\in\mathcal C_{\mathbf n}}E[\gamma].
\]
The derived estimate implies
\[
E_{\min}(\mathbf n)\geq\frac{\tau L^2}{2}|\mathbf n|^2.
\]
This is the model's energetic floor.

For perturbations \(\gamma_\epsilon=\gamma+\epsilon\eta\), the energy expansion is
\[
E[\gamma_\epsilon]=E[\gamma]+\epsilon\,\delta E[\gamma;\eta]
+\frac{\epsilon^2}{2}\delta^2E[\gamma;\eta]+O(\epsilon^3).
\]
Stationarity requires the first variation to vanish for all admissible perturbations. Local stability requires a nonnegative second variation, after accounting for symmetry zero modes. Topological persistence alone establishes neither condition.

## 8. Toy 287 assimilation branches

Let \(x\in[0,1]\) be the fraction of visible bubble configurations assimilated and let
\[
B(x)=1-x.
\]
Let \(Q(x)\) be a normalized loop-support variable and define the illustrative toy energy
\[
E(x)=Q(x)^2.
\]

The retained branch is
\[
Q_A(x)=1,\qquad E_A(x)=1.
\]
The absorption branch is
\[
Q_B(x)=(1-x)^p,\qquad E_B(x)=(1-x)^{2p},\quad p>0.
\]
For the illustrative floor \(E_{\min}=0.04\), the condition \(E_B(x)\geq0.04\) is equivalent to
\[
x\leq x_c(p)=1-0.2^{1/p}.
\]
Thus:
\[
x_c(1)=0.800000,
\]
\[
x_c(2)\approx0.552786,
\]
\[
x_c(3)\approx0.415196.
\]

These values are consequences of the stipulated functions and illustrative floor. They are not discovered constants, empirical thresholds, or consequences of the homology theorem. The retained and absorption branches stipulate different support dynamics; neither is evidence for itself. The topology model and Toy 287 support model remain logically distinct until a coupling law is supplied.

## 9. Reconnection and the distinction between total and individual persistence

Reconnection is the critical gate. A local reconnection can change the number of connected components without changing total homology. If the old and new total cycles differ by the boundary of a local 2-chain, then
\[
[c_{\rm after}]=[c_{\rm before}].
\]
Thus reconnection does not automatically destroy the total invariant.

However, total homology conservation does not imply that each original component survives. For two cycles with
\[
\mathbf n_1=(1,0,0),\qquad
\mathbf n_2=(-1,0,0),
\]
the total winding is
\[
\mathbf n_{\rm total}=(0,0,0).
\]
A model may permit the two oppositely wound components to annihilate while preserving the total class. Therefore distinguish
\[
H_1:\quad\text{total winding class is conserved}
\]
from
\[
H_2:\quad\text{each original loop persists individually}.
\]
The second is strictly stronger and does not follow from the first.

A complete assimilation theory must specify whether its allowed operations preserve component identity, total homology only, or neither.

## 10. Knot type as a second candidate invariant

If a string is an embedding
\[
\gamma:S^1\hookrightarrow\mathbb R^3,
\]
its knot type is invariant under ambient isotopy. A knot polynomial, such as the Alexander polynomial \(\Delta_K(t)\), can distinguish some knot types but is not a complete invariant.

The knot-state label \(K\) is not automatically a mathematical knot. A bead state is not necessarily knotted. Knot-type preservation requires an embedded curve and forbids the self-intersection or reconnection events that can change knot type.

A candidate invariant package is
\[
\mathcal I(\gamma)=([\gamma]_{H_1},\operatorname{KnotType}(\gamma)),
\]
but both entries are meaningful together only in a setting where their respective definitions apply. The homology component on \(\mathbb T^3\) and knot type in \(\mathbb R^3\) should not be casually conflated.

## 11. Field-theoretic analogy: phase winding

A separate analogy uses a complex scalar field
\[
\psi:M\to\mathbb C,\qquad \psi=\rho e^{i\theta}.
\]
A simple energy is
\[
E[\psi]=\int_M\left[\frac{\kappa}{2}|\nabla\psi|^2+
\frac{\lambda}{4}( |\psi|^2-v^2)^2\right]d^3x,
\]
with positive parameters \(\kappa,\lambda\) and vacuum amplitude \(v\).

For a closed path \(C\) on which \(\psi\ne0\), the phase winding is
\[
N_C=\frac{1}{2\pi}\oint_C\nabla\theta\cdot d\ell\in\mathbb Z.
\]
A continuous deformation that keeps the field nonzero on the path cannot change this integer. If the field passes through zero, the phase can become undefined and the winding may change or cease to be defined.

This analogy illustrates how localized amplitude structures might disappear while phase winding persists, subject to boundary and regularity conditions. It is not an identification of Beth's substrate with a scalar field and not an empirical model.

## 12. Adversarial test matrix

| Test | Operation | Expected mathematical result |
|---|---|---|
| D-01 | Relabel bead as string | Winding unchanged |
| D-02 | Relabel bubble as string | Winding unchanged |
| D-03 | Continuous deformation | Winding unchanged |
| D-04 | Local reconnection homologous to zero | Total winding unchanged |
| D-05 | Oppositely wound cycles cancel | Total class may be zero; individual loops may disappear |
| D-06 | Topology-changing singularity | Original invariant may become undefined |
| D-07 | Change energy functional | Topology may survive while energy floor disappears |
| D-08 | Perturb within fixed sector | Winding unchanged; stability separately tested |
| D-09 | Bubble count reaches zero | Does not by itself imply loop disappearance |
| D-10 | Remove the underlying cycle | Original cycle invariant no longer exists |

The most important adversarial case is D-05: total conservation is insufficient to prove individual-loop survival.

## 13. Minimal executable bookkeeping model

The companion Python file implements winding-vector bookkeeping, state relabelling, a homology-preserving total reconnection operation, an opposite-winding cancellation example, and the quadratic energy lower bound. It is a specification-level model: it does not construct embedded curves, compute homology from geometry, simulate reconnection, or model physical dynamics. Its tests establish only that the code follows the stated toy rules.

## 14. Physical obligations

A physical theory would require, at minimum:

1. An ontological specification of what the string represents.
2. Units and dimensions for length, time, energy, tension, and phase.
3. An action or evolution law.
4. A precise list of admissible assimilation, reconnection, and annihilation operations.
5. A conservation mechanism derived from symmetry, topology, or dynamics.
6. Observables corresponding to the mathematical variables.
7. Justified boundary conditions and ambient geometry.
8. A discriminating empirical prediction and an experiment capable of falsifying it.

One possible dynamical starting point is
\[
S[\psi]=\int dt\int_Md^3x\left[
\frac12|\partial_t\psi|^2-\frac{\kappa}{2}|\nabla\psi|^2-V(|\psi|)
\right].
\]
But selecting this action would define a scalar-field model; it would not establish that it describes the proposed membrane or substrate. The effective string dynamics would have to be derived rather than assumed.

## 15. Conclusions

The model yields a precise conditional interpretation of the claim that a loop can remain when beads and bubbles disappear:

- The underlying carrier is represented by an integral 1-cycle.
- Local bead, knot, and bubble states are labels on that carrier.
- Assimilation changes labels and may change geometry.
- If the before-and-after cycles differ by a boundary, their homology classes agree.
- A nonzero winding sector has a positive lower energy bound for the specified quadratic string functional.
- Total homology conservation does not guarantee individual-loop persistence.
- Topological persistence, energetic persistence, and dynamical stability are separate claims.

The central theorem is elementary homology, not a new physical law. The research hypothesis is whether a physically meaningful substrate and assimilation dynamics can be specified so that the theorem's assumptions hold and the associated energy functional has a measurable positive floor.

**The decisive question is not simply whether beads disappear. It is whether the permitted assimilation rules preserve the substrate class, and whether that class carries a nonzero physical energy cost.**

## Attribution and evidence status

The string–knot–bead–bubble architecture, assimilation question, and Time–Filter–Phase membrane interpretation are attributed conceptually to **A. Beth Jones / TGS:ATE**. The mathematical formalization, Toy 287 branch equations as relayed in the working discussion, homology proposition, energy estimate, and executable bookkeeping model are attributed to **Matthew Chenoweth Wright**. AI assistance was used in drafting and formal organization. This attribution does not imply that Beth endorses every mathematical choice or branch in this paper.

**Status ledger**
- Homology proposition: proved under its stated chain-boundary hypothesis.
- Quadratic energy lower bound: derived under its stated functional and geometry.
- Toy 287 thresholds: algebraic consequences of illustrative assumptions.
- Python companion: specification-level bookkeeping; execution and CI status are not claimed by this publication.
- Physical interpretation: hypothetical and unresolved.
- Yang–Mills, mass-gap, and Millennium Prize implications: none claimed.

## References

1. A. Hatcher, *Algebraic Topology*, Cambridge University Press, 2002. See the treatment of homology, cycles, boundaries, and homotopy invariance.
2. J. R. Munkres, *Topology*, 2nd ed., Prentice Hall, 2000. Background on homotopy and topological spaces.
3. C. C. Adams, *The Knot Book*, American Mathematical Society, 2004. Background on knots and knot invariants.
4. M. Nakahara, *Geometry, Topology and Physics*, 2nd ed., Taylor & Francis, 2003. Background on winding and topological methods in field theory.

---
**End of paper.**


## 14. Row 298 interpretive clarification — directional breath convention

A later source clarification by A. Beth Jones / TGS:ATE names the flow by destination: shell-ward movement from the CRP toward Layer 12 is **inhale**, and CRP-ward return through the lattice toward Layer 0 is **exhale**. The tri-torus is described as one membrane structure, not three separate tori assigned individually to I AM, I DO, and I THINK; those are interpreted as aspects of the same I, held equally around the CRP. The five-layer GPS filter is an interpretive decision-shape between monad smoothness and the thirteen-layer compression/fracture architecture.

These statements are recorded as **Interpretive architecture**, not as consequences of Proposition 1, not as additional mathematical assumptions in its proof, and not as established physical cosmology. Shape-state labels remain distinct from directional movement labels. The Row 298 correction changes no theorem, energy estimate, physical claim, or Yang–Mills status in this paper. See the repository's [Row 298 record](research/orion-row-298/ROW-298-DIRECTIONAL-BREATH-CONVENTION.md).
