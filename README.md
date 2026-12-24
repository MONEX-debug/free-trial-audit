# free-trial-audit

An agent skill that audits an AI tool, app, or SaaS free trial or free tier
**before** you sign up, enter a card, or pay.

Most "free" offers are marketing claims. This skill treats every claim as a
hypothesis and only marks it confirmed when a primary source — pricing page,
terms, help centre, or checkout screen — backs it up, with the source and
check date recorded.

## What you get

- A **claim-by-claim evidence ledger**: claim, source, date checked, and
  status (confirmed, contradicted, or unverified)
- A **money-risk check**: card required or not, auto-conversion, exact
  charge, cancellation path, and pricing traps
- A **data and lock-in check**: training/sharing terms, export on the free
  plan, account deletion, and permissions demanded at signup
- An **account-ownership check**: handed-over accounts, shared OTP or
  recovery control, and referral-farmed credits are a Skip — a login test
  is not verification
- A **free-tier-vs-real-job test**: the free limits, with numbers, against
  the actual task you need done
- An **exit plan before entry**: conversion date, cancel-by date, reminder
  date, cancellation steps, and what to export first
- One clear verdict: **Go**, **Trial with guardrails**, or **Skip**

## Install

```bash
npx skills add MONEX-debug/free-trial-audit
```

Or copy `skills/free-trial-audit/` into your agent's skills directory.

## Example

> "This AI video tool says free. Should I sign up? Budget is zero."

The audit checks the claim against primary sources, finds what "free"
actually includes, whether a card is required, what the trial converts to,
and whether the free tier can complete one real unit of work — then gives a
verdict tied to your constraints. If your budget is zero, the
recommendation costs zero.

## Safety

The skill is readable before install: one `SKILL.md`, reference
checklists with a worked case, one template, and one small stdlib-only
Python script that does
date maths and makes no network calls. The audit never enters a card,
starts a paid plan, creates an account on your behalf, or logs into a
handed-over account — it ends at the decision.

## License

MIT
