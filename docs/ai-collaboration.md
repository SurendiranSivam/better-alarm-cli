# AI Collaboration Log

This project was built using an AI-native workflow, treating the LLM as a pair programmer. However, engineering judgment remained the final authority. This document highlights how AI suggestions were evaluated, accepted, or explicitly rejected.

## 1. Requirement Refinement
**Prompt:** *Act as a Senior Engineer. I need to build a Python CLI Alarm Clock for a take-home assessment. Help me define personas and edge cases.*
**AI Suggestion:** Suggested building a full multi-user system with PostgreSQL and user authentication.
**Decision:** **Rejected**.
**Reason:** Unnecessary complexity for a local CLI tool. A senior engineer scopes pragmatically. Narrowed scope down to a single-user local file-based utility.

## 2. Architecture & Storage
**Prompt:** *What storage mechanism should we use for a Python CLI alarm clock?*
**AI Suggestion:** Strongly recommended `SQLite` via `SQLAlchemy` for robust querying.
**Decision:** **Rejected**.
**Reason:** Dependency overhead. We chose local `JSON` persistence. It's human-readable, requires zero setup, and easily handles the small dataset (e.g., < 100 alarms).

## 3. Concurrency & Scheduling
**Prompt:** *How should I implement the background scheduler to trigger alarms?*
**AI Suggestion:** Suggested using `APScheduler` or `Celery` with Redis.
**Decision:** **Rejected**.
**Reason:** Way too heavy for a CLI tool. 
**Alternative Chosen:** Used the standard library `threading` module to run a simple polling loop while keeping the main process alive.

## 4. CLI Framework
**Prompt:** *What is the best CLI framework for modern Python?*
**AI Suggestion:** Suggested `argparse` because it requires no dependencies, or `Click`.
**Decision:** **Modified**.
**Alternative Chosen:** Chose `Typer` (which wraps Click) because it natively leverages Python 3 type hints, reducing boilerplate and ensuring type safety at the CLI boundary.

## 5. Time Parsing
**Prompt:** *How should I parse natural language time like "in 15 minutes"?*
**AI Suggestion:** Suggested writing complex custom regex matchers.
**Decision:** **Rejected**.
**Alternative Chosen:** Used `dateparser`. Natural language time parsing is notoriously difficult (edge cases like leap years, timezones, "next tuesday"). Delegating this to a proven library is the pragmatic engineering choice.

## Conclusion
The AI accelerated boilerplate generation (like setting up `@dataclass` structures and `pytest` scaffolding), but every architectural decision (Storage, Concurrency, Dependencies) was filtered through the lens of pragmatism, maintainability, and the specific constraints of a local CLI application.
