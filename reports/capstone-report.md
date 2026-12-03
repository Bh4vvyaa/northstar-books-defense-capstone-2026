# Small Business Network Defense Capstone

**Student:** [Add name]  
**Course:** [Add course]  
**Date:** [Add submission date]  
**Project repository:** [Add accessible link]

> Draft template. Replace every bracketed note with your own project details and observed evidence. Do not present planned controls or unrun exercises as completed work.

## 1. Executive summary

[Summarize the business, the main risks, the defense design, what was implemented or simulated, and the key conclusion.]

## 2. Problem and scope

[Describe the fictional business, assumptions, goals, in-scope components, and out-of-scope systems. The only web testing target is the DVWA instance on the student's own Mac at localhost.]

## 3. Network design and threat mapping

[Insert a network diagram. Describe assets, users, trust boundaries, threats, likelihood, impact, priority, and planned controls.]

## 4. Defense controls

### 4.1 Network and device hardening

[Document firewall rules, network separation, secure configuration, patching, least privilege, MFA, endpoint protections, and logging. Distinguish designed controls from implemented controls.]

### 4.2 Encryption and backups

[Describe encryption in transit and at rest, key access/recovery, backup protection, retention, and restore checks.]

## 5. Implementation and lab setup

The lab ran on a Mac with Apple silicon (arm64) and macOS 26.7.3. Docker Desktop 4.101.0 and Docker Engine 29.10.1 were active. The official DVWA repository was checked out at commit `502ac15`; the project start script confirmed the port mapping `127.0.0.1:4280:80` before starting it. Both DVWA and MariaDB containers reached the running state. The first-run database setup completed successfully and created the expected tables. The app returned an HTTP redirect to its local login page. The initial security level was `impossible`.

Setup evidence: `evidence/setup-summary.txt` and `evidence/dvwa-compose-20261203T102747Z.log`. Add a screenshot of the DVWA setup success or dashboard before final submission.

## 6. Testing and results

[Initial setup check: the DVWA service responded on `127.0.0.1:4280` with an HTTP redirect to `/login.php`, and the setup page confirmed that the database was created. This confirms local lab availability; it is not a vulnerability finding.]

[For each authorized local exercise: objective, exact target (`http://localhost:4280`), procedure, expected result, observed result, evidence filename, risk, and recommended fix. Do not include results that were not personally observed.]

## 7. Incident-response playbook

[Use one fictional scenario, such as a staff account receiving a suspicious sign-in. Cover preparation, detection, analysis, containment, eradication, recovery, communication, and lessons learned.]

## 8. Limitations

[State what was not tested, what is simulated, and how a small local lab differs from a production business network.]

## 9. Conclusion and next steps

[Summarize how the controls reduce the selected risks and list practical next steps.]

## Appendix A: Evidence index

[List screenshot/log filenames, dates, and what each demonstrates.]

## Appendix B: Repository execution steps

[Link to the README and summarize how to start and stop the isolated lab.]
