# Small Business Network Defense Capstone

This project contains a practical defense plan for a fictional small business and evidence from a small DVWA web-security exercise. The lab ran only on the student's Mac and was bound to loopback. No external systems were tested.

## Deliverables

- `reports/capstone-report.pdf` — complete capstone report. Before handing it in, enter your name and course in `reports/capstone-report.md`, regenerate the PDF, and compare the report to the full course instructions.
- `reports/whole-lab-submission.pdf` — one PDF combining the report with the project guide, design plan, local lab notes, evidence, logs, and scripts for the whole-lab upload field.
- `reports/capstone-report.md` — editable report source.
- `evidence/evidence-log.csv` — activity and completion record.
- `evidence/test-results.md` — exact local DVWA exercise procedure, observations, and limits.
- `evidence/setup-summary.txt` and `evidence/dvwa-compose-20261203T102747Z.log` — local setup details and reviewed sample startup log.
- `docs/plan.md` — scenario, architecture, and project plan.
- `scripts/` — local lab controls and report generation.

GitHub project: https://github.com/Bh4vvyaa/northstar-books-defense-capstone-2026. The public repository has been created; its project files will appear after the initial push. The assignment also calls for uploading the complete report and whole-lab PDF through ZOSIMA.

## Safety boundary

DVWA is intentionally vulnerable. Keep it on this Mac and do not expose it to a home, school, or public network. The only tested target was `http://127.0.0.1:4280`. Do not test real systems or use real personal data.

## Start and stop the lab

Requirements: Docker Desktop for Mac and Git. Start Docker Desktop, then from this folder run:

```sh
./scripts/start-lab.sh
```

Open `http://127.0.0.1:4280` on this Mac. When finished:

```sh
./scripts/stop-lab.sh
```

The startup script checks that the web port is bound to `127.0.0.1:4280` before starting the containers.

## Regenerate the PDF

Python 3, ReportLab 4.4.9, and pypdf 6.21.4 are needed. From this folder:

```sh
python3 -m pip install -r requirements.txt
python3 scripts/generate_report.py
python3 scripts/generate_whole_lab_pdf.py
```

After entering the student and course details in the Markdown report, run both scripts. Submit the whole-lab PDF in the whole-lab field and the report PDF in the report field if both fields are required.

## Suggested submission review

Check the complete course instructions, ensure your name and course are entered, make the project link accessible to faculty, then submit that link and the PDF through ZOSIMA as required by the assignment. Do not upload secrets, credentials, or real personal information.
