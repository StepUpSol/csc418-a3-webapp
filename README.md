# csc418-a3-webapp

**CSC418 Assignment 3 — Application repository**

Containerized PHP + MySQL web application (DevOps Terminal login page) with an automated
Jenkins pipeline that builds, deploys, and runs Selenium tests on every push.

## What a push does

1. Jenkins' `githubPush()` trigger fires on any push to this repo.
2. The pipeline (in `Jenkinsfile`) checks out the code, reads the committer's email from
   `git log -1 --format='%ae'` (never hard-coded).
3. `docker compose up -d --build` brings up `a3-web` (Apache + PHP) and `a3-db` (MySQL).
4. The pipeline clones [`csc418-a3-tests`](https://github.com/StepUpSol/csc418-a3-tests)
   and runs its Selenium test container (headless Chrome) against
   `http://localhost:8080`.
5. The test log + build result are emailed to the committer.

## Structure

- `index.php`, `home.php`, `includes/`, `assets/` — the PHP web app
- `theusers.sql` — database schema (seed users)
- `Dockerfile` — PHP 8.3.1 + Apache + mysqli
- `db.Dockerfile` — MySQL 8.2.0 pre-loaded with the schema
- `docker-compose.yml` — stack definition (web + db)
- `Jenkinsfile` — the CI pipeline
- `notify.py` — SMTP email script, reads recipient from `AUTHOR_EMAIL` env var

## Author

Umar Shafqat — FA23-BDS-031
