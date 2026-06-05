# Engineering Journal: CLI Alarm Clock

## Day 1: Requirement Discovery & Project Setup

**Context:**
Received an intentionally vague requirement to build a Python CLI Alarm Clock for a Senior Software Engineer take-home assessment at Better. 

**Questions Raised:**
- Is this for a single user or multiple users?
- Does it need to sync across devices or stay local?
- Does it require a database like SQLite or is JSON enough?
- Do we need an external scheduling service, or does the app stay running?

**Actions Taken:**
- Created `assumptions.md` to constrain the scope pragmatically.
- Drafted `requirements.md` to define functional and non-functional requirements.
- Avoided over-engineering (e.g., rejected Pydantic in favor of Dataclasses, rejected APScheduler in favor of simple Threading).

**Decision:** Use JSON for storage.
- *Reason:* It's a CLI tool intended for local usage. A local JSON file provides adequate persistence without the ceremony of database migrations.

**Decision:** Use Typer for the CLI framework.
- *Reason:* Provides a cleaner developer experience and automatically generates help text and command structures based on type hints, which fits the Python 3.11+ requirement nicely.

---

## Day 2: Implementation & Refinement

**Actions Taken:**
- Implemented the layered architecture (`cli`, `service`, `storage`, `scheduler`).
- Integrated `Typer` and built the CLI interface.
- Integrated `dateparser` to handle complex natural language inputs.
- Wrote unit and integration tests using `pytest`.

**Decision:** Storage recovery mechanism.
- *Reason:* While testing the JSON storage, I realized a partial write could corrupt the state. Added an automatic `.bak` file creation step before writes, and a fallback loader if the primary JSON decode fails. (Documented in `failure-analysis.md`).

**Decision:** Scheduler execution model.
- *Reason:* Instead of building complex OS-daemon logic for the MVP, the `start` command blocks the foreground while running a background thread. This proves the concept simply while leaving actual daemonization for Phase 2.

**Final Review:**
The code is clean, fully type-hinted, and modular. The documentation explicitly shows the "why" behind every "what". Project is ready for submission.
