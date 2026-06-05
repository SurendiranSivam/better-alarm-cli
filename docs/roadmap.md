# Future Roadmap

## Phase 1: MVP (Current)
- Core CRUD operations for alarms.
- Local JSON persistence.
- Simple threading-based scheduler.
- Natural language time parsing.

## Phase 2: Enhanced Reliability & Observability
- **Daemonization:** Run the scheduler natively as a background daemon (systemd on Linux, Background Service on Windows) so the terminal can be closed.
- **Structured Logging:** Implement robust JSON-formatted logging using `structlog` for better observability.
- **Audio Output:** Integrate platform-specific audio triggers (e.g., `afplay` on macOS, `winsound` on Windows) instead of just terminal output.

## Phase 3: Productivity Features
- **Smart Reminders:** Integration with local calendar files (ICS) to automatically suggest alarms.
- **Alarm Statistics:** Generate a report showing how often the user snoozes "Coding Session" alarms vs "Meeting" alarms.
- **Syncing:** Add a cloud-sync storage backend module (e.g., AWS S3 or a lightweight serverless DB) while maintaining the local-first architecture.
