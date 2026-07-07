# Project: stack-base

Foundational command interface specification for all stackable projects.

## Architecture

This repository defines the five-command project interface that all stackable projects implement:

| Command | Question | Spec Reference |
|---------|----------|----------------|
| `build` | Can I prepare the project? | `specs/interface/commands.md`, ADR-001 |
| `run` | Can I use the project? | `specs/interface/commands.md`, ADR-001 |
| `check` | Is the implementation correct? | `specs/interface/commands.md`, `specs/quality/command-verification.md` |
| `health` | What is the overall state? | `specs/interface/commands.md` |
| `clean` | Can I reset the project? | `specs/interface/commands.md` |

Foundational ADRs:
- **ADR-001**: Five Command Project Interface
- **ADR-002**: Adopt Make for Command Runner

## Repository Layout

```
.
├── docs/
│   └── adr/                    # Architectural Decision Records
│       ├── 001-five-command-interface.md
│       ├── 002-adopt-make-for-command-runner.md
│       └── 000-template.md
├── specs/
│   ├── interface/
│   │   └── commands.md         # Core command specification
│   ├── practices/
│   │   └── command-workflow.md # How to work with the commands
│   └── quality/
│       └── command-verification.md # How to verify command contracts
├── scripts/
│   └── health.py               # Health check implementation
├── Makefile                    # Reference implementation
└── README.md
```

## Specs

All specs are in `specs/`. Each defines rules for a specific layer:

- **Interface** (`specs/interface/commands.md`): Full command specification with semantics, contracts, and examples
- **Practices** (`specs/practices/command-workflow.md`): Workflow patterns for using the commands
- **Quality** (`specs/quality/command-verification.md`): Verification procedures for command contracts

## Key Files

| File | Purpose |
|------|---------|
| `specs/interface/commands.md` | The authoritative command specification |
| `docs/adr/001-five-command-interface.md` | ADR defining the five commands |
| `docs/adr/002-adopt-make-for-command-runner.md` | ADR selecting Make as command runner |
| `Makefile` | Reference implementation showing how commands connect to specs |
| `scripts/health.py` | Reference health script showing synthesized assessment pattern |

## Workflow

1. This repository defines specifications, not implementation
2. Projects copy relevant specs into their `docs/specs/` directory
3. Projects reference ADR-001 and ADR-002 as foundational decisions
4. Projects implement commands according to `specs/interface/commands.md`

## When Modifying This Repository

1. Changes to `commands.md` affect all stackable projects
2. Updates require updating the ADR with rationale
3. Maintain backward compatibility where possible
4. Version significant changes in the spec frontmatter

## Spec Traceability

| Spec Rule | Enforcement |
|-----------|-------------|
| `commands.md:build` | Makefile `build` target |
| `commands.md:run` | Makefile `run` target |
| `commands.md:check` | Makefile `check` target (PASS/FAIL) |
| `commands.md:health` | Makefile `health` target + `scripts/health.py` |
| `commands.md:clean` | Makefile `clean` target |
| `command-verification.md` | CI validates command contracts |