# Failure Mode & Recovery Analysis

To ensure robustness, the following failure modes and their respective mitigation strategies have been incorporated into the system design.

## 1. Corrupted JSON Storage
**Scenario:** The `alarms.json` file becomes corrupted due to an interrupted write or manual tampering.
**Impact:** Application crashes on startup or read operations.
**Recovery Strategy:** 
- **Graceful Degradation:** The `storage.py` layer wraps JSON parsing in a `try/except` block.
- **Backup:** Before writing new state, the system creates an `alarms.json.bak`. If the primary file is corrupted, the system attempts to load the `.bak` file and warns the user.
- **Fail-Safe:** If both fail, it initializes a clean state and logs a critical error.

## 2. Unparseable Natural Language Time
**Scenario:** User inputs `better-alarm add "when I feel like it"`.
**Impact:** The `dateparser` fails to resolve a valid `datetime`.
**Recovery Strategy:** 
- The `parser.py` module explicitly catches `None` returns from the parsing library.
- The CLI layer presents a clear, actionable error: "Error: Could not understand the time format. Try 'in 15 minutes' or 'tomorrow at 8am'."

## 3. Scheduler Crash
**Scenario:** An unhandled exception occurs inside the scheduler's polling loop.
**Impact:** Alarms stop triggering silently.
**Recovery Strategy:** 
- The polling loop in `scheduler.py` is wrapped in a broad `Exception` catch block that logs the error and continues the loop, preventing a single malformed alarm from killing the entire background process.
- Structured logging records the exception stack trace.

## 4. Concurrent Write Conflicts (Edge Case)
**Scenario:** User runs `better-alarm add` at the exact millisecond the background scheduler writes state (e.g., marking an alarm as triggered).
**Impact:** Lost update.
**Recovery Strategy:**
- For this MVP, we assume local, sequential usage. 
- *Future Roadmap:* Implement file-based locking (e.g., `filelock` package) in the storage layer to serialize read/write operations.
