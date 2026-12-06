# Rdim — Pluriversal Resilience and Verification

Rdim is a research-stage effort from Mobility Moves, LLC on **what can be observed, what can be falsified, and what can be recovered** when environmental signals, data pipelines, or physical models are uncertain. The current engineering problem is passive detection: distinguish a coherent transient from correlated clock or transfer artifacts, test it blind, and tell an independent reviewer exactly what would invalidate the result.

The broader portfolio retains high-dimensional, quantum-gravity and cross-substrate continuity hypotheses. Each claim records its model domain, proposed coupling, observable, confounders, stage and disconfirmation rule. Physical interpretations and laboratory analogues have separate readiness records.

## Start here

| Track | What to read |
| --- | --- |
| Complete source inventory | [140 threat and 140 recovery entries](frontier/source-catalog/README.md), starting with 7+3D |
| Ten higher-dimensional threat and recovery pairs | [Frontier register](frontier/README.md) and [full specifications](frontier/SPECIFICATIONS.md) |
| Zayin diagnostic architecture | [Interfaces, gate rules, and 120-day sprint](frontier/DIAGNOSTICS.md) |
| Forecasting and reachability | [Likelihood limits and ten reviewer questions](frontier/QUESTIONS_AND_RISK.md) |
| Sponsor and partner portfolio | [Public portfolio index](portfolio/README.md) and [visual atlas](portfolio/09-visual-atlas.md) |

The frontier catalog ranks research priority. Empirical cosmic rates remain unidentified. The ten exact diagnostics exercise one baseline, one mutation and one stipulated recovery or abstention per case. They do not substantiate physical cosmic detections. A verified causal limit can yield abstention or a continuity plan.

```sh
python3 frontier/source-catalog/check_catalog.py
python3 frontier/zayin_diag.py | diff -u frontier/zayin_results.json -
```

## Status

| Item | Status |
| --- | --- |
| Seven-channel timing experiment | Reproducible synthetic smoke test with a failed null-alert gate |
| Independent rerun | Open request for a methods or timing reviewer |
| Field data | Candidate data sources identified; no field validation yet |
| Theoretical architecture | Proposed contracts and bounded proxy experiments |
| Sponsor readiness | Available for a zero-cash review or a scoped replication discussion |

