# Changelog

## Unreleased
- Removed the committed hosted MCP catalogue from this public repository. Validators now read tool names from the public MCP reference.
- Rewrote all 50 Skill descriptions to say when to use the Skill and which Skill to use instead, because clients select Skills from the description.
- Removed the duplicated quality check from 49 Skills and replaced mismatched shared quality rules in 11 Skills.
- Replaced generic Athenous text with guidance for each workflow: what its listed tools can and cannot provide, and what to use instead. Draft saving is mentioned only in the eight Skills that map `schedule_post`.
- Corrected `community-engagement`, which offered draft saving although it only maps inbox updates and notes.
- Added offline tests for descriptions, routing metadata, cross-references and Athenous capability text, plus a [live routing protocol](docs/routing-tests.md). Live ChatGPT and Claude routing has not been measured.
- Expanded `competitor-analysis` into a competitive intelligence workflow with verified Spy discovery, evidence labels and unsupported-metric rules.
- Updated the competitor-analysis benchmark case and MCP scenario notes to match that workflow.
- Reconciled the documented hosted MCP catalogue with the current public reference and a live 52-tool Cursor session.
- Recorded a sanitized read-only Cursor hosted-MCP smoke test. Claude execution remains untested.
- Replaced generic Skill activation text, named per-Skill hosted tools, and added untrusted-content handling.
- Added capability, documentation, security and smoke-ledger validators.
- Recorded a second sanitized Cursor hosted-MCP smoke test, including error paths. Claude execution and the 100-run benchmark remain unverified.
- Closed Copilot review gaps: regeneration now reads the audited capability map, validators reject category drift and incomplete smoke records, secret scans cover workflows and environment files, and copy-only installs document MCP registration.
- Removed internal audit reports, launch playbooks, attribution contracts and live smoke-test evidence from this public repository. Public CI no longer requires unpublished live ledgers.

## 1.0.0
- Added synthetic benchmark cases for all 50 Skills and release validation.
- Added release gates, evaluation records and connection conversion measurement guidance.
- Live client and MCP validation remains a release gate; benchmark cases are not measured results.

## 0.5.0
- Refined output contracts across the 50 Skills with task-specific deliverables.
- Added a reusable output-contract reference for selected workflows.
- Retained optional MCP, manual data inputs, and Claude and ChatGPT packaging.

## 0.4.0
- 23 Skills now offer two data sources when no data was given: a connected Athenous workspace or a pasted export.
- The plugin includes the Athenous connection, which stays off until the user signs in.
- Added one optional "Next step in Athenous" suggestion after each complete result.
- Licensed the 50 `SKILL.md` files under [CC BY 4.0](LICENSE).

## 0.3.0
- Added a copy/paste starter prompt, execution checklist, output contract, example invocation and quality check to all 50 Skills.
- Added Claude Code plugin and marketplace manifests for streamlined installation.
- Expanded README with Claude Code, Cursor and Agent Skills-compatible installation guidance.
- Clarified optional Athenous MCP usage, live-action approval boundaries and the repository's unselected license status.


## 0.2.0
- Rewrote all 50 Skill workflows with distinct domain-specific inputs, steps and deliverables.
- Added task-specific quality gates for strategy, social content, paid media, analytics, SEO and agency operations.
- Strengthened evidence handling, uncertainty disclosure, client isolation and explicit approval boundaries.
- Updated repository documentation to describe the specialized workflow model.

## 0.1.0
- Initial draft catalogue of 50 AI marketing Skills.
- Added shared MCP discovery, security and confirmation guidance.
