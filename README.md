# Small Business Network Defense Capstone

Course capstone project: design and document a practical defense plan for a fictional small business. Web security practice is limited to DVWA running locally on the student's Mac.

## Safety boundary

DVWA is intentionally vulnerable. This repository's setup script checks that its web port is bound to `127.0.0.1` before it starts. Use the lab only from this Mac. Do not expose it to a home, school, or public network, and do not test real systems.

## Project contents

- `docs/plan.md` — project scope, architecture, and planned controls
- `evidence/evidence-log.csv` — evidence checklist and results log
- `reports/capstone-report.md` — report draft to complete with observed results
- `lab/README.md` — local lab notes
- `scripts/` — start, stop, and capture lab logs

## Start the local lab

Requirements: Docker Desktop for Mac and Git. Start Docker Desktop, then from this folder run:

```sh
./scripts/start-lab.sh
```

When ready, visit `http://localhost:4280`. Use only the intentionally vulnerable app in this local lab. Stop it when finished:

```sh
./scripts/stop-lab.sh
```

Save screenshots and logs under `evidence/`. Use fictional data only and review logs before sharing them.

## Submission

The assignment screenshot calls for both an accessible project/repository link and a complete capstone document uploaded to ZOSIMA. The report must be based on work actually completed; fill in results and evidence as the lab proceeds, then export the finished report as a PDF.