The earlier [RSpheres optical-follow-up study](https://github.com/gando-code/rspheres/blob/main/reports/baseline-2026-12-03.json) also missed its gate. That 4,000-case synthetic study had a different objective and dataset. Rdim's timing statistics below come from a separate replay.

## Reproduce the result

Python 3.10+ and its standard library are sufficient. The experiment makes no network calls.

```sh
python3 rdim_benchmark.py
python3 rdim_benchmark.py | diff -u benchmark_results.json -
```

One seed generates 200 calibration windows and 300 test windows per scenario. All estimates here are conditional on this generator.

| Held-out condition | Mean alerts | Median alerts | Interpretation |
| --- | ---: | ---: | --- |
| Gaussian null | 2/300 | 3/300 | Both miss the proposed zero-alert test gate |
| Coherent injection | 300/300 | 300/300 | Strong injected feature under the simulated conditions |
| One contaminated sensor | 300/300 | 26/300 | Median is less sensitive to the chosen single-channel nuisance |

Both detectors scan eight-sample windows. The toy data do not represent real clock noise. The next study adds site- and transfer-correlated noise, missing channels, independent clock references and a blinded held-out split. With 300 independent null blocks and zero alerts, the exact one-sided 95% upper bound is about 0.994%. Dependence requires another sampling model. The next gate also requires a prespecified detection floor and nuisance-routing criterion.

## Research architecture

| Layer | Inputs | Checked output | Limits |
| --- | --- | --- | --- |
| **י-RQRF** | Frame, state, units, calibration covariance and transform | Invariant residuals, uncertainty and explicit transform provenance | Model-specific intrinsic difference and octonionic products retain their own definitions and bracket order |
| **י-MHE** | Typed transition rules, time/energy budget and nested geometry | Independently checkable certificate, counterexample or unknown | Finite checks use explicit computable evaluators; an oracle is a theoretical assumption |
| **י-NMQC** | Certified interventions, causal order, model rank and precision | Constrained prediction, numerical validity, truncation and resource logs | Continuous-field IIT and algebraic null-cone objectives remain model-specific research questions |

The runnable smoke test exercises a narrow observation-side proxy. It does not implement the full three-layer architecture. A future process-tensor comparison must check Choi validity, causal constraints, held-out log loss, runtime and truncation. A physical interpretation of a mathematical feature requires an explicit dynamical link to observable quantities.

## Ten workstreams

1. Reference-frame covariance and convention failures.
2. Distributed clock anomaly discrimination.
3. Exact-arithmetic nested polytope consistency.
4. Verified causal-diamond overlaps.
5. Memory-aware process inference against simple baselines.
6. Postselection controls and unconditional statistics.
7. Octonionic identity, bracketing and triality tests.
8. Observatory null tests and boundary identifiability.
9. Bounded passive recovery under a measured resource budget.
10. Evidence continuity across independent storage and administration.

The immediate pilot focuses on workstream 2. Workstreams 1, 4, 5 and 8 can advance through public toy models and datasets. The rest are separate hypotheses with individual stop conditions. Hypothesis readiness and technology readiness are tracked independently.

## A 120-day plan and decision gates

| Interval | Output and review decision |
| --- | --- |
| Days 1–15 | One independent reviewer, documented nuisance model, cleared inputs and named label custodian |
| Days 16–35 | Versioned baselines, provenance manifests, analytic controls and preregistered gates |
| Days 36–60 | Blinded readout with false-alert bounds, sensitivity, abstentions and resource limits |
| Days 61–90 | If the gate clears and a partner agrees, repeat on approved representative traces |
| Days 91–120 | Independent rerun and a written stop, redesign or evaluation decision |

A negative result is a deliverable. Archive it with the protocol, release identifier, environment, seed and deviations. A revised gate requires fresh held-out cases.

## Collaborate with Rdim

- **Timing and metrology** — identify one shared-reference confounder and the minimum independent witness.
- **Quantum information or mathematical physics** — nominate a small published fixture with a known invariant or strongest negative control.
- **Observatories and continuity operators** — provide a pointer to a cleared public data or recovery example.
- **Government, OEM or sponsorship** — propose a bounded passive research use case, evaluation owner and acceptance rule.

The first ask is a 20-minute review or one written objection. Open an issue when it contains public information. Use a separately agreed channel for proprietary data and review publication rights before sharing. Partner access, budgets and sponsorship remain subject to agreement. The portfolio includes detailed research, sponsorship and collaboration documents, with separate visual illustrations of the proposed analogues.

## Research references

- [Quantum reference-frame covariance](https://www.nature.com/articles/s41467-018-08155-0)
- [Operational Markov condition for quantum processes](https://pubmed.ncbi.nlm.nih.gov/29437441/)
- [Cosmohedra](https://arxiv.org/abs/2412.19881)
- [Algebraic quantization from the null cone](https://arxiv.org/abs/2611.34924)
- [Integrated information theory 4.0](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1011465)
- [Adversarial evaluation of consciousness theories](https://www.nature.com/articles/s41586-025-08888-1)

## License

Rdim's software and tooling are released under the [Apache License 2.0](LICENSE). Original research documentation, illustrations, and synthetic benchmark results are licensed under [CC BY 4.0](LICENSES/CC-BY-4.0.txt) where contributors hold applicable rights. See [license scope and attribution](LICENSES/README.md).

## Daily checks

The [lint and integrity workflow](.github/workflows/lint.yml) runs daily at 16:23 UTC, on pull requests and pushes to main, and by manual dispatch. It checks Python lint, relative Markdown file and image links, source-catalog integrity, and exact reproducibility of both benchmark outputs.

Run the same checks from a Git checkout with Python 3.10 or newer and GNU Make:

```sh
python3 -m pip install -r requirements-dev.txt
make lint
```

## Research verification

The [research verification workflow](.github/workflows/research.yml) adds Python 3.10 and 3.12 checks, source and evidence validation, a file license audit, and invariant checks on proposed changes. The fixed and rotating synthetic timing suites run daily at 16:43 UTC. The extended invariants and citation audit run Mondays at 17:11 UTC. A manual run or push to main runs the complete suite and produces a verifiable replay capsule. [Dependency maintenance](.github/dependabot.yml) proposes weekly updates for Actions and Ruff.

Each timing report records a scientific screen independently of whether the workflow completed. The rotating tests are exploratory and do not consume a blinded acceptance set. The evidence gate covers the structured claim registers, with scientific judgment and approval belonging to reviewers. Citation service failures appear as unverified records. Unversioned arXiv references gain revision tracking after a previous audit is available.

Run the research checks locally from the checkout:

```sh
python3 -m research.claims
python3 -m research.invariants --seed 20261205 --examples 2048
python3 -m research.timing --rotating-seed 20261205
python3 -m research.citations
python3 -m research.capsule /tmp/rdim-replay.tar.gz
```

The capsule packages the committed tree, a SHA-256 manifest, and reproduction commands. The downloadable Actions artifact carries build provenance for the capsule; the attestation does not certify scientific claims.

The [collaboration pilots](research/COLLABORATION.md) cover blinded scoring, portable failure exchange, data-local replication, citation-to-claim routing, and recovery drills.

[Release-triggered pitch preparation](research/RELEASE_OUTREACH.md) creates a review packet when a stable release publishes a marked result with an evidence asset.
