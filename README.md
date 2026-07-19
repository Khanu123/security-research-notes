# Security Research Notes

![Focus](https://img.shields.io/badge/Focus-Defensive%20Security-blue)
![Level](https://img.shields.io/badge/Level-Junior%20SOC%20%2F%20Cyber%20Analyst-green)
![Status](https://img.shields.io/badge/Status-Active%20Learning-brightgreen)

This repository contains defensive security notes and evidence-led analyst case studies from my learning and project work. The goal is to show investigation decisions, queries, false-positive reasoning, and communication—not just list tools.

## Screenshot

![Security Research Notes topic preview](docs/screenshots/report-preview.png)

## Employer Review

| Area | Evidence |
| --- | --- |
| Target role | Junior SOC / Cyber Security Analyst |
| Strongest proof | Four evidence-led case studies, six defensive notes, automated quality checks |
| Start here | [Microsoft Sentinel Incident Triage](case-studies/sentinel-incident-triage.md) |
| Deeper review | [docs/employer-review.md](docs/employer-review.md) |
| Roadmap | [docs/roadmap.md](docs/roadmap.md) |

## Why This Repo Exists

Employers often want to see evidence of consistent learning. These notes are written to be useful for junior SOC, cyber security analyst, vulnerability management, cloud security, and application security roles.

Each note focuses on:

- What the topic means.
- Why defenders care.
- What evidence to collect.
- Common false positives.
- How I would investigate safely and ethically.

Each case study adds a synthetic scenario, detection logic, evidence, analyst decision, false-positive review, stakeholder communication, and lessons learned.

## Notes

| Topic | Role Relevance | Note |
| --- | --- | --- |
| OWASP Top 10 | AppSec / Web Security | [OWASP Top 10 Defensive Notes](notes/owasp-top-10.md) |
| Phishing Analysis | SOC / Email Security | [Phishing Analysis Checklist](notes/phishing-analysis.md) |
| Windows Event Logs | SOC / Detection | [Windows Event Log Triage](notes/windows-event-logs.md) |
| Splunk, Sigma, YARA | SOC / Detection Engineering | [Detection Tooling Basics](notes/splunk-sigma-yara.md) |
| Cloud IAM Risk | Cloud Security | [Cloud IAM Risk Review](notes/cloud-iam-risks.md) |
| Vulnerability Management | Security Operations | [Vulnerability Prioritisation](notes/vulnerability-management.md) |

## Analyst Case Studies

| Case Study | Evidence | Role Relevance |
| --- | --- | --- |
| [Microsoft Sentinel Incident Triage](case-studies/sentinel-incident-triage.md) | KQL sequence logic and identity-containment decision | SOC / Sentinel |
| [Splunk Authentication Abuse](case-studies/splunk-authentication-abuse.md) | SPL time window, affected users, false-positive analysis | SOC / Splunk |
| [Phishing Email Triage](case-studies/phishing-email-triage.md) | Header, URL, authentication and impact evidence | SOC / Email Security |
| [AWS IAM Policy Review](case-studies/iam-policy-review.md) | Effective permission analysis and least-privilege remediation | Cloud / IAM |

The repository currently contains **10 authored artifacts**: six topic notes and four case studies. `python scripts/validate_notes.py` verifies the minimum evidence structure and every local link in this README.

## Current Learning Focus

- Microsoft Sentinel concepts and alert triage.
- Splunk search basics and detection logic.
- Sigma rule structure.
- AWS IAM least-privilege review.
- Python automation for security reporting.
- Vulnerability prioritisation using asset context and exploitability.

## Responsible Use

These notes are defensive and educational. They do not include exploit instructions, credential misuse, or guidance for unauthorized activity.

