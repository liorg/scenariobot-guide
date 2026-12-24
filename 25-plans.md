---
id: 25-plans
title: Your plan, your limits and the bill
label: Plan and billing
terms: ["plan", "billing", "balance", "price", "invoice", "payment", "subscription", "quota"]
screen:
  - screen-plan
  - screen-billing
url: /settings/plan
keywords:
  - plan
  - plans
  - pricing
  - price
  - upgrade
  - downgrade
  - change plan
  - quota
  - limit
  - limit reached
  - cannot add
  - how many phones
  - how many bots
  - billing
  - bill
  - balance
  - pay
  - payment
  - card
  - CardCom
  - invoice
  - free plan
  - cooldown
  - wait before adding
  - performance test price
  - load test price
  - how much does a load test cost
  - rental price
  - price per minute
  - rent by the minute
  - shabbat free rental
related:
  - 14-settings
  - 20-rented-phones
  - 16-troubleshooting
actions:
  - id: see-my-plan
    description: Show the current plan and what is used
    screen: screen-plan
    target: plan-usage
    type: navigate-highlight
    api: plan_me_retrieve
  - id: change-plan
    description: Show where to change plan
    screen: screen-plan
    target: plan-change
    type: navigate-highlight
    api: plan_change
  - id: open-billing
    description: Show what is owed, on the billing tab
    screen: screen-billing
    target: plan-balance
    type: navigate-highlight
    api: billing_summary_retrieve
  - id: pay-balance
    description: Show where to pay the balance
    screen: screen-billing
    target: plan-pay
    type: navigate-highlight
    api: billing_checkout_create
---
# 25. Your plan, your limits and the bill

**How to get there:** the **💎 badge in the top bar** shows your plan and opens
the plan picker. **Settings → 💎 Plan** and **Settings → 💳 Billing** are the
full versions.

