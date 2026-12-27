---
id: 10-watching-a-call
title: Watching a call run live
label: Live call
terms: ["live call", "active call"]
url: /phones/scenarios/<phone>/<scenario>/playback
keywords:
  - live call
  - running call
  - active call
  - watch a call
  - stop call
  - end call
  - countdown
  - type on the test phone
related:
  - 07-playback
  - 11-reading-a-call
  - 04-contacts
---
# 10. Watching a call run

**A call you can watch while it happens is a call you started yourself.**
There is one screen for it, and it is the live side of
[playback](07-playback.md): you open a recording against a bot (agent), and
what you are watching is that call.

**How to get there:** a scenario that has a bot → **▶ Playback** → set the
length → **▶ Start Recording**.

## Two keyboards, one conversation

The test phone is shared, so you can hold the conversation from either end and
it makes no difference which:

| | |
|---|---|
| **The recording screen** | type in the box at the foot of the chat |
| **The test phone itself** | type in WhatsApp, as the person would |

The same messages land in the same call either way, and you can swap between
them mid-conversation. Typing on the handset is the better choice when the
wording matters, because you are writing in the app the real person uses.

## What the screen tells you

| | |
|---|---|
| the **call id**, shortened | the same id the call is filed under afterwards |
| the **status** | Starting · **Active** · Completed · Failed, with a pulsing dot while it is live |
| the **opening template** | `… name` while it is going out, `✓ name` once it has |
| the **countdown** | how long the call has left — **it turns red under 30 seconds** |
| **💬 Chat**, with a count | every message so far, newest at the bottom |
| **⏳ Waiting for reply…** | the call is sitting on an expect step |

The countdown runs **down**, not up: a recording is a window you bought, and
when it closes the call ends by itself.

## Ending it early

**⏹ End** closes the call there and then, without waiting for the clock. The
conversation stays, and you can read it afterwards like any other call
([Chapter 11](11-reading-a-call.md)) — until you record the same bot (agent)
again, which retires the earlier recording.

A window then offers **Design**, to turn the conversation into the scenario's
steps, or **Cancel**, which saves nothing
([Chapter 07](07-playback.md#when-it-ends)).

**↻** beside it re-reads the conversation, for when you have been typing on
the handset and want the screen to catch up.

## A call you did not start

**Most calls have no live view.** A schedule firing at 09:00, or a trigger
going off while you are elsewhere, runs without a screen attached to it —
there is nothing to watch, by design: the run does not wait for anyone.

What you get instead is the whole of it afterwards, in more detail than a live
panel could show: every step, every event, every mismatch, with timings →
[Chapter 11](11-reading-a-call.md).

So **if you want to see a scenario happen, start it yourself** as a recording.
If you want to know what happened, read the call.

---

**Next:** [Reading a finished call](11-reading-a-call.md)
