# ADR 003: Scheduler & Concurrency Model

**Date:** 2026-06-05
**Status:** Accepted

## Context
The application requires a mechanism to continuously monitor the current time against the list of enabled alarms and trigger them when the time is reached, without blocking the user from running other commands in different terminal windows.

## Options Considered
1. **Cron / OS Task Scheduler:** Relying on the OS.
2. **AsyncIO:** Single-threaded concurrent loop.
3. **Threading (Background Worker):** Standard library threads.
4. **APScheduler:** Heavyweight scheduling library.

## Decision
We chose **Threading (Background Worker)** running in a foreground CLI process (e.g., `better-alarm start`).

## Justification
OS schedulers are highly platform-dependent (Cron on Linux, Task Scheduler on Windows) and hard to configure via a Python CLI without root privileges. `APScheduler` is too heavy for simple polling.
Since we need a long-running process to play sounds or print alerts to the terminal, a simple command that starts a background thread to poll the JSON state while keeping the main thread alive is the most pragmatic and dependency-free solution.
