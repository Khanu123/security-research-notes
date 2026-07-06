# Windows Event Log Triage

## Why It Matters

Windows event logs help analysts investigate authentication, process execution, service changes, and suspicious administrative activity.

## Events Worth Knowing

| Event ID | Meaning | Why It Matters |
| --- | --- | --- |
| 4624 | Successful logon | Confirms access and logon type |
| 4625 | Failed logon | Useful for brute-force and password spray review |
| 4672 | Special privileges assigned | Helps spot privileged account usage |
| 4688 | Process creation | Useful when command line logging is enabled |
| 7045 | Service installed | Can indicate persistence or admin tooling |
| 1102 | Audit log cleared | High-value event for possible defense evasion |

## Evidence To Collect

- Timestamp and timezone.
- Hostname and account.
- Logon type.
- Source IP or workstation.
- Parent and child process where available.
- Related alerts before and after the event.

## Common False Positives

- Admin maintenance.
- Vulnerability scanners.
- Endpoint management tools.
- Password resets causing repeated failed logons.

## Investigation Habit

Never rely on one event in isolation. Correlate identity, endpoint, network, and ticketing context before deciding whether to escalate.
