# Splunk, Sigma, and YARA Basics

## Why It Matters

Detection work often involves turning security knowledge into repeatable logic. Splunk, Sigma, and YARA represent different but useful parts of that workflow.

## Splunk

Splunk is used to search and analyze logs. A junior analyst should understand filtering, field extraction, time ranges, and grouping.

Example defensive search idea:

```spl
index=windows EventCode=4625
| stats count by src_ip, user
| where count > 10
```

## Sigma

Sigma is a generic detection rule format. It helps describe suspicious behavior in a way that can be converted for different SIEMs.

Good Sigma-style thinking includes:

- What log source is needed.
- What field values indicate suspicious behavior.
- What false positives are expected.
- What severity makes sense.

## YARA

YARA is commonly used to identify file patterns. Defensive use includes malware triage, file classification, and rule-based detection in controlled environments.

## Common Mistakes

- Writing rules with no false-positive section.
- Using overly broad logic that floods analysts.
- Creating detections without sample logs.
- Forgetting to test against benign data.

## My Current Goal

Build simple, explainable detection examples and connect them to portfolio projects such as SOC alert triage and phishing analysis.
