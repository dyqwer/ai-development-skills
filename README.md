# ai-development-skills
Open-source AI development skills for Cursor and AI coding agents, covering the full software development lifecycle, code review, testing, and engineering best practices.


[简体中文](README.zh-CN.md)

## Available skills

- `requirement-analysis`: define scope, constraints, acceptance criteria and open decisions.
- `development-planning`: inspect impact, sequence implementation tasks and plan validation and recovery.
- `code-review`: report evidence-backed defects with P0/P1/P2 severity.
- `test-generation`: design and implement meaningful tests against real behavior, without mock or stub implementations.

Each directory in `skills/` is an independent Agent Skill. It contains YAML metadata and focused instructions in `SKILL.md`; `references/` is read only when the task needs it. No build step or runtime package is required for the skill content.

## Install and use in Cursor

Copy the selected complete skill folders from `skills/` into your target project's `.cursor/skills/` directory. For detailed Windows PowerShell steps, see [installation](docs/installation.md). Keep the `references/` folders with their skills and never overwrite a local installation without reviewing the differences.

In Cursor Agent chat, type `/` and select the installed skill, for example:

```text
/requirement-analysis Analyze the requested export feature and define acceptance criteria.
/development-planning Plan the implementation from these requirements; do not implement it.
/code-review Review the current uncommitted changes for reproducible defects.
/test-generation Add regression tests for the confirmed defect using the existing test setup.
```

Cursor may also select a skill from its description. See [usage and delivery boundaries](docs/usage.md).

## Format and verification scope

The package follows the [Agent Skills format](https://agentskills.io/specification). Cursor discovery and invocation instructions are based on [official Cursor documentation](https://cursor.com/docs/skills), consulted on 2026-11-27. A documentation check is not an end-to-end client test. No Cursor runtime invocation, other-agent integration, operating-system matrix or marketplace installation is claimed as tested. This repository does not provide a Cursor marketplace package.

## Contribute and maintain

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md), and the [structure guide](docs/architecture.md). Future skills should be added only when complete; planned lifecycle areas are not installed placeholders.

## License

[MIT](LICENSE). The existing license and copyright notice are retained.


## Risk-based delivery

The four skills include risk-scaled analysis, minimal change scope and plan conformance, seven review dimensions, six test coverage dimensions, and self-contained QA plans. Formal plan and report formats are loaded only when needed. Change risk and defect severity remain distinct; confirmation gates follow explicit project or user requirements. See the [integration notes](docs/rule-integration.md) for the adopted methods and boundaries.

## Maintainer validation

Run `python scripts/validate.py` and `python -m unittest discover -s tests -p "test_*.py" -v` after installing `requirements-dev.txt` if needed. See [validation scope and limitations](docs/validation.md) and [isolated behavior scenarios](evaluations/scenarios.md). The GitHub workflow runs static checks and validator regression tests; it does not certify agent behavior or client compatibility.

[Isolated evaluation record (2026-12-04)](evaluations/results-2026-12-04.md)
