---
id: 07-playback
title: Recording a scenario with playback
label: Playback
terms: ["playback", "recording", "record a call", "simulation", "build a scenario by talking"]
screen: screen-playback
url: /phones/scenarios/<phone>/<scenario>/playback
keywords:
  - playback
  - record a call
  - recording duration
  - opening message
  - build a scenario without dragging
  - write a scenario by talking
  - turn a conversation into a scenario
  - fine tuning after a recording
  - simulate a scenario
  - dry run
  - preview without sending
  - play pause reset
  - end a recording
  - recording ended
  - time is up
  - old recordings
  - record again
related:
  - 05-scenarios
  - 10-watching-a-call
actions:
  - id: run-playback
    description: Show where to start a playback recording
    screen: screen-playback
    target: pb-start
    type: highlight
  - id: set-recording-duration
    description: Show where to set how long the recording stays open
    screen: screen-playback
    target: pb-duration
    type: highlight
  - id: set-opening-message
    description: Show where to choose the message that opens the call
    screen: screen-playback
    target: pb-opening
    type: highlight
---
# 07. Playback

**How to get there:** open a scenario in the designer, then the **playback**
action. Or **▶ Playback** on its row in the **Scenarios** tab.

**The button is only on a scenario that has a bot (agent).** Playback opens a
real conversation, so there has to be someone to have it with — a scenario
with no bot assigned in ⚙ settings shows 🧩 Design and 🗑 and nothing else.

**URL:** `grossman.bot/phones/scenarios/<phone>/<scenario>/playback`

The parts in `<angle brackets>` are ids filled in as you click, so this one cannot be opened by typing it.

![Playback](img/screen-playback.svg)

| # | What it is |
|---|---|
| **1** | How long the call stays open |
| **2** | The message that opens it |
| **3** | When the window closes if you do nothing |
| **4** | Start recording |

## Two things wear the same name

Playback is one screen with **two modes**, and which one you get is decided
for you, by one question:

> Does this scenario have **both a phone and a bot (agent)**?

| | |
|---|---|
| **Yes** | **Recording** — a real call, really sent |
| **No** | **Simulation** — the scenario drawn out as a chat, nothing sent |

There is no switch and no warning. A scenario with a bot assigned in
⚙ settings always opens the recording dialog; one without always opens the
player. That is also why **▶ Playback only appears on a scenario that has a
bot** in the Scenarios list — from there, you can only ever reach the live
mode.

## Simulation — reading a scenario as a chat

The scenario's canvas is turned into a conversation and played against a
clock. **Nothing is sent, no call is created, and no bot is involved.**

Placeholders stay placeholders: a step whose text you never filled in shows as
*the step's default text*, not as something a person would receive. A menu
becomes a menu, buttons become buttons, and a selection shows as
**✓ the option chosen**.

Across the top:

| | |
|---|---|
| **Time** | where the clock is, against the length of the whole conversation |
| **Messages** | how many are showing, against how many there are |
| **Duration** | hours, minutes and seconds — how long the replay should take |
| **▶ Play** / **⏸ Pause** / **⟲ Reset** | the clock |

**It is a clock, not a conversation.** Messages appear as their moment
arrives, which is the point: it shows you the *pacing* a real person would
experience, including the waits, which a flow chart cannot.

You can still type in the box at the bottom, and what you type is echoed back
as **Received: "…" ✅**. That is the simulation acknowledging you, not a bot
answering.

## Recording — writing a scenario by having the conversation

**The other mode is a way to write a scenario instead of drawing it.**

You open a real conversation with the bot (agent) you mean to test, talk to it
for a length of time you set, and what was said becomes the steps. The
designer is still where a scenario is finished — but it is not where it has to
be started, and starting there is the slow way.

> **This one really sends.** The screen shows a call id and an **Active**
> chip, the opening message goes out over WhatsApp, and the window counts
> down. You are talking to the real bot, not to a preview.

**The aim is to type as little as possible in the designer.** A recording
gets the shape of the conversation down — what you send, what comes back, in
what order — which is the part that is tedious to drag card by card and easy
to get wrong from memory. What is left afterwards is tuning, not building.

## You can type from either end

The phone is **shared**, so there are two keyboards into the same
conversation and it makes no difference which you use:

| Where | When it suits |
|---|---|
| **The recording screen** | you are at the computer with the designer one click away |
| **The phone itself** | the wording matters — you are writing as the person would, in WhatsApp, with their keyboard |

The same messages arrive either way and land in the same recording. Swap
between them mid-conversation if you like.

## Then tune it in the designer

