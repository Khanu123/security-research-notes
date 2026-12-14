# Security Research Notes

![Status](https://img.shields.io/badge/Status-Active%20Learning-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

This repository collects short defensive security notes from my learning and project work. The goal is to show how I think through security topics, not just list tools.

## Screenshot

![Security Research Notes topic preview](docs/screenshots/report-preview.png)

## Why This Repo Exists

These notes record what I learn as I go. They cover SOC analysis, vulnerability management, cloud security and application security.

Each note focuses on:

- What the topic means.
- Why defenders care.
- What evidence to collect.
- Common false positives.
- How I would investigate safely and ethically.

## Notes

| Topic | Role Relevance | Note |
| --- | --- | --- |
| OWASP Top 10 | AppSec / Web Security | [OWASP Top 10 Defensive Notes](notes/owasp-top-10.md) |
| Phishing Analysis | SOC / Email Security | [Phishing Analysis Checklist](notes/phishing-analysis.md) |
| Windows Event Logs | SOC / Detection | [Windows Event Log Triage](notes/windows-event-logs.md) |
| Splunk, Sigma, YARA | SOC / Detection Engineering | [Detection Tooling Basics](notes/splunk-sigma-yara.md) |
| Cloud IAM Risk | Cloud Security | [Cloud IAM Risk Review](notes/cloud-iam-risks.md) |
| Vulnerability Management | Security Operations | [Vulnerability Prioritisation](notes/vulnerability-management.md) |

## Current Learning Focus

- Microsoft Sentinel concepts and alert triage.
- Splunk search basics and detection logic.
- Sigma rule structure.
- AWS IAM least-privilege review.
- Python automation for security reporting.
- Vulnerability prioritisation using asset context and exploitability.

## Responsible Use

These notes are defensive and educational. They do not include exploit instructions, credential misuse, or guidance for unauthorized activity.

