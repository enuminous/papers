# The Dimensionless Geometry of a Constrained Damped Oscillator

## Exact invariants, differential-equation structure, and the EFMW glitch-transient waveform

**Matthew Chenoweth Wright**  
**With analytical assistance from ChatGPT (GPT-6)**  
**31 December 2026**

## Abstract

Consider the two-parameter transient

\[
f(t;A,\tau)=A e^{-t/\tau}\sin\left(\frac{\pi t}{\tau}\right),
\qquad A>0,\;\tau>0.
\]

Its amplitude and timescale vary, but its normalized shape does not. Under the change of variables \(x=t/\tau\) and \(g=f/A\), every member reduces to the single dimensionless function

\[
g(x)=e^{-x}\sin(\pi x).
\]

This paper identifies the mathematical structure of that waveform, derives its second-order linear differential equation, characterizes its dimensionless parameters, and proves its first-lobe peak invariants. In particular, the unique maximum on \(0\leq t\leq\tau\) occurs at

\[
\frac{t_*}{\tau}=\frac{\arctan\pi}{\pi}
\]

and has normalized height

\[
\frac{f(t_*)}{A}
=e^{-\arctan(\pi)/\pi}\frac{\pi}{\sqrt{1+\pi^2}}.
\]

The waveform is a constrained member of the familiar family of exponentially damped sinusoids, equivalently a free underdamped linear oscillator with a fixed ratio of damped angular frequency to decay rate, \(\omega_d/\gamma=\pi\). We derive the corresponding damping ratio and extend the peak formulas to an arbitrary positive frequency-to-decay ratio. We also distinguish scale invariance from physical universality, and explain why a phase parameter, baseline, or additional recovery component changes the scope of the invariant.

