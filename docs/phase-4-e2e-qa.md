# Phase 4 End-to-End QA Runbook (No Code Changes Required)

## 1. Reading
- Read `PROJECT_SPEC.md` (Section 6), the project constitution, `CONTRIBUTING.md`, Phase 4 `spec.md` and `plan.md`, ADR 0004, and `docs/architecture.md`.

## 2. Setup
- Sync your fork with upstream `main`.
- Copy `.env.example` to `.env` and add your own free Gemini or Groq API key.
- Run `make up` to start all services.
- Load documents for a few companies.

## 3. Automated Checks (Stop and report if any fail on clean `main`)
- Run `make lint`
- Run `make typecheck`
- Run `make test`
- Run the cassette evals

## 4. Manual Testing
- **Restart:** Start a deep research run, restart the `api` service mid-run, and confirm it resumes where it left off; repeat while a plan is waiting for approval.
- **Plan approval:** Approve one plan as-is; edit another plan and approve the edited version.
- **Report:** Verify every number links to a source and calculated numbers are marked as verified.
- **Simple question:** Confirm no plan dialog appears and only a few model calls are made.
- **Memory:** Add a company to the watchlist, ask a question that uses it, then delete it.
- **Quota:** Exhaust the deep run quota and inspect the returned message.
- **RAM:** Run `docker stats` once while idle and once during a deep run.

## 5. GitHub Issue Report Format
Open **one** GitHub issue containing:
- OS, Docker version, and LLM provider used (Gemini or Groq)
- Status (`passed`, `failed`, or `skipped`) + short note for each section
- For every failure: steps taken, expected result, actual result, and the relevant log line