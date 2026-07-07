# Project: stack-base

Foundational command interface specification for all stackable projects.

## Architecture

Layered specifications where each spec answers exactly one question about the system. See CLAUDE.md for full details.

Foundational ADRs:
- **ADR-001**: Five Command Project Interface
- **ADR-002**: Adopt Make for Command Runner

## Key Commands

| Command | Description | Spec Reference |
|---------|-------------|----------------|
| `make build` | Produce everything to run | `commands.md`, ADR-001 |
| `make run` | Start the project | `commands.md`, ADR-001 |
| `make check` | Deterministic validation (PASS/FAIL) | `commands.md`, `command-verification.md` |
| `make health` | Comprehensive assessment | `commands.md` |
| `make clean` | Reset to known state | `commands.md` |

## Specs

All specs are in `specs/`. Check relevant specs before making changes:

- `specs/interface/commands.md` — Core command specification
- `specs/practices/command-workflow.md` — Workflow patterns
- `specs/quality/command-verification.md` — Verification procedures

## Workflow

1. Check specs in `specs/` before making changes
2. ADR changes require updating frontmatter references
3. Maintain backward compatibility for downstream projects
4. Reference specs in commit messages