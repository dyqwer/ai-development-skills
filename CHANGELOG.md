# Changelog

Changes are recorded here before maintainers assign a release version. No release is implied by the Unreleased section.

## [Unreleased]

### Added

- Four independent skills: requirement-analysis, development-planning, code-review and test-generation.
- Conditional references for acceptance criteria, change safety, severity and test design.
- Chinese README, expanded English README, Cursor local installation and usage documentation.
- Contribution guidance and GitHub issue/PR templates.

### Preserved

- Original README introduction and existing MIT license notice.

### Verification scope

- Package structure and content checks are separate from runtime client acceptance.
- No client or cross-platform compatibility certification is claimed.


### Changed — reusable rule integration

- Added risk-scaled delivery guidance and a formal planning format.
- Added plan conformance and risk-based review dimensions with an optional formal report format.
- Added impact-driven coverage and a self-contained QA test plan format.
- Expanded recovery and release handoff planning without adding release execution.
- Kept private project specifics out of the public package and separated change risk from defect severity.

### Changed — 2026-12-04 quality improvements

- Reorganized all four skill entrypoints into triggers, workflow, gates and output, preserving metadata and conditional references.
- Added a repository-owned read-only validator and regression tests for broken packages, links, metadata and redacted disclosure checks.
- Added a GitHub workflow using the same checks, without publishing or write permissions.
- Added repeatable isolated behavior scenarios with a real local function, a separate rubric and explicit evidence limits.
