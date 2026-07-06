# OWASP Top 10 Defensive Notes

## Why It Matters

The OWASP Top 10 gives a practical overview of common web application risk areas. For a junior security analyst, it is useful because it creates a shared language for reviewing findings, writing reports, and explaining impact.

## Defensive Checklist

- Confirm whether authentication and authorization are enforced server-side.
- Check whether sensitive data is protected in transit and at rest.
- Review input handling for injection risk.
- Check security headers and session cookie flags.
- Look for exposed admin panels, debug pages, or verbose errors.
- Confirm vulnerable dependencies are tracked and patched.

## Evidence To Collect

- Affected URL or endpoint.
- Request and response evidence.
- Screenshot of the issue where safe.
- Business impact in plain language.
- Reproduction steps for authorized environments only.
- Recommended remediation and priority.

## Common False Positives

- Scanner reports a missing header that is handled by another control.
- An endpoint looks public but is intentionally unauthenticated.
- Dependency version appears vulnerable but has a vendor backport patch.

## How I Would Investigate

I would validate the finding safely, confirm scope, avoid destructive testing, document evidence, and explain remediation in language a developer can act on.
