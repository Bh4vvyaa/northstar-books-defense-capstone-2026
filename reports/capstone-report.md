# Small Business Network Defense Capstone

**A practical defense plan and isolated local web security exercise**  
**Scenario:** Northstar Books, a fictional 12-person retailer  
**Student:** [Enter your name]  
**Course:** [Enter your course name]  
**Prepared:** 3 December 2026  
**Project repository:** Local project package; public GitHub link not yet created

## Executive summary

This capstone designs a realistic security baseline for Northstar Books, a fictional small retailer that uses staff laptops, a point-of-sale (POS) system, guest Wi-Fi, cloud email and file storage, and a public information website. The main risks are stolen accounts, ransomware, exposure from a lost device, guest-device access to business systems, and unsafe handling of web input.

The design applies separate staff, POS, guest, and administration network zones; default-deny firewall rules; multi-factor authentication (MFA); least privilege; managed and patched devices; encrypted storage and backups; secure web development; and a simple incident-response process. These are recommendations for the fictional business, not deployed controls.

The implementation work was an isolated DVWA lab on the student's Mac. The lab was bound to `127.0.0.1:4280`. A single SQL injection learning exercise compared DVWA's built-in Low and Impossible security levels. At Low, a normal ID returned one seeded record and a crafted input returned four. After restoring Impossible, the crafted input returned no records. This demonstrates the effect of safer query handling in this lab; it is not a production penetration test or proof of security for any other system.

## 1. Problem, goals, and scope

### Business scenario

Northstar Books has 12 staff members, a small office, managed staff laptops, payment terminals, guest Wi-Fi, cloud email and file storage, and a public information website. A security incident could interrupt sales, expose customer or staff information, or make the business unable to access its files.

### Goals

- Identify the most important assets, trust boundaries, threats, and business impacts.
- Propose controls that a small business could operate and review.
- Demonstrate safe web testing only against a local intentionally vulnerable application.
- Keep a reproducible project with setup instructions, evidence, sample logs, and conclusions.

### Scope and boundaries

| Included | Excluded |
|---|---|
| Fictional business design and risk analysis | Any real business network, account, or website |
| DVWA running in Docker Desktop on the student's Mac | Internet scanning, credential attacks, or testing other devices |
| One manual SQLi comparison in DVWA at `http://127.0.0.1:4280` | Production payment systems, cloud tenants, and real personal data |
| Review of the project's local setup and startup evidence | Claims that proposed business controls were implemented |

The web exercise stayed within the student's own local Mac and DVWA container. The Docker port binding was checked as `127.0.0.1:4280 -> container port 80`. No external systems were tested.

## 2. Proposed network design

```text
                         Internet
                            |
               Router / default-deny firewall
                 |          |          |
             Staff zone   POS zone   Guest Wi-Fi
             laptops      terminals   internet only
                 |
          Admin access (named account,
             MFA, approved device)

 Cloud email/files: MFA, least privilege, audit logs
 Backups: encrypted, separate credentials, restore-tested
 Public website: managed hosting, secure updates, web logs

 Student practice lab: Mac -> 127.0.0.1:4280 -> DVWA container
```

This is a design proposal. Network equipment and business services were not configured as part of the lab.

### Asset and trust-boundary map

| Asset / zone | Why it matters | Trust boundary and priority |
|---|---|---|
| POS terminals and payment service | Sales and payment operations | Separate POS zone; very high priority; only required payment traffic allowed |
| Staff laptops and business files | Daily work and business records | Managed staff zone; high priority; no direct guest access |
| Cloud email and file storage | Identity, communication, shared documents | External service boundary; high priority; MFA, least privilege, audit trail |
| Router, Wi-Fi, and admin account | Controls access between zones | Management boundary; critical; named admin access and logged changes |
| Backups | Business recovery from deletion or ransomware | Separate credentials and protected copy; critical |
| Public information website | Reputation and public communications | Internet-facing boundary; medium-high; managed service and secure updates |
| Guest devices | Visitors need internet access | Untrusted zone; low trust; deny access to business zones |

### Threat priorities

| Threat | Likelihood | Impact | Priority | Main controls |
|---|---:|---:|---:|---|
| Phishing or stolen password | High | High | Critical | MFA, password manager, sign-in alerts, recovery checks |
| Ransomware on a staff laptop | Medium | Very high | Critical | Patching, standard user, endpoint protection, protected backups |
| Guest device reaches POS or staff devices | Medium | High | High | Separate Wi-Fi/VLAN, client isolation, deny-by-default rules |
| Lost or stolen laptop | Medium | High | High | Full-disk encryption, short screen lock, remote sign-out/wipe plan |
| Unsafe website input or outdated site | Medium | High | High | Parameterized queries, validation, output encoding, updates and logs |
| Backup account compromise | Low-medium | Very high | High | Separate credentials, MFA, immutable/offline copy, restore tests |

