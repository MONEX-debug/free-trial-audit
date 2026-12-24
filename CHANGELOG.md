# Changelog

## 0.1.3 — unreleased
- README: sample verdict up front, FAQ, badges.
- `examples/sample-audit.md`: full worked audit in the output format.
- `tests/` + CI workflow for `trial_dates.py`.
- `CONTRIBUTING.md` with evidence rules for new red flags.

## 0.1.2 — 2026-12-24
- Account-ownership check wired through `SKILL.md` (description, workflow,
  verdict, guardrails, output contract) and the evidence-ledger template,
  so the check actually triggers and runs.

## 0.1.1 — 2026-12-24
- Account-ownership red flags: handed-over accounts, shared OTP or
  recovery control, and referral-farmed credits are a Skip; a login test
  is not verification.
- Worked case: `references/case-handed-over-accounts.md`.

## 0.1.0 — 2026-12-24
- First release: claim ledger, money-risk check, data/lock-in check,
  free-tier-vs-real-job test, exit plan, Go / Trial-with-guardrails /
  Skip verdict.
