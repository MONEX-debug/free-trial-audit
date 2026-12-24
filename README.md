# free-trial-audit

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/MONEX-debug/free-trial-audit)](https://github.com/MONEX-debug/free-trial-audit/releases)
[![Tests](https://github.com/MONEX-debug/free-trial-audit/actions/workflows/test.yml/badge.svg)](https://github.com/MONEX-debug/free-trial-audit/actions/workflows/test.yml)

An agent skill that audits an AI tool, app, or SaaS free trial or free tier
**before** you sign up, enter a card, or pay.

Most "free" offers are marketing claims. This skill treats every claim as a
hypothesis and only marks it confirmed when a primary source — pricing page,
terms, help centre, or checkout screen — backs it up, with the source and
check date recorded.

## What the verdict looks like

| Question | Answer from the audit |
|---|---|
| Is it really free? | Claim-by-claim ledger: confirmed, contradicted, or unverified |
| What will it charge me? | Card required?, auto-conversion, exact charge, traps |
| Can I leave easily? | Cancellation path, cancel-by date, what to export first |
| Can the free tier do my job? | Free limits with numbers vs your actual task |
| Should I sign up? | One verdict: **Go**, **Trial with guardrails**, or **Skip** |

Full worked example: [`examples/sample-audit.md`](examples/sample-audit.md).

## Install

```bash
npx skills add MONEX-debug/free-trial-audit
```

Or copy `skills/free-trial-audit/` into your agent's skills directory. It is
a plain `SKILL.md` skill, so it works with any agent that loads skills.

## Example

> "This AI video tool says free. Should I sign up? Budget is zero."

The audit checks the claim against primary sources, finds what "free"
actually includes, whether a card is required, what the trial converts to,
and whether the free tier can complete one real unit of work — then gives a
verdict tied to your constraints. If your budget is zero, the
recommendation costs zero.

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

## FAQ

**Does it sign me up or enter my card?**
No. The audit ends at the decision. Signup and payment steps are always
yours.

**Is it safe to install?**
Read it first: one `SKILL.md`, reference checklists with a worked case, one
template, and one small stdlib-only Python script that does date maths and
makes no network calls. Tests for the script run in CI.

**What if a claim cannot be verified?**
It stays labelled unverified in the ledger, with what would settle it.
Unverified is a finding, not a gap filled with a guess.

## Safety

The audit never enters a card, starts a paid plan, creates an account on
your behalf, or logs into a handed-over account to "verify" it — it ends
at the decision.

## Contributing

New red flags and corrections are welcome with evidence — see
[`CONTRIBUTING.md`](CONTRIBUTING.md). Release history is in
[`CHANGELOG.md`](CHANGELOG.md).

## Related

- [skill-safety-audit](https://github.com/MONEX-debug/skill-safety-audit) —
  audit an agent skill before you install it.

If this skill saved you from a surprise charge, a star helps other people
find it before they enter a card.

## License

MIT
