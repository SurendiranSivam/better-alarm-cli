# ADR 001: CLI Framework Selection

**Date:** 2026-06-05
**Status:** Accepted

## Context
We need a robust, maintainable way to define command-line interfaces for the alarm clock (add, list, edit, disable). The tool should be intuitive and provide good help text.

## Options Considered
1. **Argparse:** Python standard library.
2. **Click:** Highly popular, decorator-based CLI framework.
3. **Typer:** Built on Click, but uses Python 3 type hints for configuration.

## Decision
We chose **Typer**.

## Justification
Better values modern Python practices. Typer enforces the use of type hints (a requirement for maintainable Python 3.11+ code) and uses them to automatically generate CLI arguments, options, and help text. This drastically reduces boilerplate compared to Argparse and feels more pythonic and explicit than Click.
