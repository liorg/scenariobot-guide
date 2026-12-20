---
id: 13-executions
title: Parallel executions across many phones
label: Load test
terms: ["load test", "performance", "execution", "parallel"]
screen: screen-executions
url: /executions
keywords:
  - bot (agent)
  - execution
  - parallel
  - many phones
  - bulk run
  - wizard
  - pending
  - run
  - copied scenarios
  - targets
  - performance
  - performance test
  - load testing
  - load test
  - stress test
  - how many at once
  - test the bot under load
  - how fast does the bot answer
  - parallel run
related:
  - 09-schedules
  - 08-templates
  - 16-troubleshooting
actions:
  - id: new-execution
    description: Show where to create an execution
    screen: screen-executions
    target: ex-new
    type: navigate-highlight
    api: execution_create
  - id: check-execution-status
    description: Show an execution's status
    screen: screen-executions
    target: ex-0-status
    type: navigate-highlight
    api: execution_list
  - id: run-execution
    description: Show where to run an execution
    screen: screen-executions
    target: ex-0-run
    type: navigate-highlight
    api: execution_run
---
# 13. Parallel executions

**How to get there:** **Top bar → Executions.**

**URL:** [grossman.bot/executions](https://grossman.bot/executions)

Also [grossman.bot/executions/new](https://grossman.bot/executions/new) for the
wizard, and `grossman.bot/executions/<execution>/run` for the run confirmation.

![Parallel executions](img/screen-executions.svg)

| # | What it is |
|---|---|
| **1** | New Execution — the four-step wizard |
| **2** | The target phones — first two, then +n |
| **3** | How many templates were copied, and their prefix |
| **4** | pending n = the Scheduler has not picked the jobs up yet |
| **5** | Run — disabled while anything is pending |

> **Parallel executions are a plan feature** — see which plans include them in
> [Chapter 25](25-plans.md). On a plan without them the section is not in the
> top bar at all.

**The bot (agent) you test should have a profile.** Its capabilities, domains
and context are set in the bot's **Edit** dialog
([Chapter 04](04-contacts.md#what-the-bot-agent-is-for)) and describe what it is
supposed to do — which is what makes an answer right or wrong rather than
merely present.

## What it is

One scenario, **copied onto several phones**, all talking to the **same
bot (agent)**. Instead of building the same conversation by hand on every phone, you
pick a scenario that already works on one phone and the platform reproduces it
on the others.

That is the whole idea: a **source** scenario on one phone, duplicated to as
many **target** phones as you choose, each against the one bot (agent) you name.

### What actually gets created

For every target phone, three things are copied, and the names are predictable
on purpose:

| Copied | Named | Example |
|---|---|---|
| the scenario | `{run name} {scenario}` | `run_20261025_1130 Welcome flow` |
| each template it uses | `{prefix}_{template}` | `run_20261025_1130_check_contact` |
| a schedule to fire it | `{run name} JOB`, **manual** | `run_20261025_1130 JOB` |

So a run against five phones using two templates creates five scenarios, ten
templates and five schedules. The summary step counts it all out before you
commit, which is the moment to notice a number that looks wrong.

The schedules are **manual** — they never fire on a timer. The ▶ button on the
execution is what runs them, all of them, in parallel.

## This is how you test performance

**Parallel executions are the platform's load test.** Every target phone opens
its own conversation with the same bot (agent) at the same moment, so twenty
targets mean twenty people talking to that bot at once. Running the scenario on
one phone tells you whether the bot answers correctly; running it on twenty
tells you whether it still answers correctly, and how quickly, when it is busy.

Read the result in the calls the run produces ([Chapter 11](11-reading-a-call.md)):

- **Each call's timing** — the gap between a question and the reply. Compare
  the one-phone run against the twenty-phone run; a bot that holds up keeps the
  same gaps.
- **Which calls expired.** A timeout under load, where the same scenario passes
  alone, is the clearest sign that the bot is at its limit.
- **Which step gave way first.** Usually the one calling something slow behind
  the bot, not the first step.

Raise the target count run by run rather than jumping to the maximum — the
number where timeouts begin is the result you are after, and you only see it if
you pass through it.

## Creating one — the wizard

**＋ New** opens a four-step wizard at
[/executions/new](https://grossman.bot/executions/new).

### Step 1 — the bot (agent)

Type a name or a number and pick from the list. The search covers **your active
bots (agents)** across all your phones, and it behaves differently depending on what
you type:

| You type | You get |
|---|---|
| nothing | the bots (agents) linked on the **most** phones first |
| digits | matches by number |
| text | matches by name |

Each result shows how many of your phones that bot (agent) is already linked on —
that count is the useful one, because those are the phones the run can use.

The number must be in international form without a plus: **`972` followed by
8–10 digits**. Picking from the list fills it in correctly, so typing by hand is
the slow path. Enter moves on.

### Step 2 — the target phones

The bot (agent)'s card appears with the phones it is linked on. Tick the ones to run
against.

**Only linked phones (Baileys) can be targets.** A Cloud API phone is shown but
cannot be ticked, and hovering it says why. Cloud API templates live on the
business account rather than on the phone, so the per-phone template copying
this feature relies on has nothing to copy to.

A phone that is linked to the bot (agent) but **disconnected** can still be ticked —
its status is shown in amber. It will not run until it is back.

### Step 3 — the source

Two choices, in order:

1. **The source phone** — your phones, each showing how many scenarios it has.
2. **The scenario** — that phone's scenarios, with their descriptions.

**Only published originals are offered, in both lists.** A scenario that is
itself a copy made by an earlier execution is not a source, and a phone whose
only published scenarios are copies does not appear in the first list at
all.

Picking a scenario lists the **templates it uses**. That list is what the prefix
in the next step will be applied to, so if it is empty, no templates will be
copied — which is fine for a scenario that only sends free text.

### Step 4 — names and the summary

| Field | Notes |
|---|---|
| **Run name** | free text, up to 80 characters. Left empty, it is filled with `run_<date>_<time>` |
| **Template prefix** | derived from the run name automatically — lowercase, letters, digits and `_` |

The prefix follows the run name as you type it, **until you edit the prefix
yourself**; after that it is yours and stops being overwritten. It must start
with a letter, may hold only `a-z`, `0-9` and `_`, and is **at most 40
characters**. An invalid prefix outlines the field in red and blocks the finish
button — and so does clearing the run name, which is filled in for you when you
arrive at this step but may not be left blank.

**A name that starts with a digit still works.** The prefix is derived by
lowercasing, turning anything else into `_`, and — if the result does not start
with a letter — putting `run_` in front. *2026 campaign* becomes
`run_2026_campaign`.

The summary beneath lists the bot (agent), the source, every target phone, and the
exact names of every scenario, template and job that is about to be created.
**Read it.** This is the step where "five phones" rather than "two" is cheap to
notice.

**✔ Create** builds everything. It does not run anything.

## The list

**Ten rows a page**, and the size is a platform setting rather than something
you choose. Delete the last execution on a page and you are put on the new
last page rather than on an empty one.

One row per execution:

| Column | Shows |
|---|---|
| **Bot (Agent)** | the number the run talks to, and the bot (agent)'s name |
| **Job** | the schedule name, and `manual` beneath it |
| **Phones** | the first two target numbers, then `+n` |
| **Source** | the scenario that was copied, and the phone it came from |
| **Templates** | how many were copied, and the prefix as `prefix_*` |
| **Last run** | when it last fired |
| **Status** | the run's state, **pending n**, or **empty** |

### Empty — the execution outlived its phones

An execution keeps pointing at the phones you picked, and those phones can go
away: deleted, or a rental that ended. When **none of them is left** the row
changes rather than failing later:

- the row is **dimmed**
- the Phones column says there are none left
- the status is **empty**, with a tooltip explaining it
- **▶ Run is disabled** — there is nothing to run it against

**The row is left in place on purpose.** It still tells you what was built and
under which prefix, which is what you need to find the scenarios and templates
that were copied onto those phones before they went
([Worth knowing](#worth-knowing)).

A second, narrower version of the same thing: if the **source scenario** was
deleted, a red *source deleted* chip appears beside its name. The execution
still runs — it copied what it needed when it was created — but you can no
longer trace it back.

### Pending

**Pending** means the jobs are queued and the Scheduler has not picked them up
yet. While anything is pending, the screen **refreshes itself every five
seconds** and the ▶ button is disabled — you cannot start a run that is already
starting. The refresh stops on its own once nothing is pending, so a quiet
screen is not polling.

This is the normal state for the first few seconds after ▶. If it stays pending
for much longer, the Scheduler is the thing to check.

## Running one

▶ **Run** opens a confirmation listing the job name, the bot (agent) and how many
phones are about to be used. Nothing is sent until you confirm.

The confirmation has its own address, `/executions/<execution>/run`, so it
survives a refresh — and if the execution has since been deleted, you are
returned to the list rather than left looking at a dialog for something that no
longer exists.

| Button | Does |
|---|---|
| ▶ **Run** | sets every target phone's job to fire **now**, so the Scheduler picks them all up on its next pass |
| ⏸ | pauses the jobs that **have not fired yet** |
| 🗑 | deletes the execution and its copies — asks first |

**▶ is all-or-nothing.** If even one of the jobs is already firing, the whole
run is refused rather than half-started — which is what the disabled button
during *pending* is protecting you from.

**⏸ cannot recall a job that has already gone.** It pauses everything still
waiting and clears its next run; a phone whose job is mid-flight finishes its
call. Stopping a five-phone run a second after ▶ will usually stop five; a
minute after ▶, none.

**The one-call-per-bot (agent) rule still applies.** Many phones calling one bot (agent)
at once is exactly what this feature is for and is allowed. The same *phone*
calling the same bot (agent) twice at once is not, and the second attempt is
refused.

## Deleting — it takes the copies with it

**🗑 removes the scenarios, templates and schedules it created**, not just the
row in the list. That is the opposite of what a "delete the execution" button
usually means, and it is the right behaviour: those copies exist only because
this execution made them, and nothing else refers to them.

The order is schedules, then scenarios, then templates — and **anything still
referenced survives**. A copied scenario that already has calls against it
cannot be deleted without destroying its history, so it is kept; a schedule
that cannot be deleted is **paused** instead. Each survivor is reported back
as *kept*, so nothing disappears silently and nothing is orphaned quietly.

**A delete is refused outright while any of its jobs is firing.** Finish or
stop the run first.

## Deleting one of the copied scenarios

You can also delete a single copy, from its own phone, without touching the
execution. The platform notices and tidies up around it — **on every route,
because it hangs off the delete itself rather than off the button**:

| What you deleted | What happens to the execution |
|---|---|
| **a copied scenario** | **that phone drops out** — its `{run} JOB` schedule and its `{prefix}_*` templates go with it, and the other phones carry on untouched |
| **the source scenario** | **nothing is removed.** The copies are independent, with templates of their own, so they keep running; only the link back is cleared |

The second case is the one behind the red **source deleted** chip in the list
— it is a deliberate detachment, not a broken pointer.

## Worth knowing

**Templates are created approved and published.** This is the one place the
platform does not wait for the provider: a copy is inserted as **approved** and
**published** on the target phone, so the run can start at once. It is the
whole point of the per-phone copy — and the reason target phones must be
linked (Baileys) ones, where approval is the platform's to give
([Chapter 08](08-templates.md)).

**A prefix collision aborts the whole creation.** If `{prefix}_{template}`
already exists on any target phone in that language, nothing is created at all
and the error names the clash. Change the prefix and try again — it is the one
field worth making distinctive.

**What gets built, and under what name:**

| | Name |
|---|---|
| the scenario, on each target phone | `{run name} {source scenario name}` |
| each template | `{prefix}_{template name}` |
| the schedule | `{run name} JOB` — type **manual**, with no next run until you press ▶ |

**Every copy is a `scheduler` scenario**, whatever the source was. It is fired
by its own schedule, so that is the event type it needs.

---

**Next:** [Settings and account](14-settings.md)
