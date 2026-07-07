# stack-base

The foundational command interface specification for all stackable projects.

Every project, regardless of language, framework, or platform, should expose the same five top-level commands. This repository defines those commands as a specification that other projects can implement and extend.

## Philosophy

A coding project should expose a very small, consistent API. The commands answer the five questions every developer has:

| Command  | Question                                  |
| -------- | ----------------------------------------- |
| `build`  | Can I prepare the project?                |
| `run`    | Can I use the project?                    |
| `check`  | Is the implementation correct?            |
| `health` | What is the overall state of the project? |
| `clean`  | Can I reset the project?                  |

## Design Principles

1. **Language agnostic** — Command names and semantics remain consistent across ecosystems.
2. **Minimal surface area** — Five commands cover the complete developer lifecycle.
3. **Predictable** — Every project behaves the same regardless of implementation.
4. **Opinionated** — `health` provides synthesized assessments and prioritized recommendations, not just metrics.
5. **Extensible** — Projects can add domain-specific subcommands without changing the core command set.

## Repository Layout

```
.
├── docs/
│   └── adr/                   # Architectural Decision Records
│       ├── README.md
│       └── 000-template.md
├── specs/
│   ├── interface/
│   │   └── commands.md       # Core command specification
│   ├── practices/
│   │   └── command-workflow.md
│   └── quality/
│       └── command-verification.md
├── .gitignore
└── README.md
```

## The Command Specification

### build

Produces everything necessary to use the project.

**Result:** Project is ready to run.

### run

Starts the project.

**Result:** Project is running.

### check

Runs deterministic validation. Pass/fail quality gate.

**Result:** `PASS` or `FAIL` with specific failure counts.

### health

Produces a comprehensive assessment of the project's condition, trajectory, maintainability, and risk.

**Result:** Synthesized engineering assessment with strengths, risks, and recommendations.

### clean

Returns the project to a known clean state.

**Result:** Project is clean.

## Using This Specification

1. Copy the relevant spec files into your project under `docs/specs/`.
2. Reference them from ADRs when deciding on build systems, CI/CD, and tooling.
3. Implement the command interface in your chosen language/tool.
4. Extend with domain-specific subcommands as needed.

## Relation to stackable-specs

This repository is part of the [stackable-specs](https://github.com/stackable-specs) ecosystem. While `stackable-specs/specs` defines layered specifications for various concerns (language, platform, interface, etc.), `stack-base` defines the foundational command interface that all stackable projects should implement.

The `commands.md` spec in this repository should be referenced by any project ADR that defines how developers interact with the project.