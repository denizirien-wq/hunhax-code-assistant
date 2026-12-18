# HUNHAX CODE ASSISTANT

A private-owner-managed, token-efficient coding skill for ChatGPT and compatible agent/skill runners.

## Commands
- `/code` — implement the smallest safe change.
- `/debug` — evidence-based root-cause analysis.
- `/brainstorm` — compare up to three approaches.
- `/solve` — solve technical problems concisely.
- `/review` — review correctness, maintainability, and security.
- `/test` — design and run (when tools permit) focused tests.
- `/context` — reduce project context to the minimum relevant files.
- `/refactor` — improve structure without changing behavior.
- Modifiers: `/diff`, `/full`, `/secure`, `/eli5`, `/explain`.

## Install
Copy `skills/hunhax-code-assistant/SKILL.md` into an environment that supports Agent Skills. For ChatGPT Classic, use its instruction/custom-GPT mechanism if direct skill installation is unavailable.

## Reliability
- Inspect source and logs before diagnosing.
- Prefer minimal, reversible patches.
- Never fabricate execution or test results.
- Use secure defaults and respect the target environment.
- Keep context and output compact without omitting critical details.

## Validation
GitHub Actions checks required files, JSON configuration, skill command definitions, and prompt modules on pushes and pull requests.

## Updates
See [CHANGELOG.md](CHANGELOG.md) and [VERSION](VERSION). Releases are human-reviewed; the assistant must never rewrite its own instructions or publish changes without authorization.
