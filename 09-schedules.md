---
id: 09-schedules
title: Scheduling scenarios
label: Schedule
terms: ["schedule", "cron"]
screen:
  - screen-schedules
  - screen-schedule-edit
url: /scheduling
two_fa: run-blocked
keywords:
  - schedule
  - cron
  - run now
  - scheduled execution
  - recurring
  - timezone
  - next run
  - schedule log
  - never fires
related:
  - 13-executions
  - 10-watching-a-call
  - 16-troubleshooting
actions:
  - id: new-schedule
    description: Show where to create a schedule
    screen: screen-schedules
    target: sh-new
    type: navigate-highlight
    api: schedule_create
  - id: run-schedule-now
    description: Show where to run a schedule immediately
    screen: screen-schedule-edit
    target: se-run-now
    type: navigate-highlight
    api: schedule_run
  - id: read-schedule-log
    description: Show the log of the runs a schedule produced
    screen: screen-schedule-edit
    target: se-log-preview
    type: navigate-highlight
    api: schedule_list_paged
  - id: check-next-run
    description: Show when a schedule fires next
    screen: screen-schedules
    target: sh-0-next
    type: navigate-highlight
    api: schedule_list_paged
  - id: filter-schedules
    description: Filter schedules to one phone
    screen: screen-schedules
    target: sh-phone-filter
    type: navigate-highlight
    api: schedule_list_paged
---
# 09. Schedules

**How to get there:** **Top bar → Schedules.**

