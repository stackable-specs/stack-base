# Architecture Decision Records

This directory records decisions that shape how the project implements the command specification.

## What is an ADR?

An Architectural Decision Record (ADR) captures a significant design choice along with its context and consequences. ADRs are useful for understanding why a project is the way it is.

## ADR Format

We follow the [MADR](https://adr.github.io/madr/) (Markdown Any Decision Records) format:

```markdown
# NNN - Title

## Status

{Proposed | Accepted | Deprecated | Superseded}

## Context

What is the issue we're addressing?

## Decision

What are we doing?

## Consequences

What are the impacts?

## Alternatives Considered

What other options did we consider?
```

## ADRs in this Project

ADR records are numbered sequentially and stored in this directory.

## Creating an ADR

1. Copy `000-template.md` to `NNN-short-title.md`
2. Fill in the sections
3. Submit for review

## Relation to Command Specification

When implementing this spec, create ADRs for:

- Choice of build system (Make, just, npm scripts, etc.)
- Command wrapper approach (shell scripts, binary, etc.)
- Health metric collection strategy
- Check tool selection
- Run process management