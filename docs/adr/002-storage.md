# ADR 002: Storage Mechanism

**Date:** 2026-06-05
**Status:** Accepted

## Context
Alarms must persist between CLI invocations. The storage needs to be reliable, easy to access, and suitable for a local utility.

## Options Considered
1. **SQLite:** Embedded relational database.
2. **JSON File:** Plain text serialization.
3. **Pickle:** Native Python object serialization.

## Decision
We chose **JSON File** (`~/.better_alarm/alarms.json`).

## Justification
For a single-user desktop CLI application, SQLite's features (concurrency, relational queries, migrations) are overkill and add friction. Pickle is insecure and unreadable outside of Python. JSON is human-readable, easily debugged, and trivially parsed by the standard `json` library. The dataset (list of alarms) will be small enough that reading/writing the entire file into memory is computationally negligible.
