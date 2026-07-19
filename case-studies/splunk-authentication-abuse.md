# Splunk Authentication Abuse Case Study

| Field | Value |
| --- | --- |
| Review date | 2026-07-19 |
| Scenario | Password spray against six users |
| Data source | 12 synthetic authentication events |
| Primary entity | Source IP |
| ATT&CK context | T1110.003 Password Spraying |
| Outcome | Source enrichment and affected-user review |

## Scenario

One external source attempted six different usernames against a VPN gateway within 16 seconds. All attempts failed. A separate internal service login was present in the dataset and had to remain excluded.

## Detection Logic

```spl
index=auth sourcetype=authentication action=failure
| bin _time span=15m
| stats dc(user) as unique_users values(user) as attempted_users count as failures by _time, src_ip
| where unique_users >= 5 AND failures >= 5
| sort - unique_users
```

The distinct-user count separates a spray pattern from repeated attempts against one account. The 15-minute window prevents unrelated failures accumulated over a full day from becoming one alert.

## Evidence Reviewed

- Search time range and timezone.
- Distinct users and total failures.
- Source IP and whether it belongs to approved infrastructure.
- Target host and authentication service.
- Successes from the same source after the failures.
- MFA challenges, lockouts, and help-desk contacts.
- Similar activity against other applications.

## Analyst Decision

This alert warrants investigation but not automatic host isolation because no success occurred. The priority increases if the source later authenticates successfully or targets privileged identities.

Triage actions:

1. Enrich the source using approved threat-intelligence services.
2. Search the same source across identity, VPN, and endpoint telemetry.
3. Review the six accounts for subsequent successful sign-ins.
4. Confirm whether an approved security assessment generated the traffic.
5. Apply temporary blocking only through the organisation's change process.

## False-Positive Review

- A misconfigured application may cycle through stored service credentials.
- A corporate NAT address can represent many legitimate users.
- An internal password-audit service may generate a similar pattern.
- Field extraction errors can make multiple events appear to share one source.

## Communication Example

> Six unique accounts received failed VPN authentication attempts from one external source in 16 seconds. No success is present in the validation window. Source enrichment and affected-account review are recommended.

## Lessons

- Detection thresholds need a defined time window.
- SPL should state the data model and required fields.
- A Python validation harness can test logic, but it does not replace evidence from an actual Splunk deployment.
- False-positive notes should influence the response, not sit unused in documentation.