**URL:** [grossman.bot/scheduling](https://grossman.bot/scheduling)

Also [grossman.bot/scheduling/new](https://grossman.bot/scheduling/new) to create one, and `grossman.bot/scheduling/<schedule>` for a single schedule.

![The schedules screen](img/screen-schedules.svg)

| # | What it is |
|---|---|
| **1** | New schedule — scenario, phone, when |
| **2** | Filter to one phone |
| **3** | cron, once or manual |
| **4** | When it fires next — the clearest sign it is really set up |
| **5** | Run it now, without waiting |

## What a schedule is

A rule that fires a scenario at chosen times, so you don't have to start each
call by hand.

> **Your plan sets how many schedules you may have**, not counting finished
> ones ([Chapter 25](25-plans.md)).

## Creating one

**Two-step verification is required for a schedule to run.** The screen stays
open and you can set a schedule up, but **nothing will fire** until your mobile
number is verified — the attempt is refused with `TWO_FACTOR_REQUIRED` and the
schedule's log records it. Verify in
[Settings → 🔐](https://grossman.bot/settings/2fa),
[Chapter 14](14-settings.md); the orange banner at the top of the screen is the
shortest route.

A schedule that looks active but never produces a call is the symptom, so check
the banner before anything else.

**New Schedule** — *Configure a schedule for a published scenario* — asks for
four things and nothing else:

| Field | What goes in it |
|---|---|
| **Schedule name** | yours to choose; it is what the list and the log call this schedule |
| **Phone** | a dropdown of your phones, each as *number — label* |
| **Scenario (published)** | only published scenarios **of that phone** appear |
| **Schedule type** | **Hourly**, **Daily**, **Weekly** or **Monthly** |
| **Run time** | the clock time, `09:00 AM` |

**You do not write cron.** You pick a type and a time, and the platform turns
the two into one — `0 9 * * *` for daily at nine — which it then shows you,
read-only, at the top of the schedule. A **Summary** box under the form spells
the whole thing back in a sentence before you commit:

> **"transfer agent"**
> Scenario (published): **NEW TEST TRANSFER AGENT** · Daily · 09:00

Then **✓ Create Schedule**.

**You do not pick the bot (agent).** It comes from the scenario, and is overwritten
whenever you change which scenario the schedule runs.

### Whose nine o'clock

`09:00 AM` is nine **where the bot is**, and the platform works that out in
order:

| | Used when |
|---|---|
| **the bot's own rest policy timezone** | that bot was given one of its own ([Chapter 26](26-rest.md#per-bot-when-one-bot-is-different)) |
| **your rest policy timezone** | the usual case — the one in **Settings → 💤 Rest** |
| **your profile timezone** | no rest policy at all |
| **UTC** | nothing else is set |

The first of those that has a value wins, so a bot with no rest policy of its
own follows you, and changing yours moves it too.

**This is worth checking on an old schedule.** Scheduled runs used to be
worked out on Israel time for everybody, whatever the account said. They now
follow the chain above, so a schedule created before the change can fire at a
different hour than it used to — the stored time did not move, the clock it is
read against did.

The scenario must be **published**
([Chapter 05](05-scenarios.md#saving-vs-publishing)) and its bot (agent) must be
**linked** ([Chapter 04](04-contacts.md)), or nothing will run.

## Opening one

Open a schedule and the same three facts sit above everything, on every tab:

> **transfer agent**  · ● Ready
> Last Run: **—** · Next Run: **12/21/26, 07:00 AM**
> `cron: 0 9 * * *`

**Last Run and Next Run are the two that matter.** A schedule with no Next Run
is not going to fire, whatever else the screen says. The grey `cron:` line is
the expression your type and time were turned into — there to be read, not
edited.

![A schedule and its three tabs](img/screen-schedule-edit.svg)

| # | What it is |
|---|---|
| **1** | When it fires next — the clearest sign it is really set up |
| **2** | Your type and time, turned into one line — read-only |
| **3** | Run it now, without waiting for the clock |
| **4** | Every run this schedule produced, newest first |
| **5** | The schedule's own word for the firing — not the call's status |

Three tabs follow.

### ⏰ Schedule

The same form as when you created it, with **💾 Save Changes**, **Cancel**,
and a red **🗑 Delete** at the other end. One difference: the **phone is
fixed** — it shows as plain text with a *Fixed* label instead of a dropdown.
A schedule belongs to the phone it was made on, so moving it means making a new
one.

### ▶ Run

**▶ Run Now**, and beside it the sentence that saves the support ticket: *The
scheduler fires on its next pass after you click.* It queues the schedule for
now; the Scheduler picks it up on its next tick, so it starts **within moments
rather than instantly**. A short delay is normal and not a fault.

Under the button, the same three facts as a small table — **Next run**, **Last
run**, **Status**.

If the schedule is already firing, Run Now is refused until it finishes.

### Pausing one, from the list

**The status chip on a row is a control, not a label.** Click it and a short
menu opens with the only two states that are yours to set:

| | |
|---|---|
| **Active** | the schedule fires on its times |
| **Paused** | it stays set up and fires nothing |

Nothing else about the schedule changes, so a paused one keeps its times, its
scenario and its log, and starting it again is one more click. It is the right
tool for a schedule you want back next week — 🗑 Delete is for one you don't.

**The filter above the table takes four states** — Active, Paused, Completed
and Error — plus *All*. The last two are the Scheduler's to set, not yours.

### 📋 Event Log

Every run this schedule produced, newest first, each one a block you can fold
open.

The block's header line is the summary: the **bot (agent)** and the
**scenario**, a status chip, when it started, 🏁 when it finished, what
started it (`scheduler`), how long it took (**110s**), and a count of messages.

Open it and you get the raw events — `step_started`, `message_sent`,
`step_done`, `reply_received` — each with the step id, the step's kind in
brackets (`send_message`, `wait_reply`), a timestamp, and the payload as JSON:

```json
{ "message": "yes",
  "contact_id": "f246329d-e570-499d-ac83-4785fb63c9fb" }
```

It is the same material as a call's own Events tab
([Chapter 11](11-reading-a-call.md#the-events-tab)), gathered by schedule
instead of by call. Use this one to answer *did last night's run happen*, and
that one to answer *what went wrong in this call*.

**Three different vocabularies describe the same night's work**, and knowing
which one you are reading saves an argument with yourself:

| Where | The words |
|---|---|
| the **schedule's chip** in the list | *Running* while a job is in flight, otherwise *Ready* — and *Disabled* |
| a **run** in this Event Log | *Success*, *Failed*, *Stuck* |
| the **call** in the calls list ([Chapter 11](11-reading-a-call.md#the-list)) | *Completed*, *Failed*, *Error*, *Cancelled*, *Expired*, *Timed out*, *Active*, *Pending* |

They are about different things — the schedule's firing, the run, and the
conversation — so a run can be **Stuck** here and its call **Completed** over
there. That is not a contradiction: the call ran to the end, and the schedule
never got a clean finish back.

## What can stop a scheduled call

- The phone is **disconnected** → [Chapter 03](03-phones.md)
- The bot (agent) already has a **call running** — only one at a time per bot (agent)
- The scenario was **unpublished** after the schedule was made

All three show up in the schedule's log rather than as an alert, so it's worth
looking there when an expected message didn't go out.

---

**Next:** [Watching a call run](10-watching-a-call.md)
