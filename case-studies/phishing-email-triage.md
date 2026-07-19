# Phishing Email Triage Case Study

| Field | Value |
| --- | --- |
| Review date | 2026-07-19 |
| Scenario | Credential-themed phishing email |
| Data source | Synthetic `.eml` message |
| Primary entities | Sender, reply-to domain, URL domain |
| Outcome | Quarantine and identity-impact review |

## Scenario

The message impersonated IT support and pressured the recipient to verify a password. SPF, DKIM, and DMARC failed. The reply-to, return-path, Message-ID, and linked domain did not align with the visible sender.

## Safe Handling

I would preserve the original message and analyze its headers and MIME parts without clicking links or opening attachments. URL and attachment evidence should be extracted using approved tooling.

## Evidence Reviewed

- From, Reply-To, Return-Path, and Message-ID domains.
- Authentication-Results for SPF, DKIM, and DMARC.
- Received-header chain.
- Subject and body social-engineering indicators.
- Normalized URL hostnames without visiting them.
- Attachment filenames, content types, sizes, and SHA-256 hashes.
- Delivery scope and whether recipients interacted with the message.

## Findings

| Indicator | Evidence | Weight |
| --- | --- | --- |
| Authentication failure | SPF, DKIM, and DMARC failed | High |
| Identity mismatch | Reply-To differs from sender | Medium |
| Suspicious link | Credential-themed `.xyz` domain | High |
| Pressure language | Urgent password-verification theme | Medium |
| Routing mismatch | Return-Path and Message-ID differ | Low/Medium context |

## Analyst Decision

The combined indicators justify quarantine and a search for related messages. Authentication failure alone would not be enough because legitimate forwarding and third-party sending services can affect alignment.

Response actions:

1. Quarantine matching messages through the approved mail-security platform.
2. Identify recipients, clicks, downloads, and credential submissions.
3. Reset credentials and revoke sessions for confirmed impacted users.
4. Block confirmed malicious domains and hashes through controlled processes.
5. Preserve the original message and investigation timeline.

## False-Positive Review

- Verify whether a legitimate vendor sends on behalf of the visible organisation.
- Check whether forwarding altered authentication results.
- Compare the link domain with known approved marketing or support providers.
- Confirm that awareness simulations are tagged and authorized.

## Communication Example

> High-confidence phishing message: authentication failed, identity fields do not align, and the body directs users to a credential-themed external domain. Quarantine and recipient-impact review are recommended.

## Lessons

- Multiple independent indicators provide stronger confidence than one heuristic.
- Domain substring matching is unsafe; exact and subdomain-aware comparison is required.
- Attachment hashes create repeatable evidence without executing a file.
- The investigation is incomplete until delivery and user-impact scope are known.
