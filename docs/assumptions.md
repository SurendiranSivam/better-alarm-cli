# Explicit Assumptions

**Assumption 1: Single User Application**
- **Reason:** The tool is a CLI utility executed on a local workstation. Multi-user isolation, authentication, and role-based access control are out of scope.

**Assumption 2: Local JSON Persistence is Sufficient**
- **Reason:** Given Assumption 1, a lightweight file-based data store (JSON) avoids the setup overhead of relational databases (like SQLite) while providing human-readable state debugging.

**Assumption 3: The System Clock is Trusted**
- **Reason:** The local machine's system clock will be the source of truth for all scheduling. NTP synchronization or time-drift correction is outside the scope of a local CLI tool.

**Assumption 4: Terminal Continuity**
- **Reason:** To trigger alarms, the background scheduler must remain running. The design assumes the user will either run the scheduler in a dedicated terminal pane or as a background process (daemonizing is a future roadmap item; a foreground blocking scheduler command will suffice for the MVP).

**Assumption 5: Local Timezone Dominance**
- **Reason:** Users scheduling tasks locally expect times to be in their local timezone. Strict UTC conversion for persistence is good practice, but for this MVP, local system time logic will prioritize simplicity over global timezone spanning.
