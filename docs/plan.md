# Project Plan

## Scenario

Northstar Books is a fictional 12-person retailer with a small office, staff laptops, a guest Wi-Fi network, a cloud email service, a point-of-sale system, and a public information website. The project designs controls that reduce the chance and impact of account theft, ransomware, data exposure, and unsafe web application behavior.

## Proposed design

```text
Internet
   |
Business router/firewall — deny unsolicited inbound connections; admin access limited
   |                         to a named IT account and MFA
   +-- Staff network: managed laptops, printers, business services
   +-- POS network: payment terminals only; restricted egress
   +-- Guest Wi-Fi: internet only; isolated from business devices
   +-- Admin access: separate account, MFA, approved device, logged changes

Cloud email/storage: MFA, least privilege, recovery controls, audit logs
Backups: encrypted, versioned, separate credentials, periodic restore checks
Web lab: DVWA in Docker, accessible only from 127.0.0.1 on the student's Mac
```

This is a proposed small-business design for the report, not a claim that these controls are deployed in a real company.

## Work stages

1. Confirm requirements and prepare the repository and local lab.
2. Map assets, users, trust boundaries, threats, and likely business impact.
3. Document hardening, identity, network separation, encryption, and backup controls.
4. Run a small, authorized exercise against the local DVWA instance; record the exact setup, observations, and fixes.
5. Write an incident-response playbook and map one scenario to detection, containment, recovery, and lessons learned.
6. Complete the report with real screenshots/logs, limitations, and conclusions; export to PDF.
7. Review the repository, make clear progress commits, and submit both the accessible project link and PDF on ZOSIMA.

## Threat priorities (initial hypotheses)

| Threat | Likely impact | Planned control |
|---|---|---|
| Phishing or stolen password | Email and cloud file access | MFA, password manager, least privilege, sign-in alerts |
| Ransomware on a staff laptop | Business interruption and file loss | Patching, standard user accounts, endpoint protection, isolated backups |
| Guest device reaches business devices | Unwanted access to POS or staff data | Separate guest network with client isolation and deny-by-default rules |
| Lost or stolen laptop | Exposure of stored business data | Full-disk encryption, screen lock, remote sign-out/wipe process |
| Web input is handled unsafely | Data exposure or unauthorized actions | Input validation, output encoding, safe database queries, review and logging |

These are planning hypotheses; final priority ratings will be assigned after the asset and threat tables are completed.

## Evidence rules

- Record date/time, action, expected result, actual result, and evidence filename.
- Use only fictional names and data in the lab.
- Capture the app URL, lab configuration, screenshots, and relevant logs.
- Do not claim a mitigation worked unless it was actually applied and rechecked.
- Keep credentials, tokens, personal data, and unrelated host details out of screenshots and commits.

## Observed initial lab setup

On 2026-12-03, DVWA was set up on a Mac with Apple silicon (arm64), running macOS 26.7.3. Docker Desktop 4.101.0 / Docker Engine 29.10.1 was running. The DVWA source checkout was `502ac15`; its two containers started successfully. The web service was bound to `127.0.0.1:4280` and returned an HTTP redirect to its local login page. The first-run database setup succeeded. The initial DVWA security level was `impossible`. See `evidence/setup-summary.txt` for the recorded setup details.
