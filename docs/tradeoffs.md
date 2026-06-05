# Engineering Tradeoffs

This document outlines the major architectural and technology choices made during the design phase of the CLI Alarm Clock, comparing the chosen approach against alternatives considered.

| Decision | Chosen | Rejected | Reason for Choice |
|---|---|---|---|
| **Storage** | **JSON** | SQLite | SQLite is robust but adds unnecessary complexity (migrations, connection pooling) for a single-user local CLI tool. JSON provides human-readable state, which is great for debugging. |
| **Scheduler** | **Threading** | APScheduler | `APScheduler` is powerful but introduces a heavy dependency. Python's standard library `threading` and `time.sleep` are sufficient for a background worker polling the state without blocking the main process or requiring external services. |
| **CLI Framework** | **Typer** | Click / Argparse | `argparse` requires heavy boilerplate. `Click` is good, but `Typer` leverages Python 3 type hints directly to build the CLI interface. This leads to cleaner, more maintainable, and modern code. |
| **Data Models** | **Dataclasses** | Pydantic | Pydantic is excellent for complex validation, but it introduces overhead. For this local CLI tool with well-defined internal types, standard library `@dataclass` combined with simple validation logic is simpler and sufficient. |
| **Time Parsing** | **dateparser** | manual regex | Natural language parsing (e.g., "in 15 minutes", "tomorrow at 8am") is notoriously complex. `dateparser` solves this elegantly, providing immense product value with a single well-maintained dependency. |