A recording is a first draft, and it is faithful rather than clever: it writes
down exactly what happened, including the parts you only said once and the
exact words you happened to use. Open the canvas and fix that
([Chapter 05](05-scenarios.md#the-designer)):

- **Remove the steps you don't want.** Small talk, a message you sent twice,
  anything that was part of the conversation but not part of the test.
- **Loosen the matching.** This is the big one. A recorded reply is stored as
  what arrived, and an EXPECT step with no match mode set is **Exact** — so
  the next real reply, worded differently, fails. Switch it to **Contains**
  and match on the word that actually matters
  ([Chapter 06](06-components.md#match-mode)).
- **Add what a conversation cannot express** — a Deno script step for a check
  no wording can make, a retry count, a longer wait
  ([Chapter 06](06-components.md)).

**Recording gets you the order; the designer gets you the tolerance.** A
scenario that was recorded and never tuned usually passes once — against the
very conversation it was recorded from — and fails the next day. That is not a
fault in the recording; it is the step that was skipped.

## Starting one

**Playback** asks two questions before anything happens, in a dialog headed
**⏱ Set Recording Duration** with the scenario and the bot (agent) named under
it — *NEW TEST TRANSFER AGENT · TEST AGENT*.

**Duration** — how long the call stays open, in minutes. A **− 05 +** stepper
that runs from **1 to 120**, with **2′ 5′ 10′ 15′ 30′** beside it for the
common ones, and five minutes to begin with. This is the budget for the whole
conversation, not per step.

**📤 Opening message** — *Sent automatically when the call opens, as in the
Cloud API.* It is a dropdown, and **only published templates are in it**, each
shown as `name (lang) · N params`. The first entry is **None — start empty**,
and it is a real choice: pick it and the call opens with nothing sent, which
is what you want for a number that has already written to you.

The reason a template is the default at all is the one WhatsApp imposes
everywhere else: outside an open conversation window, only a template may
start a conversation ([Chapter 08](08-templates.md)).

**A template with parameters asks for them here**, one field per slot, each
labelled with where it belongs — `body.{{1}}`. They arrive **pre-filled with
the examples saved on the template**, so a well-written template needs no
typing at all.

Under them sits the rendered message, as it will arrive. And **▶ Start
Recording is disabled while any parameter is empty**, with *N parameter values
missing* in red — you cannot open a call with a half-filled template.

At the foot, in plain words, **⏰ Expires at: 05:32 PM** — the duration turned
into a clock time, so you can see when the window shuts before you commit.

## While it runs

The header becomes the status line, and it is worth reading left to right:

> ⏱ **Playback**   call: `65c69125…`   ● **Active**   ✓ `check_contact`
>    **04:31**

The call id is the same one the call will be filed under afterwards, the chip
names the template that opened it, and the clock counts **down** — not up.

Under it, **💬 Chat** with a message count, the conversation so far, and
**‹•••› ⏳ Waiting for reply…** whenever the scenario is sitting on an expect
step. A compose box and **Send** run along the bottom.

**The box is locked until the opening message has gone.** While it is on its
way the screen says *Sending the opening message…*, and the box says *Waiting
for the opening message to be sent…* — so you cannot get a word in ahead of
the template and break the order of the conversation you are recording.

**Send is gray whenever it cannot be pressed**: the box is empty, the
recording is not active, or a message is on its way. While one is being sent
the button says *Sending...*, a thin bar moves above the box, and your text
stays there until it has gone — so if sending fails, nothing has to be typed
again.

The status beside the call id is one of **Active**, **Starting**,
**Completed**, **Failed** or **Idle**, and the chat closes with the matching
line: ✅ *Call ended*, ❌ *Call failed*, or ⛔ *Call cancelled*.

**🧩 Design is the button the whole feature exists for.** It takes the
conversation on the screen, turns it into canvas steps, **saves them onto the
scenario**, and opens the designer there. That is the moment a recording
becomes a scenario.

**Design is locked while the recording runs.** End it first; the button lights
up once the recording is over and at least one message was recorded.

> **It replaces the scenario's canvas with what was just recorded.** Anything
> that was on the canvas before is gone. On a new, empty scenario that is
> exactly what you want; on one you have already built, press it only if you
> mean to start again from this conversation.

Four buttons at the top right:

| Button | What it does |
|---|---|
| **■ End** | closes the call now, without waiting for the clock, and opens the end window |
| **↻** | refreshes the conversation |
| **🧩 Design** | turns the recording into the scenario, and opens the designer on it — once the recording has ended |
| **↶ Back** | while recording, ends it like **End**; after that, leaves the screen |

## When it ends

Press **End** or **Back**, or let the clock run out, and a window opens:
**✅ Recording ended**, or **⏰ Time is up** when it was the clock. It says how
many messages were recorded and how long the recording was.

| | |
|---|---|
| **Design** | saves the conversation as the scenario's steps and opens the designer |
| **Cancel** | **saves nothing.** The conversation stays on the screen, and **🧩 Design** stays lit if you change your mind |

If the scenario already has steps, the window says how many, because **Design
replaces them**. If nothing was recorded it says *No messages were recorded*,
and there is nothing to design from.

Someone with **Read** access sees **View** in place of **Design**: they can
record and talk to the bot, but not change the scenario.

## Recording the same bot (agent) again

**Every recording starts clean.** Starting one retires the earlier recordings
of that bot (agent), including any made from another scenario, so an old
message cannot turn up in the new one:

- The earlier recordings no longer appear in that bot's list of calls.
- Their messages stay in the bot's chat under **Calls** — nothing disappears
  from the conversation itself.
- **A recording still open for that bot is closed**, even when someone else
  started it. Their screen shows that the recording ended.
- A scenario you already made from an earlier recording is not affected, and
  neither are calls started by a schedule or a trigger.

So if you want to keep a recording, press **Design** before you record that
bot again.

## What it is not

It is not a performance or load test — it says nothing about how the bot holds
up when it is busy. For that, see
[Chapter 13](13-executions.md#this-is-how-you-test-performance).

**And in recording mode it is not a dry run.** Everything you type goes to a
real number over WhatsApp and is counted like any other call, so record
against a bot (agent) you are happy to message. If you wanted the dry run, you
wanted the other mode — and the way to get it is a scenario with no bot
assigned.

---

**Next:** [Templates](08-templates.md)
