# Microsoft Sentinel Incident Triage Case Study

| Field | Value |
| --- | --- |
| Review date | 2026-07-19 |
| Scenario | Failed privileged sign-ins followed by success |
| Data source | Synthetic `SigninLogs` records |
| Primary entities | User account and source IP |
| ATT&CK context | T1110 Brute Force; T1078 Valid Accounts |
| Outcome | Escalated for identity containment |

## Scenario

The lab alert contained three failed sign-ins for a privileged account from the same external IP, followed by a successful sign-in three minutes later. The location was expected, so geography alone was not treated as suspicious.

## Detection Logic

```kql
SigninLogs
| extend WindowStart=bin(TimeGenerated, 30m)
| summarize Failures=countif(ResultType != "0"),
            LastFailure=maxif(TimeGenerated, ResultType != "0"),
            FirstSuccess=minif(TimeGenerated, ResultType == "0")
  by WindowStart, UserPrincipalName, IPAddress
| where Failures >= 3 and FirstSuccess > LastFailure
```

The ordering check matters. A successful sign-in earlier in the day should not turn later failures into an account-compromise alert.

## Evidence Reviewed

- User principal name and privileged status.
- Failure and success timestamps in UTC.
- Source IP and location.
- Authentication result codes.
- Sign-ins by the same account from other devices.
- Endpoint activity after the successful sign-in.
- Recent password resets, help-desk tickets, or approved testing.

## Analyst Decision

I would escalate because the successful authentication followed a concentrated failure sequence for a privileged identity. I would not declare compromise from this alert alone.

Immediate actions:

1. Revoke active sessions for the account through the approved identity process.
2. Contact the account owner using a trusted channel.
3. Review MFA results and conditional-access decisions.
4. Search for role changes, mailbox rules, and suspicious endpoint execution.
5. Preserve the alert entities and query results in the incident record.

## False-Positive Review

- Confirm whether the user mistyped a recently changed password.
- Check for an approved penetration test or password-audit exercise.
- Verify whether a trusted VPN or proxy explains the source address.
- Confirm the success genuinely occurred after the failures inside the correlation window.

## Communication Example

> High-priority identity incident: three failed privileged sign-ins from one source were followed by a success within three minutes. Ownership and MFA validation are pending. Sessions should be revoked while downstream activity is reviewed.

## Lessons

- Sequence and time windows are essential to credible detection logic.
- Location is context, not proof of malicious activity.
- A useful incident note records both escalation evidence and plausible benign explanations.
- Identity containment should follow an approved process and preserve investigation evidence.