Ratings are qualitative planning judgments for the fictional scenario, not measured incident rates.

## 3. Recommended controls

### Network and device hardening

| Control | Recommended implementation | Status in this capstone |
|---|---|---|
| Firewall | Deny unsolicited inbound traffic; allow only documented business needs; restrict administration to named accounts and approved devices | Proposed; not deployed |
| Segmentation | Separate staff, POS, guest, and management networks; guest access is internet-only; POS can reach only required payment services | Proposed; not deployed |
| POS | Use vendor-supported devices, prompt updates, unique admin credentials, and a restricted outbound allow-list | Proposed; not deployed |
| Laptops | Automatic security updates, endpoint protection, standard-user accounts, screen lock, inventory, and removal of unused software | Proposed; not deployed |
| Identity | MFA for cloud and admin accounts, unique passwords stored in a password manager, least privilege, and quick offboarding | Proposed; not deployed |
| Logs | Centralize cloud sign-ins, firewall changes, endpoint alerts, and backup outcomes; review alerts on a named schedule | Proposed; not deployed |
| Website | Use supported hosting, timely updates, secure configuration, least-privileged service credentials, and application logs | Proposed; not deployed |

For a small team, assign a named owner to each control and review access, patch status, and backup results at least monthly. Require a second review for firewall and administrator changes.

### Encryption and backup plan

- **Data in transit:** Require HTTPS/TLS for cloud services, remote administration, and the public website. Disable obsolete protocol settings through the managed service where possible.
- **Data at rest:** Enable full-disk encryption on all laptops and encryption for cloud storage and backup repositories. Store recovery keys in a restricted, documented recovery process separate from the device.
- **Key access:** Limit key and recovery access to two named responsible people where practical; protect admin accounts with MFA; record recovery events; remove access promptly when roles change.
- **Backups:** Keep versioned backups with credentials separate from everyday staff accounts. Maintain one protected offline or immutable copy, define retention, and test a sample restore quarterly. Do not count sync alone as backup.
- **Evidence:** Record backup job success/failure and restore-test date without copying secrets or personal data into this repository.

This is a recommended control plan; this capstone did not configure business encryption or backups. NIST guidance describes storage encryption as a way to protect data on end-user devices and removable media. TLS guidance should be checked against the service provider's current configuration.

## 4. Implementation: isolated DVWA lab

### Environment

The lab ran on macOS 26.7.3 on Apple silicon (arm64), with Docker Desktop 4.101.0 and Docker Engine 29.10.1. The official DVWA source checkout was `502ac15`. DVWA and MariaDB containers started successfully. The web service was mapped only to `127.0.0.1:4280`; the initial HTTP check redirected to the local login page. Database setup completed successfully and the starting DVWA security level was Impossible.

The user's Docker Desktop account login was skipped; local use continued without signing in. Setup details are in `evidence/setup-summary.txt`; the reviewed container startup sample is `evidence/dvwa-compose-20261203T102747Z.log`. These show lab startup only, not a business network deployment.

### Test method and safety

The only target was the local DVWA SQL Injection page at `http://127.0.0.1:4280/vulnerabilities/sqli/`. The same benign demonstration input was used at the two built-in DVWA security levels. The objective was to observe how the educational app's response changes when vulnerable string-built SQL is replaced by parameter binding. No scanner, external host, or production data was used.

### Observed results

| DVWA level | Input | Observed response | Interpretation |
|---|---|---|---|
| Low | `1` | One seeded row was shown | Normal lookup returned one record |
| Low | `1' OR '1'='1` | Four seeded rows were shown | Crafted input changed the query condition in the intentionally vulnerable lesson |
| Impossible (restored) | `1' OR '1'='1` | No result rows were rendered | The hardened lesson did not return the set of rows seen at Low |

The final page showed the security level as Impossible. The exact procedure, observations, code-level comparison, and limitations are in `evidence/test-results.md`. No screenshot file was saved, so the report does not claim one. The local Docker access log could not be collected; the available evidence is the startup log, setup summary, and recorded browser observations.

### Code-level explanation and remediation

In the official lesson source at the checked-out revision, the Low page places the submitted ID directly inside a SQL string and sends that string to the database. The Impossible page validates and converts the identifier to an integer, then uses a PDO prepared statement with a bound integer parameter. Parameterized queries keep input data separate from SQL instructions and are the primary recommended defense against SQL injection. Input validation and least-privileged database accounts add protection, but validation alone should not replace parameter binding.

The exercise compared two built-in training configurations; it did not patch a separate application. A production remediation should use prepared statements, validate expected data types, restrict the database account to required operations, avoid exposing detailed database errors, and add suitable monitoring. A developer would then test the fix in an authorized staging environment and document the result.

## 5. Incident-response playbook

### Scenario: suspicious cloud sign-in followed by possible file encryption

