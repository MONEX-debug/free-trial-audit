---
name: free-trial-audit
description: Audit an AI tool, app, or SaaS free trial or free tier before signing up, entering a card, or paying, including handed-over accounts with prepaid credits. Use when the user asks whether a tool is really free, worth trying, safe to sign up for, what a trial will charge, how to cancel, to compare free plans, or whether to accept a pre-created account, shared OTP inbox, or referral-farmed credits. Produces a claim-by-claim evidence ledger, money-risk and account-ownership checks, an exit plan with a cancel-by date, and a Go, Trial-with-guardrails, or Skip verdict.
license: MIT
metadata:
  author: MONEX-debug
  version: "0.1.3"
---

# Free Trial Audit

Decide whether a tool's free offer is genuinely free, safe to try, and easy
to leave — before any account, card, or payment exists. The deliverable is a
verdict backed by dated evidence, not a summary of the landing page.

Core rule: a marketing claim is a hypothesis. It only becomes a fact when a
primary source (pricing page, terms, help centre, checkout screen) confirms
it, and the ledger records where and when it was confirmed.

## When to use

- "Is this tool really free?" / "Should I sign up for this trial?"
- A trial asks for a card, or a free tier's limits are unclear.
- Comparing two or more tools' free plans for the same job.
- Checking whether a tool works in the user's country, currency, or
  payment method before investing setup time.
- Before renewing, upgrading, or letting a trial convert.
- Someone offers a pre-created account, shared OTP inbox, or prepaid credits
  obtained by referral farming or a bypass script.

## When not to use

- Reviewing code quality, security posture of a codebase, or a pull request.
- General topic research with no signup, trial, or payment decision.
- Negotiating a contract or giving legal advice — flag terms, do not
  interpret them as a lawyer would.

## Workflow

### 1. Capture the offer as claimed

Record, in the user's own terms: the tool, the job it must do, the exact
free claim ("free forever", "14-day trial", "free credits"), and the
user's hard constraints — budget (often zero), country, payment methods
available, and data they will not hand over. Constraints decide the verdict,
so get them before researching.

### 2. Build the claim ledger

List every material claim separately: price after trial, trial length,
card required or not, free-tier limits (seats, credits, exports, watermark,
commercial use), availability in the user's country, who created the
account, who controls login and recovery, and how any credits were
obtained. For each claim, find the primary source and record claim,
source URL, date checked, and status: confirmed, contradicted, or
unverified. Use the template in
`assets/evidence-ledger.md`. A claim with no primary source stays
unverified — say so, never fill the gap with a guess or a review site's
paraphrase.

### 3. Run the money-risk check

Work through `references/red-flags.md`. At minimum establish:

- Does signup require a card, and does the trial auto-convert to paid?
- Exact charge amount, currency, billing period, and taxes/fees if shown.
- Cancellation path: where it lives, how many steps, whether cancelling
  keeps access until period end, and whether a refund window exists.
- Price traps: annual-only pricing shown as monthly, per-seat minimums,
  usage overages, credits that expire, "free" that needs a paid add-on.
- Payment reality: does it accept the user's actual payment method and
  country, or will signup fail after setup effort?

If the cancellation path cannot be found in public docs, treat that as a
finding, not a detail.

### 4. Run the data, account-ownership, and lock-in check

- What data must be uploaded to get value, and do the terms allow the
  provider to train on it or share it? Note opt-outs if they exist.
- Export: can work be exported in an open format on the free plan, or is
  output watermarked, capped, or trapped until payment?
- Account deletion: is there a documented way to delete the account and
  its data?
- Permissions: what account connections (Google, GitHub, social, wallet)
  does signup demand, and are they necessary for the job?
- Ownership: did the user create the account, and do they exclusively
  control its inbox, phone number, and recovery path? Handed-over
  accounts, shared OTP inboxes, and referral-farmed or bypass-created
  credits are a stop item — verdict Skip (see
  `references/case-handed-over-accounts.md`).

### 5. Test the free tier against the real job

