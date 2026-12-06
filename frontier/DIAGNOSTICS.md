# Zayin engine contracts and verification

These are target interfaces for a checkable implementation. The executable fixtures implement ten deliberately small controls. They do not implement a validated celestial dual, universal actuator or full reference-frame library.

| Engine | Typed input | Required output | Mandatory gate |
| --- | --- | --- | --- |
| **ז-RQRF** Celestial-sphere, w₁₊∞, twistor and octonionic-polytope frame engine | Spacetime signature, metric regime, frame and overlap IDs, observable units, covariance, algebra, basis and non-associative bracket tree | Observable/transform pair, exact convention, support, reachable domain and propagated uncertainty | Round-trip and gauge-covariance tests for permitted transformations. Associative subgroup control. Explicit bracketing for octonionic proposals. Twistor or soft-algebra maps only in their derived domains. |
| **ז-MHE** Cosmohedron facet-inequality and weak-value post-selection type engine | Graph, facet orientations, nesting relation, analytic continuation, counted outcomes, energy and uncertainty budget | Facet/residue certificate and unconditional/conditional estimands with population denominator | Verify exact inclusion, independent residue/factorization, population completeness and a lawful domain before output leaves the solver. |
| **ז-NMQC** Null-infinity CCFT Mellin-comb and non-associative holographic solver | Reachable support, boundary conditions, Mellin strip and cutoffs, process ordering, operator or tensor dimensions, model class and truncation budget | Causal overlap certificate, predictions in confidence bounds, unknown state when model or support is insufficient | Finite-window surface-term tests, explicit asymptotic assumptions, positivity and causal trace checks for an instantiated quantum comb. A holomorphic soft algebra is not a universal dynamics solver. |

## Runtime workflow

1. **Scope.** Declare metric signature, model domain, observer, instrument, link delays and validity range. A local +8 model needs an explicit compactification and a lower-dimensional reduction. Multiple time coordinates require a separate well-posedness argument.
2. **Observe.** Preserve raw data, labels, timing, units, covariances, missingness and independent references. Maintain a second witness whose calibration failure is not shared when feasible.
3. **Certify.** RQRF provides coordinate/data contracts. MHE verifies legal transitions and complete outcome accounting. NMQC evaluates causal support and dynamic consistency. Each can reject or abstain. A downstream engine may not turn an upstream unknown into evidence without resolving it.
4. **Compare.** Include ordinary astrophysical, instrument and analytic controls. Fit or calibrate on one split, report out-of-sample performance on another. Blind labels before any approval to publish a claimed detection.
5. **Recover.** Verify the repair on held-out controls before restoring an output. Actuate only in a controlled laboratory setting with a proven reachable actuator, bounded work and independent supervision. An open physical intervention hypothesis requires a measured coupling, sign, controllable range, accessible lead time and validated energy/stress budget.
6. **Release.** Preserve model revision, calibration inputs, detector masks, solver settings, residuals and contributions. Record abstentions and negative results.

## Numerical acceptance

Exact fixtures use rational operations and integer graph checks. Floating-point versions need an absolute tolerance plus a relative term against a declared signal scale. The tolerance must be below the separation from an injected fault and above independently measured discretization/calibration error. Null-cone approximation must show refinement convergence away from singularities and report cells where the chart fails. For a quantum comb, state the Choi convention, use PSD and partial-trace checks at each time cut, and log truncation against an exact small-system baseline. For a polytopal test, validate signs and containment independently from the code that generated the candidate polytope.

## Sprint and stop rules

| Days | Decision |
| --- | --- |
| 1–15 | Freeze coordinates, units, witness definitions and the first physical null. Find one independent timing reviewer and a mathematical reviewer. |
| 16–35 | Add controlled samples and representative nuisance cases. Implement one independent calibration model and a second exact evaluator for a selected positive-geometry fixture. |
| 36–60 | Blind the first clock experiment. Stop the detection claim on any breached false-alert gate or undefined calibration. Advance mathematically exact results only within their declared domains. |
| 61–90 | Run additional controls for finite-window and causal overlap. Seek independently sourced traces only if provenance and permissions permit. |
| 91–120 | Reproduce independently, publish a negative report when appropriate, and make a stop, redesign or evaluation decision. |

An accepted synthetic fixture establishes that the specified perturbation is distinguishable **in the fixture**. Physical hazard mitigation additionally requires reachable state, a validated intervention and independent measurement of its benefit.

## Physical access and energy bounds

A candidate field requires a specified stress-energy tensor or effective energy accounting, stable initial data in the chosen model, finite bandwidth, and lower-dimensional consistency. For weak perturbations match the interior and exterior across the declared interface. The local conservation equation in a GR regime is ∇μTμν=0 for the total stress energy, with exchange terms for open subsystems. A Riemann curvature scale and local calibration do not set a globally conserved energy.

Measure lead time as t_disturbance − t_first_usable_witness − t_processing − t_response. If this quantity is nonpositive, the specified response cannot precede arrival. For geometry intuition, a 1000-km Earth baseline has a vacuum light crossing of about 3.34 ms, and 1 AU has a crossing of about 499 s. Neither produces warning unless the observable leaves a measurable precursor with the right path and sufficient signal to noise.

Before claiming physical co-regeneration at any scale, report the controlled state, conservation accounting, lower bound on work from the target dynamics, availability of power and sink, and every lost degree of freedom. A passive observer may update a forecast, transfer service, or restore recoverable records where work or control authority for modifying the target is unavailable. Remote acts need a physically allowed path, a feasible control duration and verified local effect.