| Phase | Actions for Northstar Books |
|---|---|
| Prepare | Keep a current contact list, asset/account owners, backup instructions, and an incident log. Practice account recovery and a backup restore. |
| Detect and analyze | Treat an unfamiliar cloud sign-in, endpoint ransomware alert, or sudden file changes as a possible incident. Record time, affected account/device, alert source, and scope. Preserve relevant logs. |
| Contain | From a known-clean admin device, disable or revoke suspicious sessions and reset the affected account. Isolate an affected laptop from business networks using the approved endpoint process. Do not connect backup media to it. |
| Eradicate | Have the responsible support provider inspect the device, remove the cause, patch the entry point, and confirm account recovery factors. Rebuild the device from a trusted image if its integrity is uncertain. |
| Recover | Restore necessary files from a known-good protected backup, confirm POS and business services work, and monitor sign-ins and devices closely. Record what was restored and when. |
| Communicate and learn | Notify the owner and appropriate support contacts promptly. Follow applicable reporting duties with qualified adult/organizational guidance. After recovery, identify gaps, update controls, and record lessons without publishing sensitive details. |

Keep an incident timeline and preserve original logs. Limit access to evidence; do not forward suspicious files broadly. A small business should identify in advance who can approve account shutdown, device isolation, customer communications, and outside support. This playbook is a tabletop design, not a real incident response exercise.

## 6. Evidence and requirements checklist

| Assignment requirement | Project evidence |
|---|---|
| Organized source and scripts | `scripts/`, `docs/`, `lab/`, `evidence/`, `reports/` |
| Execution steps | `README.md`, `lab/README.md` |
| Sample logs | `evidence/dvwa-compose-20261203T102747Z.log`, `evidence/setup-summary.txt` |
| Problem and design | Sections 1-3 of this report; `docs/plan.md` |
| Implementation evidence | Setup summary and reviewed Docker startup log |
| Testing and results | Section 4 and `evidence/test-results.md` |
| Screenshots/results | Reproducible result table and evidence log; no screenshot file was saved |
| Conclusions | Sections 7-8 of this report |
| Accessible project link and ZOSIMA upload | Still required from the student; not completed by this local package |

The evidence log is `evidence/evidence-log.csv`. The checked-in DVWA source is an upstream checkout kept locally for reproducibility and excluded from the project repository by `.gitignore`; the setup script retrieves it when needed. The sample startup log was reviewed for secrets before inclusion. Do not commit credentials or real personal data.

## 7. Limitations

- Northstar Books and all proposed business assets are fictional.
- Only the local DVWA lab was implemented. Network segmentation, MFA, endpoint management, encryption, logging, and backup controls remain recommendations.
- The DVWA exercise was a small manual demonstration using seeded training data. It does not assess a production website or establish that any real system is secure.
- Results are observations from one local session. The Docker access log and a saved screenshot were unavailable; no claim is made that those artifacts exist.
- Container versions, vendor guidance, and cloud service settings change. Confirm current supported versions and settings before deploying a real control.

## 8. Conclusion and next steps

The proposed design focuses on protecting the most important small-business assets through MFA, least privilege, separation of POS and guest devices, managed laptops, encryption, protected backups, secure database access, and a practiced response plan. The local lab provided a bounded demonstration that unsafe query construction can return more records than intended, while the built-in prepared-statement example did not return those rows for the same input.

Before submission, the student should add their name and course details if required, review the report against the full course instructions, create/publish an accessible project link if required by the class, and upload this PDF and project link to ZOSIMA. Do not share the DVWA lab on a network.

## References

1. NIST, *Cybersecurity Framework 2.0: Small Business Quick-Start Guide*, https://csrc.nist.gov/pubs/sp/1300/final
2. CISA, *Guidance for Managed Service Providers and Small- and Mid-Sized Businesses*, https://www.cisa.gov/sites/default/files/publications/CISA%20Insights_Guidance-for-MSPs-and-Small-and-Mid-sized-Businesses_S508C.pdf
3. NIST, *Guide to Storage Encryption Technologies for End User Devices* (SP 800-111), https://csrc.nist.gov/pubs/sp/800/111/final
4. NIST, *Guidelines for the Selection, Configuration, and Use of TLS Implementations* (SP 800-52 Rev. 2), https://csrc.nist.gov/pubs/sp/800/52/r2/final
5. OWASP, *SQL Injection Prevention Cheat Sheet*, https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet
6. NIST, *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile* (SP 800-61 Rev. 3), https://csrc.nist.gov/pubs/sp/800/61/r3/final
7. DVWA project, official repository and safety notice, https://github.com/digininja/DVWA

## Appendix: Reproduce the local lab

1. On a Mac, install Docker Desktop and Git, then start Docker Desktop.
2. From the project folder, run `./scripts/start-lab.sh`.
3. Use only `http://127.0.0.1:4280` on this Mac. Create no real accounts or data.
4. When finished, run `./scripts/stop-lab.sh`.
5. Review logs and remove any secrets before sharing. Do not expose the port beyond loopback.
