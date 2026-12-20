# Phase 4 end-to-end QA runbook

A manual check of the multi-agent flow for contributors, run on a local stack. The full
acceptance steps, with expected results for each case, are in
[specs/004-multi-agent-graph/quickstart.md](../specs/004-multi-agent-graph/quickstart.md); the
production run is recorded in `evals/reports/phase4-<date>.md`.

## 1. Reading

- Read `PROJECT_SPEC.md` (Section 6), the project constitution, `CONTRIBUTING.md`, Phase 4 `spec.md` and `plan.md`, ADR 0004, and `docs/architecture.md`.

## 2. Setup

- Sync your fork with upstream `main`.
- Copy `.env.example` to `.env` and add your own free Gemini or Groq API key.
- Run `make up` to start all services.
- Load documents for a few companies.

## 3. Automated checks (stop and report if any fail on clean `main`)

- Run `make lint`
- Run `make typecheck`
- Run `make test`
- Run the cassette evals: `uv run python -m evals.run agent --replay` and
  `uv run python -m evals.run graph --replay`

## 4. Manual testing

- **Restart:** Start a deep research run, restart the `api` service mid-run, and confirm it resumes where it left off; repeat while a plan is waiting for approval.
- **Plan approval:** Approve one plan as-is; edit another plan and approve the edited version.
- **Report:** Verify every number links to a source and calculated numbers are marked as verified.
- **Simple question:** Confirm no plan dialog appears and only a few model calls are made.
- **Memory:** Add a company to the watchlist, ask a question that uses it, then delete it.
- **Quota:** Exhaust the deep run quota and inspect the returned message.
- **RAM:** Run `docker stats` once while idle and once during a deep run.

## 5. GitHub issue report format

Open **one** GitHub issue containing:

- OS, Docker version, and LLM provider used (Gemini or Groq)
- Status (`passed`, `failed`, or `skipped`) + short note for each section
- For every failure: steps taken, expected result, actual result, and the relevant log line
