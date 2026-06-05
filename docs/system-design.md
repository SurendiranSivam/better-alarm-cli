# System Design

## Architecture Overview
The Better CLI Alarm Clock employs a layered architecture to ensure separation of concerns, testability, and future extensibility.

### Layers
1. **CLI Layer (`cli.py`)**: Handles user input, argument parsing, and standard output. Uses `Typer`.
2. **Service Layer (`service.py`)**: Contains the core business logic (Alarm lifecycle: create, update, snooze, toggle). Coordinates between CLI, Models, and Storage.
3. **Scheduler Layer (`scheduler.py`)**: A background thread that periodically polls the storage layer for due alarms and executes the trigger logic.
4. **Storage Layer (`storage.py`)**: Abstracts data persistence. Currently implemented as `JsonStorage`, but could be swapped for `SqliteStorage` in the future.
5. **Domain Models (`models.py`)**: Pure Python `@dataclass` definitions representing the `Alarm` entity.

## Data Flow
```mermaid
sequenceDiagram
    participant User
    participant CLI
    participant Service
    participant Storage
    
    User->>CLI: `better-alarm add "in 10m"`
    CLI->>Service: add_alarm(time, category)
    Service->>Storage: load_alarms()
    Storage-->>Service: List[Alarm]
    Service->>Service: Create new Alarm UUID
    Service->>Storage: save_alarms(List[Alarm])
    Storage-->>Service: Success
    Service-->>CLI: Success Message
    CLI-->>User: "Alarm set for 10:45 AM"
```

## Scheduler Flow
```mermaid
sequenceDiagram
    participant Scheduler
    participant Storage
    participant Output
    
    loop Every 5 seconds
        Scheduler->>Storage: load_alarms()
        Storage-->>Scheduler: List[Alarm]
        Scheduler->>Scheduler: Filter enabled & due alarms
        alt Is Due
            Scheduler->>Output: Trigger Alarm (Log/Print)
            Scheduler->>Storage: Update state (e.g. mark triggered)
        end
    end
```
