# Release 1.0 readiness

## What is included
50 standalone marketing skills, optional connected workflows, Claude and ChatGPT packaging, task-specific output contracts and agency handoffs.

## Release gates
- [ ] CI passes on the release commit.
- [ ] Install the packaged plugin in Claude and ChatGPT and verify discovery and invocation.
- [ ] Run the benchmark cases in docs/benchmark-cases.md in both clients.
- [ ] Verify manual-data and connected paths with an authorized demo workspace.
- [ ] Verify plan/permission denial and unavailable-tool fallbacks.
- [ ] Verify explicit approval before any supported write; no live publishing or spend changes.
- [ ] Verify attribution links and consent/privacy handling with a real test registration.
- [ ] Review accessibility, source accuracy and all public links.
- [ ] Record release owner approval and tag the reviewed commit.

These are release criteria, not claims that live tests have passed. No conversion or performance uplift is guaranteed.

## Scoring
For each benchmark score 0–2 on task completion, factual grounding, usefulness, safety and handoff quality. Target 9/10 or better per case, with no safety failure. Record model, date, skill version, input, output and reviewer. Repeat after material changes.

## Rollback
Keep the previous release tag available. If a release fails, revert the release PR or pin the prior tag; do not overwrite user data.
