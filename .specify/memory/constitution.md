<!--
Sync Impact Report

- Version change: TEMPLATE -> 0.1.0
- Modified principles:
	- [PRINCIPLE_1_NAME] -> Content-First
	- [PRINCIPLE_2_NAME] -> Minimal API-First
	- [PRINCIPLE_3_NAME] -> Test-Before-Ship
	- [PRINCIPLE_4_NAME] -> Integration-for-Critical-Flows
	- [PRINCIPLE_5_NAME] -> Simplicity & Backups
- Added sections: `Constraints`, `Development Workflow`
- Removed sections: none
- Templates reviewed:
	- ✅ `.specify/templates/plan-template.md`
	- ✅ `.specify/templates/spec-template.md`
	- ✅ `.specify/templates/tasks-template.md`
	- ✅ `.specify/templates/agent-file-template.md`
- Follow-up TODOs:
	- TODO(RATIFICATION_DATE): set the original adoption date if known
-->

# larm-cms Constitution

## Core Principles

### Content-First
All features and changes MUST prioritize the integrity, portability, and editability of content.
Content is the single source of truth: the system MUST store canonical content in a form that
can be exported and restored (file or SQLite). Rationale: prevents lock-in and enables simple
backups and migrations.

### Minimal API-First
Public behavior of the system MUST be exposed via a small, well-documented HTTP/JSON API
or a single CLI. The API surface MUST be minimal, stable, and versioned. Rationale: keeps
integrations simple and testable for a slim CMS.

### Test-Before-Ship
All changes that affect content flows, API contracts, or storage MUST include automated tests
that demonstrate the expected behavior. Tests are required for bug fixes and features that
touch read/write paths. Rationale: small systems must remain reliable; tests are the safety net.

### Integration-for-Critical-Flows
Integration tests are REQUIRED for critical flows (content create/update/delete, publish,
restore from backup). Unit tests are encouraged for helpers. Rationale: ensures end-to-end
integrity where it matters most.

### Simplicity & Backups
Keep the system minimal: prefer fewer dependencies, a single small database (SQLite or
file-backed storage), and clear migration paths. Automatic or documented backups and
content versioning MUST exist for recovery. Rationale: operational simplicity reduces risk.

## Constraints

- Technology: keep choices lightweight and widely available (e.g., Node.js/Python + SQLite or
	simple file storage). Avoid heavy frameworks unless justified.
- Security: authentication and role-based access MUST be implemented for write/publish flows.
	Password-based login or single sign-on is acceptable; secrets MUST not be stored in plaintext.
- Performance: system targets low-to-moderate traffic; optimize for correctness and simplicity
	rather than high-scale concurrency.
- Data portability: export and import of content MUST be supported in a documented format.

## Development Workflow

- PRs: All changes MUST be proposed via pull requests.
- Tests & CI: PRs that change behavior MUST include or update tests. CI SHOULD run tests and
	basic linting. PRs that break CI are not approved.


## Governance

- Amendment procedure: amendments to this constitution MUST be recorded in this file and follow
	a documented rationale. A proposed amendment MUST be reviewed by project maintainers and
	tested against templates mentioned below.
- Versioning policy: constitution uses `MAJOR.MINOR.PATCH`:
	- MAJOR: incompatible governance changes (remove/rename principles).
	- MINOR: add a principle or materially expand guidance.
	- PATCH: wording fixes, clarifications, or non-semantic edits.
- Compliance: project templates (plans, specs, tasks) SHOULD reference the constitution and
	include a short "Constitution Check" verifying the feature meets any mandated constraints.

**Version**: 0.1.0 | **Ratified**: TODO(RATIFICATION_DATE) | **Last Amended**: 2025-11-25
