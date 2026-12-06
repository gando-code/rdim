# Release-triggered pitch preparation

Publish a stable GitHub release when Rdim has a meaningful, reviewable result. Use an independent replication, a documented negative result, or a new benchmark with a clear baseline and limitations. Use a tag that points to a commit containing this workflow. Upload the evidence file to the draft release before publishing. Put exactly one block like this in the release notes:

```rdim-result
{
  "result_id": "reference-witness-example-v1",
  "kind": "negative-result",
  "finding": "State what the evidence actually shows, including the relevant denominator.",
  "scope": "Describe the dataset, limitations, and whether the result is synthetic.",
  "evidence_asset": "replay.zip"
}
```

The supported kinds are `negative-result`, `independent-replication` and `new-benchmark`. Use a new result ID only for genuinely new evidence. Follow-on releases for the same finding should reuse the ID. The automation checks earlier published stable releases and skips reused IDs. Reruns of the qualifying release replace that run's generated artifact.

Open the release's [Actions run](../.github/workflows/outreach.yml) and download **rdim-review-only-pitches**. The Markdown packet contains three Gmail compose links and reviewable bodies. The JSON is available for reuse. These GitHub Actions artifacts are review material on a public repository, so keep partner data, credentials and confidential findings out of the release and its metadata. Preparation does not create mailbox drafts or send messages. Notes must be present at initial publication. Editing release notes later does not trigger preparation.

A release without a marker is skipped. An invalid marker fails the workflow with a diagnostic. For live outreach, inspect the evidence and recipient, then send the selected pitch from Gmail. Automated release publishers should use an authorized identity whose release events can trigger workflows.
