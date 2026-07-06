# Phishing Analysis Checklist

## Why It Matters

Phishing is a common initial access route. A SOC analyst needs to review sender identity, message content, links, attachments, and authentication results without interacting with malicious content directly.

## Defensive Checklist

- Review SPF, DKIM, and DMARC results.
- Compare display name, envelope sender, and reply-to address.
- Extract URLs safely without clicking them.
- Check for urgent language, payment pressure, password reset themes, or impersonation.
- Review attachment names, file types, and hashes.
- Identify any users who clicked or submitted credentials.

## Evidence To Collect

- Message headers.
- Sender and reply-to details.
- URLs and domains.
- Attachment hashes.
- Screenshots of email body where safe.
- Mail gateway verdict and delivery scope.

## Common False Positives

- Legitimate marketing platforms can fail alignment checks.
- Third-party services may use unusual sender infrastructure.
- Internal awareness simulations can look malicious by design.

## Safe Handling

Do not click links or open attachments directly. Use safe extraction, sandboxing, or approved tooling. Escalate confirmed credential harvesting or malware delivery quickly.
