# Preregistration and Day-60 Decision Sheet

*Independent Replication*


## Freeze the protocol before new results

Primary endpoint. Per-window false alert rate on independent null blocks in a declared operating range. Protocol records block-generation method, correlation assumptions, label custodian, threshold calibration strategy, PSD and nuisance ranges, intervention mix and handling of missing channels.


## Comparator and denominator

Use arithmetic mean and median for simple controls and a robust multichannel model built on independently referenced telemetry. Each model gets the same information and held-out split. Record valid evaluated windows, abstentions, wrong alerts, detected injections, compute and energy. Report abstentions by scenario and retain their count in headline utility analysis. Retain the maximum over any scanned windows in calibration and evaluation.


## Statistical analysis and stop rules

Set a 1% nuisance false-alert design target and 80% minimum detection at a preregistered amplitude. One-sided exact upper binomial bounds apply to independent trials. For dependence, separate natural clusters, use block-level resampling or justify another sampling design. Use paired uncertainty on sensitivity and baseline difference. Report one primary contrast and control multiplicity across added exploratory families. Enforce reproducible preprocessing, blinded scoring and held-out metadata.


## Decisions at days 30, 60 and 120

Day 30 freeze and have reviewer attempt one counterexample. Day 60 unlock labels, compute gates, sign deviation log and reject the failing configuration. Day 120 commission second-site replay if the benchmark passes, or close with a negative result and a specific follow-up hypothesis. Track an operational and a scientific owner for every open issue.


## Reproduce the current smoke test

Run python rdim_benchmark.py from the archive. Bundled JSON records this turn’s output. Gaussian independent channels have no realistic colored clock or link covariance. The signal is an eight-sample segment of amplitude 3, tested with an eight-sample scan within a 28-sample window. This is a smoke-test setup, with distinct calibration/assessment data under one seeded generator.
