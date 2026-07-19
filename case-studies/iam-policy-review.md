# AWS IAM Policy Review Case Study

| Field | Value |
| --- | --- |
| Review date | 2026-07-19 |
| Scenario | Overprivileged deployment policy |
| Data source | Synthetic IAM policy JSON |
| Primary entities | Policy statement, actions, resources, principals |
| Outcome | Critical least-privilege remediation |

## Scenario

The policy allowed `iam:PassRole` and broad service actions against every resource. A trust statement also allowed a public principal. The review focused on effective permission risk rather than only counting wildcard characters.

## Evidence Reviewed

- Statement effect and whether it is Allow or Deny.
- Action, NotAction, Resource, and NotResource forms.
- Principal and trust-policy context.
- Conditions for MFA, source restrictions, tags, and ExternalId.
- Specific role ARNs that can be passed.
- Identities and workloads to which the policy is attached.
- CloudTrail evidence showing actual use.

## Findings

| Control | Finding | Severity | Reason |
| --- | --- | --- | --- |
| IAM-004 | `iam:PassRole` on `*` | Critical | Can enable privilege escalation through a more privileged role |
| IAM-005 | Public principal | Critical | Trust is not restricted to an approved identity |
| IAM-001 | Wildcard service action | High | Grants more actions than the workload requires |
| IAM-006 | Sensitive actions without MFA | Medium | Privileged use lacks an additional condition |

## Analyst Decision

`iam:PassRole` on every role is the first remediation priority. A wildcard resource may be unavoidable for a small number of AWS actions, so each service capability must be checked before recommending a resource restriction.

Remediation approach:

1. Identify the exact application actions from logs and ownership records.
2. Restrict `iam:PassRole` to approved role ARNs and services.
3. Replace wildcard actions with an explicit allow-list.
4. Restrict trust principals and require `sts:ExternalId` for third parties.
5. Test the reduced policy in a non-production environment.
6. Monitor denied actions before completing the change.

## False-Positive Review

- Some AWS actions do not support resource-level permissions.
- Managed deployment roles may require broad discovery permissions.
- Service-linked roles use vendor-defined trust relationships.
- `NotAction` inside a Deny statement can be a valid guardrail and should not be treated like Allow/NotAction.

## Communication Example

> Critical IAM risk: the policy permits PassRole across every role and contains unrestricted trust. Restrict the allowed role ARNs and principals before addressing lower-priority wildcard findings.

## Lessons

- IAM semantics depend on Effect, Action form, Resource form, Principal, and Condition together.
- A scanner must distinguish broad Allow statements from defensive Deny guardrails.
- Remediation should preserve the workload's required behaviour and be validated before production rollout.
- Clear evidence and ownership context make least-privilege recommendations actionable.