The motivating application is the candidate transient in the [EFMW Neutron-Star Glitch Resonance repository](https://github.com/enuminous/EFMW-Neutron-Star-Glitch-Resonance) and its [published project page](https://enuminous.github.io/EFMW-Neutron-Star-Glitch-Resonance/). The results here are mathematical consequences of a specified waveform. They do not establish that neutron stars exhibit this waveform, that the system is physically resonant, or that neutron decay causes pulsar glitches.

**Keywords:** damped sinusoid; linear ordinary differential equation; underdamped oscillator; dimensionless invariant; scaling; peak-time theorem; pulsar glitch phenomenology.

---

## 1. Scope and object of study

The EFMW glitch-transient proposal contains the term

\[
f(t)=A e^{-t/\tau}\sin\left(\frac{\pi t}{\tau}\right).
\tag{1}
\]

Here \(A\) is an amplitude and \(\tau\) is a positive characteristic time. The term can be embedded in a larger rotational-frequency model, but the present paper studies equation (1) by itself.

The mathematical object is an **exponentially damped sinusoid with a constrained frequency-to-decay ratio**. It is not a new species of function or a new class of differential equation. Damped sinusoidal solutions and underdamped linear oscillators are standard mathematical objects. What is specific to (1) is the dimensionless constraint imposed between its oscillation frequency and its exponential decay rate.

The distinction is important. The formula has exact properties that can be derived and tested. Those properties should not be confused with evidence that a particular physical system realizes the formula.

## 2. Normalization and the universal shape

Set

\[
x=\frac{t}{\tau},\qquad g(x)=\frac{f(\tau x)}{A}.
\]

Then equation (1) becomes

\[
\boxed{g(x)=e^{-x}\sin(\pi x).}
\tag{2}
\]

The parameters \(A\) and \(\tau\) have disappeared. Amplitude scaling and time scaling map every member of the family onto the same dimensionless curve.

More explicitly,

\[
f(t;A,\tau)=A\,g(t/\tau).
\]

Thus the family has two dimensional scale parameters but only one normalized shape. Any two members with positive \(A\) and \(\tau\) are related by a vertical rescaling and a horizontal rescaling. Their dimensionless peak location and dimensionless peak height are identical.

This is a scale-collapse statement. It does not imply that the waveform is universal across physical systems; it says only that all functions defined by equation (1) share the same normalized geometry.

## 3. Differential-equation characterization

Let

\[
f(t)=A e^{-t/\tau}\sin(\pi t/\tau).
\]

Direct differentiation gives

\[
f'(t)=\frac{A}{\tau}e^{-t/\tau}
\left[
\pi\cos(\pi t/\tau)-\sin(\pi t/\tau)
\right],
\]

and

\[
f''(t)=\frac{A}{\tau^2}e^{-t/\tau}
\left[
(1-\pi^2)\sin(\pi t/\tau)
-2\pi\cos(\pi t/\tau)
\right].
\]

Consequently,

\[
\boxed{
f''(t)+\frac{2}{\tau}f'(t)
+\frac{1+\pi^2}{\tau^2}f(t)=0.
}
\tag{3}
\]

Equation (3) is the homogeneous equation of a linear oscillator with viscous-type linear damping. In the standard notation

\[
y''+2\gamma y'+\omega_0^2y=0,
\tag{4}
\]

the parameters are

\[
\gamma=\frac{1}{\tau},\qquad
\omega_0=\frac{\sqrt{1+\pi^2}}{\tau}.
\]

The damped angular frequency is

\[
\omega_d=\sqrt{\omega_0^2-\gamma^2}
=\frac{\pi}{\tau}.
\]

Therefore

\[
\boxed{\frac{\omega_d}{\gamma}=\pi.}
\tag{5}
\]

The corresponding damping ratio is

\[
\boxed{
\zeta=\frac{\gamma}{\omega_0}
=\frac{1}{\sqrt{1+\pi^2}}
\approx 0.3033.
}
\tag{6}
\]

The characteristic exponents are

\[
\lambda_{\pm}=\frac{-1\pm i\pi}{\tau}.
\]

They are a complex-conjugate pair with negative real part, which is the standard signature of an underdamped stable linear mode.

### Interpretation

Equation (1) is therefore exactly the zero-phase free response of an underdamped second-order linear system, subject to the parameter constraint (5). The word *resonance* is sometimes used informally for the proposed physical application, but equation (1) alone describes a free damped response. It does not specify a forcing term, a driven resonance curve, or a physical resonator.

## 4. Peak-time and peak-height theorem

**Theorem 1 (first-lobe peak invariants).**  
Let

\[
f(t)=A e^{-t/\tau}\sin(\pi t/\tau)
\]

with \(A>0\) and \(\tau>0\). On the interval \([0,\tau]\), the function has a unique interior critical point, which is its strict global maximum. Its location and value are

\[
\boxed{
t_* = \frac{\tau}{\pi}\arctan(\pi)
}
\tag{7}
\]

and

\[
\boxed{
f(t_*)=
A e^{-\arctan(\pi)/\pi}
\frac{\pi}{\sqrt{1+\pi^2}}.
}
\tag{8}
\]

**Proof.** Differentiation yields

\[
f'(t)=\frac{A}{\tau}e^{-t/\tau}
\left[
\pi\cos(\pi t/\tau)-\sin(\pi t/\tau)
\right].
\]

The prefactor is positive. Put \(u=\pi t/\tau\), so \(u\in[0,\pi]\). An interior critical point satisfies

\[
\pi\cos u-\sin u=0.
\]

Since \(u=\pi/2\) is not a solution, this is equivalent to \(\tan u=\pi\). There is exactly one solution in \((0,\pi)\), namely \(u_* = \arctan\pi\): tangent is strictly increasing from zero to positive infinity on \((0,\pi/2)\), and is negative on \((\pi/2,\pi)\). The derivative is positive before this point and negative after it. Since \(f(0)=f(\tau)=0\), this critical point is the strict global maximum on the interval. Substitution of \(u_*\), using \(\sin(\arctan\pi)=\pi/\sqrt{1+\pi^2}\), gives (7) and (8). \(\square\)

Numerically,

\[
\frac{t_*}{\tau}\approx0.401906738,
\qquad
\frac{f(t_*)}{A}\approx0.637524861.
\tag{9}
\]

The decimal values are approximations; equations (7) and (8) are the exact statements.

## 5. General damped sinusoid and the role of the ratio

The \(\pi\) in equation (1) is a particular choice of a more general positive dimensionless ratio. Consider

\[
f_r(t)=A e^{-\gamma t}\sin(\omega t),
\qquad A,\gamma,\omega>0.
\tag{10}
\]

Define

\[
r=\frac{\omega}{\gamma},
\qquad x=\gamma t.
\]

Then

\[
\frac{f_r(t)}{A}=e^{-x}\sin(rx).
\]

The first positive lobe ends at \(x=\pi/r\). Differentiation gives the unique maximum in that lobe at

\[
\tan(rx_*)=r,
\]

hence

\[
\boxed{
\gamma t_* = \frac{\arctan r}{r}.
}
\tag{11}
\]

The corresponding normalized peak height is

\[
\boxed{
\frac{f_r(t_*)}{A}
=e^{-\arctan(r)/r}\frac{r}{\sqrt{1+r^2}}.
}
\tag{12}
\]

The EFMW waveform is the special case \(r=\pi\), with \(\gamma=1/\tau\) and \(\omega=\pi/\tau\).

Equations (11)–(12) clarify what is and is not distinctive. The existence of a normalized peak invariant is generic to a damped sinusoid once its dimensionless frequency-to-decay ratio is specified. The numerical constants in (9) follow from the particular choice \(r=\pi\). They are not universal constants of damped oscillation.

## 6. Initial conditions and phase

The zero-phase waveform has

\[
f(0)=0,\qquad f'(0)=\frac{A\pi}{\tau}.
\]

It therefore represents a specific initial-condition choice: zero initial displacement with positive initial slope.

A more general underdamped solution is

\[
f_{\phi}(t)=A e^{-t/\tau}
\sin\left(\frac{\pi t}{\tau}+\phi\right).
\tag{13}
\]

For nonzero \(\phi\), the peak condition becomes

\[
\tan\left(\frac{\pi t}{\tau}+\phi\right)=\pi,
\]

with the relevant branch chosen for the interval and lobe under study. The peak is no longer fixed at equation (7). Thus the constant \(0.401906738\) is an invariant of the zero-phase waveform, not of every phase-shifted damped sinusoid.

This distinction has direct consequences for empirical testing. If phase is fitted freely, the zero-phase peak-time prediction cannot be presented as a parameter-free prediction of the fitted model. A test of the invariant must either fix zero phase in advance for physical reasons or explicitly account for phase as an additional degree of freedom.

## 7. Embedding the transient in a larger signal

A pulsar glitch is not generally represented by equation (1) alone. A phenomenological rotational-frequency model may include secular spin-down, a persistent step, conventional recovery terms, and a candidate oscillatory component. Schematically,

\[
\begin{aligned}
\Omega(t)= {} & \Omega_{\rm sd}(t)
+\Delta\Omega_p H(t-t_g)\\
&+\Delta\Omega_q e^{-(t-t_g)/\tau_q}
\sin\left(\pi\frac{t-t_g}{\tau_q}+\phi\right)
H(t-t_g).
\end{aligned}
\tag{14}
\]

The theorem applies to the isolated zero-phase transient after its baseline and other components have been separated. A maximum measured directly in the total signal need not occur at the isolated component's peak. Parameter covariance, sampling cadence, timing noise, additional recovery terms, and uncertainty in the glitch epoch can all affect an empirical estimate.

The correct observable test is therefore not simply to inspect a plotted total signal and divide its apparent peak time by a fitted timescale. The transient must be identified through a prespecified model and compared with plausible alternatives.

## 8. Mathematical result versus physical interpretation

The results established in this paper are conditional mathematical statements:

- Equation (1) normalizes to the single shape in equation (2).
- It satisfies the second-order linear ODE in equation (3).
- It is an underdamped free response with \(\omega_d/\gamma=\pi\).
- Its zero-phase first lobe has the exact peak invariants in equations (7)–(9).
- The more general damped sinusoid has the ratio-dependent invariants in equations (11)–(12).

The following claims are **not** established here:

- that observed pulsar glitches contain this transient;
- that \(\omega_d/\gamma=\pi\) is selected by neutron-star microphysics;
- that a physical resonance is present;
- that neutron decay drives glitches;
- that the proposed waveform improves on conventional glitch-recovery models.

The neutron-star interpretation requires independent observational and microphysical evidence. In particular, a successful fit would support the presence of a damped oscillatory component, not by itself identify its cause.

## 9. A falsifiable empirical program

A disciplined test should:

1. Select high-cadence pulsar glitch datasets and define inclusion criteria before fitting.
2. Fit a conventional recovery model, including the established step and exponential components appropriate to the dataset.
3. Fit a nested or otherwise carefully controlled model with the candidate transient added.
4. Test the zero-phase constraint separately from a free-phase extension.
5. Penalize additional parameters and compare predictive performance on held-out observations or events.
6. Report uncertainty and identifiability for \(\tau_q\), phase, amplitude, glitch epoch, and conventional recovery parameters.
7. Repeat across multiple glitches and pulsars.
8. Seek independent reproduction by researchers not involved in the model's development.

A positive result should be described at the level it supports: evidence for an oscillatory transient, evidence for the particular dimensionless ratio, or evidence for a physical mechanism. These are separate inferential steps.

## 10. Conclusion

The waveform

\[
f(t)=A e^{-t/\tau}\sin(\pi t/\tau)
\]

is a constrained exponentially damped sinusoid and the zero-phase free response of an underdamped second-order linear oscillator. Its normalized shape is independent of amplitude and timescale. Its defining dimensionless constraint is \(\omega_d/\gamma=\pi\), and this yields exact first-lobe peak-time and peak-height formulas.

The mathematical object is useful because it turns a chosen waveform into a constrained, falsifiable model. The \(\pi\)-dependent peak ratio is exact within that model; it is not, on its own, evidence that nature selects the ratio. The next question belongs to observation and physical modeling: whether real glitch data require this constrained transient, and whether a neutron-star mechanism independently predicts its parameters.

---

## Reference

Wright, M. C. (2026). *EFMW Neutron-Star Glitch Resonance: The Star That Stutters*. Project repository and theorem record. [https://github.com/enuminous/EFMW-Neutron-Star-Glitch-Resonance](https://github.com/enuminous/EFMW-Neutron-Star-Glitch-Resonance). See also the [published project page](https://enuminous.github.io/EFMW-Neutron-Star-Glitch-Resonance/).

## Contribution and evidence note

The motivating waveform and its proposed neutron-star application originate in Matthew Chenoweth Wright's EFMW project. The differential-equation characterization, generalized ratio analysis, and mathematical exposition in this paper were developed with analytical assistance from ChatGPT (GPT-6). The paper does not claim independent peer review, empirical validation, or a new physical law. The elementary derivations are presented in full so that they can be checked directly.
