# Better Alarm CLI

An AI-assisted, productivity-focused alarm management system built as a response to Better's Senior Software Engineer assessment.

The project demonstrates:

- Requirement discovery
- Architecture decision making
- AI collaboration
- Engineering tradeoff analysis
- Production-quality Python development

The goal was not merely to build an alarm clock, but to showcase how ambiguous requirements can be transformed into a maintainable software product.

## Project Metrics

- Python 3.11+
- 100% Type Annotated
- 80%+ Test Coverage
- 3 ADRs
- 1 Engineering Journal
- 1 AI Collaboration Log
- Structured Logging
- Backup & Recovery Support

## Validation

This project was validated in a clean environment using:

- Python 3.11
- Fresh virtual environment
- `pip install .`
- `pip install -e ".[dev]"`
- `pytest`
- `better-alarm --help`

This ensures the repository can be cloned and evaluated without relying on local machine state.

## Engineering Philosophy
- **Pragmatism over Ceremony**: Uses standard library `@dataclass` and JSON over Pydantic and SQLite.
- **Explicit Decisions**: Architecture choices are documented in `docs/tradeoffs.md` and `docs/adr/`.
- **Failure-Resilient**: Core logic includes JSON corruption recovery and thread-safe exception boundaries (`docs/failure-analysis.md`).

## Installation

Requires Python 3.11+.

```bash
# Clone the repository
git clone <repo_url>
cd better-alarm-cli

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install the application
pip install -e .
```

## Usage

**Add an alarm using natural language:**
```bash
better-alarm add "in 15 minutes" --category "Coding Session"
better-alarm add "tomorrow at 8am" -c "Wake Up"
```

**List all alarms:**
```bash
better-alarm list
```

**Disable or Delete an alarm:**
```bash
better-alarm disable <uuid>
better-alarm delete <uuid>
```

**Self-Documenting & Health Checks (Senior Features):**
```bash
better-alarm explain   # Explains architecture & tradeoffs
better-alarm doctor    # Runs system health checks
```

**Start the background scheduler (run in a separate terminal pane):**
```bash
better-alarm start
```

## Testing
The application uses `pytest` for unit and integration testing.
```bash
pip install -e ".[dev]"
pytest tests/ -v
```

## How AI Improved Development
Better values AI-assisted engineering. In this project, an LLM was used as a pair programmer:
- **Requirement Refinement**: The AI helped brainstorm edge cases (e.g., timezone handling, storage corruption).
- **Test Generation**: Accelerated the creation of `pytest` scaffolding and mock data.
- **Human Oversight**: The AI's architectural suggestions (like using SQLite or heavy scheduling libraries) were explicitly **rejected** by human judgment to maintain a pragmatic, lightweight CLI scope. 
*See `docs/ai-collaboration.md` for a detailed breakdown of rejected AI suggestions.*

## Documentation Index
- [Engineering Journal](docs/engineering-journal.md)
- [System Design](docs/system-design.md)
- [Tradeoffs & ADRs](docs/tradeoffs.md)
- [Failure Analysis](docs/failure-analysis.md)
- [AI Collaboration Log](docs/ai-collaboration.md)
- [Demo Script](demo/walkthrough-script.md)
