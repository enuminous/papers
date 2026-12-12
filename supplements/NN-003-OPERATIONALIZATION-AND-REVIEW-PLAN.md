# Supplement B. NN-003 Operationalization and Independent Review Plan

**Status:** Candidate design specification; NOT preregistered, NOT independently reviewed, NOT experimentally run.

## B1. Purpose

Convert NN-003 from a general cross-scale analogy into two domain-native measurement plans. The goal is to test whether a common mathematical response form is useful, not to assert a common physical mechanism.

## B2. Nuclear-side candidate: dipole response of a specified nucleus

Nuclear linear-response theory studies the change in an observable under a weak, specified external perturbation. For electromagnetic dipole excitation, a photon probe couples to the nuclear dipole operator; measured photoabsorption strength is related to the nuclear response function. The finite amplitude method is a computational approach for linear response in nuclear collective motion [1].

Candidate variables:
- System: one isotope and an explicitly specified ground-state / excitation regime, selected by a nuclear experimentalist.
- Perturbation: weak electromagnetic dipole probe with calibrated energy and flux, within the valid regime.
- Observable: photoabsorption / dipole strength function, with uncertainty and channel definitions.
- Characteristic scale: a physically justified resonance or separation-energy scale, fixed from independent data or theory before fitting.
- Response: normalized strength as a function of normalized excitation energy; where applicable, separately report branching / decay-channel probabilities.
- Stability concept: define the exact state-retention or decay-channel outcome. If no experimentally meaningful perturbation-survival endpoint is available, use the response function itself and abandon binary-retention language for this domain.

A weak-probe linear-response measurement is not a general stress test. It measures susceptibility / excitation strength in a defined regime. It does not automatically measure robustness, resilience, or recovery.

## B3. Neural-side candidate: auditory sensory gating and recovery

Auditory sensory gating can be assessed by presenting repeated stimuli and measuring attenuation of the response to the second stimulus. Published protocols commonly use paired stimuli and vary interstimulus interval. The phenomenon is methodologically sensitive; one recent study found similar gating for repetitive and novel stimuli under its paradigm and emphasized methodological factors [2].

A potentially more direct alternative is neuronal excitability resilience across timescales. Marom and Marder review complementary feedback mechanisms that contribute to resilience of neuronal excitability over timescales from milliseconds to months [3].

Candidate variables:
- System: one specified auditory pathway/circuit and species/population, selected by a neuroscience team.
- Perturbation: controlled paired auditory stimuli, with prespecified stimulus intensity and interstimulus intervals; optionally a separate controlled task-load manipulation.
- Observable: evoked response to stimulus 1 and stimulus 2, with S2/S1 ratio and absolute amplitudes reported separately.
- Characteristic time: interstimulus interval and recovery interval, selected from literature and pilot data independent of the confirmatory sample.
- Response: gating ratio and recovery curve as functions of normalized interval / perturbation dose.
- Stability concept: retention of a prespecified response property or return toward baseline, not preservation of personal identity or memory.

Sensory gating is not a universal consciousness filter. It is circuit- and state-dependent. S2/S1 ratios can be distorted by changes in S1, arousal, medication, attention, hearing, habituation, and recording quality. Analyze absolute S1 and S2 values, not only their ratio.

## B4. Critical comparability decision

The nuclear candidate naturally yields a spectral susceptibility / strength function. The neural candidate naturally yields stimulus-response attenuation and recovery. These are both response measurements, but they are not automatically the same observable.

Before any pooled or cross-domain fit, independent reviewers must decide whether a common dimensionless response family is mathematically defensible. If not, NN-003 must be narrowed to a formal comparison of response-curve shape with a deliberately modest interpretation, or abandoned. Do not force a common scalar called resilience across incommensurate endpoints.

## B5. Required independent review

### Nuclear reviewer
1. Which isotope and nuclear state provide a clean, experimentally accessible test?
2. Is the proposed weak-probe dipole response the right observable, or is a true perturbation/recovery protocol feasible?
3. What energy and intensity scales are physically justified?
4. Which channels, uncertainties, and selection effects must be included?
5. What result would count against the proposed response-family analogy?

### Neuroscience reviewer
1. Which auditory circuit, preparation, and population provide the cleanest test?
2. Which paired-stimulus / interval paradigm is appropriate?
3. Which EEG, LFP, single-unit, or imaging endpoint is reliable for the chosen preparation?
4. How should state, hearing, attention, habituation, and medication be controlled?
5. What response-family comparison would be meaningful rather than generic curve fitting?

### Independent statistical reviewer
1. Are the two response functions identifiable with the proposed normalization?
2. What null model represents generic, unrelated dose-response behavior?
3. What equivalence / predictive criterion and held-out validation are appropriate?
4. What sample sizes and uncertainty model are needed?
5. Is the comparison informative, or does normalization make it unfalsifiably flexible?

## B6. Decision gate

NN-003 remains **UNRESOLVED / DESIGN STAGE** until a nuclear specialist signs off on a domain-native endpoint, a neuroscience specialist signs off on a domain-native endpoint, and an independent statistician confirms that the cross-domain comparison is identifiable and falsifiable.

No expert has reviewed or endorsed this specification. Requests for critique have been sent, but no responses are included in this publication package. Sending requests does not imply endorsement or collaboration.

## References

1. T. Nakatsukasa and N. Hinohara, “The finite amplitude method for nuclear collective motion,” *European Physical Journal A* 62, 133 (2026). https://doi.org/10.1140/epja/s10050-026-01862-z
2. S. Abdul Gafoor and A. K. Uppunda, “Sensory Gating in the Auditory System: Classical and Novel Stimulus Paradigms,” *Journal of Speech, Language, and Hearing Research* 67(3), 989–1001 (2024). https://doi.org/10.1044/2023_JSLHR-22-00680
3. S. Marom and E. Marder, “A biophysical perspective on the resilience of neuronal excitability across timescales,” *Nature Reviews Neuroscience* 24, 640–652 (2023). https://doi.org/10.1038/s41583-023-00730-9
