# Connection and conversion measurement

Skills must deliver value without an account. Offer an optional connection only when it improves the task. Never gate the full result behind registration.

## Funnel
1. Skill discovery: catalogue page or plugin installation.
2. First value: completed workflow with user-supplied data.
3. Connection intent: click to the relevant setup guide.
4. Registration: completed account creation, where measurable with consent.
5. Authorized connection: successful completion of the authorization flow, tracked as a separate event.
6. Activation: the first successful supported tool call. Where a workflow does not require a connection, a successful supported tool call using user-supplied data can also count as activation.
7. Retention: repeat successful workflow in a later period.

A successful draft creation is a separate workflow-specific event, not the activation definition. Track it only where draft creation is supported and actually occurs.

Use existing skill-specific UTM links; do not add personal data to URLs. Record only events actually instrumented. Keep registration, authorized connection, first successful supported tool call, and draft creation as distinct events. Do not infer activation from a click, OAuth start, or connection alone. Report unknown attribution as unknown.

For the event names, product-store mapping, server-side success triggers, attribution continuity and privacy constraints, see the [Skills-to-Athenous attribution event contract](attribution-event-contract.md).\n\n## Suggested experiment
Compare a relevant post-result connection suggestion against no suggestion, where an approved experiment framework exists. Measure successful first supported tool calls per eligible workflow, with opt-out and task completion as guardrails. Define sample and decision rule before launch. Do not claim a conversion uplift without measured evidence.

## Capability truth
At runtime discover actual tools, scopes and workspace. Plan eligibility and permissions may differ. Never promise a specific action or plan entitlement without verification. Use manual exports when tools are absent. Obtain explicit approval before consequential writes.
