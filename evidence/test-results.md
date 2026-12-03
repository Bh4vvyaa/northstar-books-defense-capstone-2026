# Local DVWA SQL injection comparison

**Date:** 2026-12-03 (local session)  
**Target:** `http://127.0.0.1:4280/vulnerabilities/sqli/` only  
**Authorization and boundary:** User authorized one learning exercise in the locally running DVWA container. No other host, network, or service was tested.  
**Purpose:** Compare the response of DVWA's built-in Low and Impossible SQL Injection lessons.

## Procedure and observations

1. Confirmed the lab was available on loopback at `127.0.0.1:4280`; the service redirected to its local login page. Setup evidence is in `setup-summary.txt`.
2. Signed into the local DVWA installation and set its built-in security setting to Low for one demonstration.
3. On the SQL Injection lesson, entered `1`. The page displayed one seeded record.
4. On the same lesson, entered `1' OR '1'='1`. The page displayed four seeded records.
5. Restored the DVWA setting to Impossible. The page confirmed the Impossible setting.
6. Re-entered `1' OR '1'='1`. No result rows were rendered at Impossible.

The normal and crafted inputs were used only in DVWA. The exact visible result is recorded here because no screenshot file was saved. A separate Docker access log could not be collected in this session.

## Result table

| Security level | Input | Visible result | Assessment |
|---|---|---|---|
| Low | `1` | One seeded row | Normal lookup behavior |
| Low | `1' OR '1'='1` | Four seeded rows | Input altered the intended condition in this intentionally vulnerable lesson |
| Impossible | `1' OR '1'='1` | No result rows | The same input did not return the row set observed at Low |

## Source review

At the local DVWA source revision (`502ac15`), `vulnerabilities/sqli/source/low.php` inserts the submitted ID directly into a SQL string and runs the resulting query. `vulnerabilities/sqli/source/impossible.php` validates and converts the identifier to an integer, creates a PDO prepared statement, and binds the ID as an integer parameter. The two lessons illustrate why parameter binding is the recommended core defense. The source review is descriptive; no DVWA code was modified.

## Recommended application controls

- Use parameterized queries for all database operations.
- Validate input against its expected type and range.
- Give the application database account only the permissions it needs.
- Return generic errors to users and keep useful, access-controlled server logs.
- Retest fixes in an authorized staging environment, then review the results.

## Limits

This was one manual exercise against a deliberately vulnerable teaching application using seeded data. It is not a complete security assessment. The Impossible result demonstrates the behavior of that lesson, not proof that other pages or real applications are safe. The lab was returned to Impossible after the Low-level demonstration.