**URL:** [`grossman.bot/settings/plan`](https://grossman.bot/settings/plan) ·
[`grossman.bot/settings/billing`](https://grossman.bot/settings/billing)

![Plan and usage](img/screen-plan.svg)

| # | What it is |
|---|---|
| **1** | The 💎 tab — 💳 Billing is next to it |
| **2** | What you are using against what the plan allows |
| **3** | Slots freeing up — not free yet |
| **4** | **Change plan** — opens the plans, with every tier side by side |
| **5** | Nothing is charged here — it joins the month's balance |

**The two Change plan buttons are not the same button.** The one here opens
the plans themselves; the one on 👤 Personal details only brings you to this
tab.

![The billing tab](img/screen-billing.svg)

| # | What it is |
|---|---|
| **1** | The 💳 tab — its dot means there is a balance |
| **2** | Your plan, minus payments, across every month |
| **3** | **Pay now** — the whole balance |
| **4** | No card is stored here — the provider keeps it |
| **5** | A month opens to show every line in it |
| **6** | **Paid** · **Partly paid** · **Due** |

**There is no rental column.** Rentals are paid up front from your rental
credit and never reach this table ([Chapter 20](20-rented-phones.md#your-rental-credit)).

## What a plan limits

Three things are counted, and one thing is unlocked:

| | What it counts |
|---|---|
| **Phones** | the phones you added. **Rented phones don't count** ([Chapter 20](20-rented-phones.md)) — they are billed by the minute instead |
| **Bots (agents)** | **per phone** — every phone, personal or rented, gets the plan's number of bot (agent) slots |
| **Schedules** | your schedules, not counting finished ones |
| **API · Parallel executions** | on or off, by plan, rather than counted |

`∞` means no limit on that plan.

**The bot limit is per phone, not per account.** On a plan that allows 3, five
phones give you fifteen slots — three on each. They are not pooled, so a phone
with a free slot cannot lend it to a phone that is full. The number shown in
💎 Plan is **the fullest phone**: "2 of 3" means some phone is using two, not
that you have used two in total.

**Rented phones get their slots too** ([Chapter 20](20-rented-phones.md)) — the
plan's phone count excludes them, but the bot count does not.

**Only active bots (agents) count.** One that is inactive, ignored or ⛔
Unwanted is not using a slot — see the cooldown below for the catch.

## The plans

<!-- plans:begin — generated from the plans table; edits between the markers are overwritten -->
| Plan | Per month | Phones | Bots (agents) | Schedules | API | Parallel executions | Monitoring |
|---|---|---|---|---|---|---|---|
| **Free** | $0 | 1 | 1 | 1 | — | — | — |
| **Basic** | $19 | 2 | 3 | 10 | ✓ | — | ✓ |
| **Advanced** | $49 | 5 | 10 | ∞ | ✓ | ✓ | ✓ |
| **Enterprise** | Custom | ∞ | ∞ | ∞ | ✓ | ✓ | ✓ |

### Renting a phone, by the minute

| | |
|---|---|
| **Price** | $5 an hour |
| **Billed** | per minute — every minute that starts costs the hour price ÷ 60 |
| **Length** | none. It runs until you stop it |
| **Shabbat and Yom Tov** | no charge for Shabbat keepers, candle lighting to havdalah ([Chapter 20](20-rented-phones.md#shabbat-and-yom-tov-no-charge)) |

Rentals are **paid up front** from your rental credit, not added to the plan bill
([Chapter 20](20-rented-phones.md#your-rental-credit)).

*Last updated 2026-12-10.*
<!-- plans:end -->

**Load and performance testing** is done with parallel executions
([Chapter 13](13-executions.md#this-is-how-you-test-performance)), so it is
included only in the plans with ✓ under *Parallel executions* above.

> **This table is generated.** It is rewritten from the live plans table every
> time a plan or a rental price is saved, so it cannot drift from what you are
> actually charged. Anything typed between the markers is overwritten; prose
> about the plans goes outside them.

## When you hit a limit

The add button stops working and a banner says why. There are three of them and
they are not the same thing:

**💎 Plan limit reached.** You are at the plan's number. Upgrade, or remove one
of what you have.

**A phone you are deleting still counts** until it is actually gone — the
waiting period plus the removal itself ([Chapter 03](03-phones.md#deleting-a-phone)).
Deleting one and adding another in the same minute does not work.

**⏳ Wait before adding a new bot (agent).** This one surprises people:
**a bot (agent) you removed keeps its slot for 24 hours.** Deleting one and
adding another immediately does not work, and the banner tells you the time
it frees up.

That is deliberate. Without it, one plan with one bot slot could message an
unlimited number of people — add, send, delete, repeat. The wait is what stops
a small plan being turned into a bulk sender. **It applies however the bot
(agent) left**: you deleted it, you made it inactive, it was ignored, the person
replied STOP, or a rental ended.

**💎 Not included in your plan.** A whole feature — the API console, parallel
executions — rather than a count. Upgrading is the only way.

> **The limit is enforced on the server, not in the screen.** Hiding a button is
> a courtesy; the request is refused either way. Going around the UI with the
> API gets you the same `409`.

## Changing plan

Click **💎**, pick a plan, confirm. It takes effect immediately.

**Downgrading never deletes anything.** If you have five phones and move to a
plan that allows two, you keep all five — you simply cannot add a sixth until
you are under the limit. The dialog warns you first and lists what you are over
on.

### What you actually get charged

The rule is in your favour, and it is worth knowing before you time an upgrade:

> **You always pay the lower of the two prices** — what the plan cost when your
> month started (or when you switched to it, if that was later), and what it
> costs today.

So a price rise does not apply to a month already running; a price cut applies
straight away.

**But within one month, the most expensive plan you were on is what you pay.**
Upgrading for three days and dropping back still bills that month as the
upgrade. There is no proration — think in whole months.

## The bill

**You are not charged when you act. You accrue a balance, and pay it when you
choose.** Nothing is blocked while a balance is outstanding.

**Settings → 💳 Billing** shows:

- the **balance due** — your plan, minus everything paid
- **by month** — one row per month, each opening to show the plan charge
- each month marked **Paid**, **Partly paid** or **Due**
- the **payments** you have made

**Payments are applied oldest month first**, which is why a single payment can
leave one month `Paid` and the next `Partly paid`.

### Paying

**Pay now** sends you to CardCom's payment page for the whole balance, and
brings you back here. Tick **Save my card for next time** and the card is kept
by CardCom — **the platform never holds your card number**, only the last four
digits and the expiry, which is what the Payment method box shows.

A payment is only marked paid once the platform has confirmed it with CardCom
directly. If you land back with a failure, **nothing was charged**.

If you see *"Online payment is not available yet"*, card payment isn't switched
on yet. Your balance keeps accruing correctly and is waiting for you.

## When a price changes

Prices are not frozen. They are set centrally, and yours can change between
one month and the next — so the platform has a rule about **which price you
pay for the month the change lands in**, and it is the same rule in both
directions:

| The price | What you pay |
|---|---|
| **goes down** | the **new, lower** price — **this month**, not next |
| **goes up** | the **old** price for the rest of this month; the new one **from next month** |

**You are never charged more than you expected for a month already under
way.** A rise waits for the next month to begin; a drop does not wait at all.
Between them, the month you are in can only ever get cheaper.

**You are told twice before a rise takes effect**, not once it appears on the
bill: **30 days ahead and again 7 days ahead**, and a banner sits on
💳 Billing for the whole window in between. Each notice says the price now,
the price from the next month, and the date it changes — which is what you
need in order to decide whether to stay on that plan, and enough time to free
up phones and bots if you decide to move down
([the 24-hour wait](#common-questions) is part of that arithmetic).

A drop is simply applied; there is nothing to decide and nothing to warn
about.

**Phone rentals are not on this bill.** They are paid up front from your rental
credit — see [Renting a phone](#renting-a-phone).

> 🧪 **Pilot.** Card payment is not live yet. **Pay now** shows what you owe and
> marks the pilot; nothing is charged to a card. Your balance is kept, and card
> payment through CardCom opens right after the pilot.

## Renting a phone

Rentals are **not** part of the plan's phone count. They have one price per
hour, are **billed by the minute until you stop them**, and are **paid up front
from your rental credit** — not added to the plan bill ([Chapter 20](20-rented-phones.md)).

The rental dialog shows the price per hour and per minute. While the rental
runs, the amount so far is on the phone; the final amount is set when you stop.

**Rental credit is prepaid.** You top it up, rentals draw from it and stop
there; when it is used up, the minutes until the rentals end are not charged.
During the pilot, top-ups are free; card payment opens after the pilot
([Chapter 20](20-rented-phones.md#your-rental-credit)).

**Shabbat and Yom Tov are free for Shabbat keepers.** Tick **🕯 Shabbat & Yom
Tov** in the rest policy and choose a city ([Chapter 26](26-rest.md)), and no
minute is charged from candle lighting to havdalah, Yom Tov included. The
rental keeps running the whole time
([Chapter 20](20-rented-phones.md#shabbat-and-yom-tov-no-charge)).

**Weekend days alone earn nothing.** The bonus is tied to that one box, not to
how many days you marked as your weekend.

**A rental is billed by the minute, so a change reaches it in a minute.** If
the rate moves while your rental is running, the minutes you have already used
keep the price they were charged at, and **the new rate applies from the minute
the change takes effect** — up or down alike.

**That is the one place a rise does not wait**, and it is a consequence of the
unit rather than an exception to the rule: a plan is billed by the month, so a
rise waits for the next month; a rental is billed by the minute, so it waits
for the next minute. There is no 30-day notice for something that turns over
sixty times an hour. What protects you instead is that **you are never
re-billed for time already used** — a rise cannot reach backwards into the
hour you have already run — and that the running total is on the handset the
whole time ([Chapter 20](20-rented-phones.md#when-the-price-changes)).

## Common questions

**Do rented phones use up my phone limit?** No. They are billed by the minute
instead.

**My rental cost less than the hours it ran.** Shabbat and Yom Tov are not
charged for Shabbat keepers. The **Stop rental** dialog shows the billed time
and the free time before you confirm, and the rental's end notification and
text message repeat them ([Chapter 20](20-rented-phones.md#stop-a-rental)).

**I deleted a bot (agent) and still can't add one.** The 24-hour wait. The
banner gives the exact time.

**I downgraded — did I lose anything?** No. You keep what you have and cannot
add more until you are under the new limit.

**Are my rentals on the monthly bill?** No. The bill is the plan only; rentals
are paid up front from your rental credit.

**I was charged for a plan I only had for a few days.** A month is billed at
the most expensive plan that was active in it. There is no proration.

**Can I get an invoice?** The by-month breakdown is the record. For a formal
invoice, write to **contact@grossman.bot**.

---

**Next:** [Rest policy](26-rest.md) · [Settings](14-settings.md)
