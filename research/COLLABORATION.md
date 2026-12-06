# Independent replication and recovery

The collaboration workflow publishes five synthetic pilot outputs. Public fixtures contain no collaborator data. External pilots require independently operated sites or a custodian. A passing CI job verifies execution, while the scientific screen is reported separately.

| Workstream | Pilot output | Independent handoff |
| --- | --- | --- |
| Blinded replication | `challenge-result.json` | Custodian commits to feature/label pairing and freezes the submitted prediction digest before opening labels. |
| Open failure exchange | `failure-packet/` | Reproduce the shared-link false alert in the recorded rows. SHA-256 and build attestation provide integrity and provenance. |
| Data-local replication | `federated-result.json` | Run locally and review the envelope for release. Only approved aggregate counts leave the site. |
| Evidence-change routing | `claim-impact.json` | Compare citation digests and review affected claims. Unmapped sources go to a reviewer. |
| Recovery exercises | `recovery-drill.json` | Assign independently administered copies and record real recovery time, energy and missing records if an operator opts in. |

## Custodian protocol

Before evaluation, register the code revision, locked thresholds, scenarios, denominators and stop rules. The software tests a synthetic model and its assumptions. The synthetic screening criterion is zero alerts and abstentions on four specified nuisance cases, plus at least 80% detection in coherent and timing-offset cases. Missing-channel results are reported separately. These thresholds do not qualify a physical detector.

1. Run `python -m research.collaboration prepare public-dir /private/path/labels.json` on a custodian-controlled computer. Record the printed challenge hash externally and share the public bundle alone. Both public and private locations should be custodian-controlled when generated. Keep the salt, labels, and seed private before reveal.
2. An evaluator runs `python -m research.collaboration predict public-dir/challenge.json decisions.json`. Record the prediction digest with the custodian before revealing labels.
3. The custodian runs `python -m research.collaboration score public-dir/challenge.json /private/path/labels.json decisions.json RECORDED_DIGEST scored.json`. Publish the exact denominators, abstentions, and any deviations. External timestamping and role separation are process requirements. The included CI demonstration is synthetic and visible.

## Local site and replay commands

- `python -m research.collaboration site lab-a PRIVATE_ROWS.json lab-a.json` takes JSON pairs of a registered scenario and a boolean or null decision. Keep input rows on site. Read the output before release.
- `python -m research.collaboration combine pooled.json lab-a.json lab-b.json` rejects duplicate pseudonymous site IDs, invalid counts and mismatched versions. It suppresses strata below 20 trials per site and totals supported by fewer than two released sites. These controls do not provide differential privacy or authenticate site identities. Sites are responsible for approval, output review, membership, and managing repeated releases.
- `python -m research.collaboration pilot reports/collaboration` runs all public demonstrations. Optionally pass `--citations reports/citations.json` for real citation metadata. The alert map presently covers selected explicit dependencies and sends any unmatched events to manual review.
- Verify the failure-packet checksum with `sha256sum -c SHA256SUMS` from its folder. Replay by loading the JSON rows and calling `research.timing.score(rows, method)`. The recorded score and threshold identify the demonstrated false alarm.

A real recovery drill should log when the verified restore became available, resource usage, access to a functioning decoder, what was irrecoverable, and any procedural override. CI leaves operational measurements blank.