Map the free limits onto the user's actual task, with numbers: "3 exports
a month" against "needs 10". If the free tier cannot complete one real
unit of work end to end, it is a demo, not a free plan — label it that way.
Where a hands-on test is possible without payment or card entry, prefer
one small real test over any amount of reading, and record what happened.
Never test a handed-over account by logging into it; a successful login
proves only momentary access, not ownership or safety.

### 6. Set the exit plan before entry

For any trial worth taking, compute the dates first. Use
`scripts/trial_dates.py` with the start date and trial length to get the
conversion date, a cancel-by date (at least one day before conversion),
and a reminder date. State the cancellation steps in order, what to export
before cancelling, and what evidence of cancellation to keep (confirmation
screen or email). Never recommend entering a card without this plan.

### 7. Give the verdict

End with exactly one verdict, tied to the user's constraints:

- **Go** — free claim confirmed, no card or no auto-charge risk, exit is
  documented, free tier completes the real job.
- **Trial with guardrails** — worth trying only with named guardrails:
  cancel-by date set, no card / virtual card, export before day X,
  specific data kept out.
- **Skip** — claim contradicted, hidden charge or card trap, no findable
  cancellation path, free tier cannot do the job, unavailable to the user,
  or the account is handed over with recovery controlled by someone else.
  Name the single decisive reason first.

## Guardrails

- Never enter a card, start a paid plan, or create an account on the
  user's behalf as part of an audit. The audit ends at the decision; the
  user performs signup and payment steps themselves.
- Never download credential lists, open shared OTP inboxes, or log into
  handed-over accounts to verify an offer. Audit the public claim, who
  controls recovery, and whether the provider itself confirms the offer.
- Never state a price, limit, or date that is not in the ledger with a
  source and check date. Prices and trial terms change; re-check instead
  of remembering.
- Distinguish "not found" from "does not exist". Unverified is a valid
  ledger status and can justify a Skip when the risk is money.
- Quote terms sparingly and paraphrase; link the source instead of
  reproducing policy text.
- If sources conflict (landing page vs terms vs checkout), the checkout
  and terms win, and the conflict itself goes in the report.
- Keep the user's constraints in force even when a paid tier looks
  attractive. If the budget is zero, the recommendation costs zero.

## Output contract

```markdown
# Free trial audit: <tool> — <date>
**Job to do:** <one line>  **Constraints:** <budget, country, payment, data>

## Verdict: Go | Trial with guardrails | Skip
<2-3 sentences: decisive evidence, tied to constraints>

## Claim ledger
| Claim | Source | Checked | Status |
|---|---|---|---|

## Money risk
<card, auto-convert, exact charge, cancellation path, traps found>

## Data, account ownership, and lock-in
<training/sharing, export on free plan, deletion, permissions demanded,
who created the account, who controls recovery, how credits were obtained>

## Free tier vs the real job
<limits with numbers against the task; demo or usable plan>

## Exit plan (if trialling)
<start, conversion date, cancel-by date, reminder date, cancel steps,
what to export first, proof to keep>

## Unverified
<anything material that could not be confirmed, and what would settle it>
```

## Example

User: "This AI video tool says free. Should I sign up? Budget is zero."

Audit sketch: ledger confirms "free" means 3 watermarked exports a month
(pricing page, checked today), card required for the 7-day trial, trial
auto-converts to an annual plan billed upfront, cancellation is in
Settings → Billing and keeps access to period end, exports on free carry a
watermark so the user's job (publishable video) cannot be completed free.
Verdict: **Skip** for a zero budget — the free tier is a demo for this job
and the trial carries an annual-charge trap. If the user still wants a
look, guardrails: no card entry, test with throwaway footage only.

## References

- `references/red-flags.md` — the money, data, account-ownership, and
  lock-in checklist.
- `references/case-handed-over-accounts.md` — worked Skip example:
  pre-created accounts with prepaid credits and shared recovery control.
- `references/evidence-rules.md` — what counts as proof for a claim.
- `assets/evidence-ledger.md` — copyable ledger and report template.
- `scripts/trial_dates.py` — deterministic trial/cancel-by date maths.
