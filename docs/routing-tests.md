# Skill routing tests

Clients choose a Skill mainly from its `name` and `description`. The repository checks that metadata offline. It does not measure how a model routes requests.

## What runs in CI

`tests/test_skill_routing.py` reads the real descriptions and the requests in `tests/skill-routing-cases.json`. It uses shared words as a simple, repeatable baseline and checks that:

- clear requests match the expected description best;
- similar Skills separate, and the five main pairs point to each other;
- ambiguous requests record a sensible primary Skill or the need to clarify;
- unrelated requests match worse than any clear request.

**A pass is not evidence of ChatGPT or Claude routing accuracy.** The requests and descriptions were written by the same author and share vocabulary, so the baseline is easier than real use. "Clarify" is recorded as intended behavior and is not tested offline.

## Live routing test

**Status: NOT RUN.** To measure routing in a client:

1. Install all 50 Skills and confirm that the client lists them.
2. Start a new conversation for each case. Send only the `prompt`; do not name a Skill.
3. Record the client, displayed model, date, Skill selected (or none), and whether it asked a clarifying question.
4. Run every case at least three times in ChatGPT and in Claude. Include the `live` cases, which avoid the descriptions' wording and are not scored offline.
5. Report correct, wrong and no-Skill results separately for each client. Do not combine them with the offline results.

Keep raw transcripts out of this repository, as described in [CONTRIBUTING.md](../CONTRIBUTING.md).
