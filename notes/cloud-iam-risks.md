# Cloud IAM Risk Review

## Why It Matters

Cloud IAM controls who can access resources and what actions they can perform. Weak IAM policies can lead to privilege escalation, data exposure, or unauthorized administrative access.

## Risk Patterns

- Wildcard actions such as `*`.
- Wildcard resources where narrower scope is possible.
- Public or broad principals.
- Risky permissions such as `iam:PassRole`.
- Missing MFA conditions for sensitive actions.
- Long-lived access keys.
- Unused or overprivileged users.

## Evidence To Collect

- Policy name and attached identity.
- Risky action and affected resource.
- Whether MFA or conditions are present.
- Business purpose of the access.
- Safer least-privilege recommendation.

## Common False Positives

- A wildcard may be required for a tightly scoped service role.
- A broad policy may be temporary during migration.
- Some managed policies are intentionally general but monitored by other controls.

## Review Approach

I would identify the risky permission, confirm business need, check whether conditions reduce impact, and recommend the smallest practical permission set.
