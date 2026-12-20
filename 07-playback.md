---
id: 07-playback
title: Testing a scenario with playback
label: Playback
terms: ["playback", "recording", "record a call"]
screen: screen-playback
url: /phones/scenarios/<phone>/<scenario>/playback
keywords:
  - playback
  - test a scenario
  - record a call
  - recording duration
  - opening message
  - try a scenario by hand
  - preview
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
action. Or from the **🤖 Scenarios** tab on a phone.

**URL:** `grossman.bot/phones/scenarios/<phone>/<scenario>/playback`

The parts in `<angle brackets>` are ids filled in as you click, so this one cannot be opened by typing it.

![Playback](img/screen-playback.svg)

| # | What it is |
|---|---|
| **1** | How long the call stays open |
| **2** | The message that opens it |
| **3** | When the window closes if you do nothing |
| **4** | Start recording |

## What it is

A scenario as a **chat window** — one side's messages against the other's —
instead of as a diagram, **for a length of time you set**.

Reading a flow chart tells you the structure. Reading a chat tells you how it
will actually feel to the person on the other end. Playback is the fastest way
to catch an awkward sentence, a missing greeting, or two messages that read
oddly back-to-back.

> **This opens a real call.** The screen shows a call id and an **Active**
> chip, the opening message goes out over WhatsApp, and the window counts
> down. Use a bot (agent) you are happy to message.

## Starting one

**Playback** asks two questions before anything happens, in a dialog headed
**⏱ Set Recording Duration** with the scenario and the bot (agent) named under
it — *NEW TEST TRANSFER AGENT · TEST AGENT*.

**Duration** — how long the call stays open, in minutes. A **− 05 +** stepper,
with **2′ 5′ 10′ 15′ 30′** beside it for the common ones. This is the budget
for the whole conversation, not per step.

**📤 Opening message** — *Sent automatically when the call opens, as in the
Cloud API.* Two ways to fill it:

| | |
|---|---|
| **A template** | a dropdown of this phone's approved templates, each with its language and how many parameters it takes — `check_contact (en_US) · 0 params` |
| **Free text** | a box under it, for a number that has already written to you |

The choice is the same one WhatsApp imposes everywhere else: outside an open
conversation window only a template may start a conversation
([Chapter 08](08-templates.md)).

Under both, in plain words, **⏰ Expires at: 05:32 PM** — the duration turned
into a clock time, so you can see when the window shuts before you commit.

Then **▶ Start Recording**.

## While it runs

The header becomes the status line, and it is worth reading left to right:

> ⏱ **Playback**   call: `65c69125…`   ● **Active**   ✓ `check_contact`
>    **04:31**

The call id is the same one the call will be filed under afterwards, the chip
names the template that opened it, and the clock counts **down** — not up.

Under it, **💬 Chat** with a message count, the conversation so far, and
**‹•••› ⏳ Waiting for reply…** whenever the scenario is sitting on an expect
step. A compose box and **Send** run along the bottom.

Four buttons at the top right:

| Button | What it does |
|---|---|
| **■ End** | closes the call now, without waiting for the clock |
| **↻** | refreshes the conversation |
| **🧩 Design** | jumps straight into the designer for this scenario |
| **⌃ Back** | leaves the screen; the call keeps its own clock |

## What it is not

It is not a performance or load test — it says nothing about how the bot holds
up when it is busy. For that, see
[Chapter 13](13-executions.md#this-is-how-you-test-performance).

---

**Next:** [Templates](08-templates.md)
