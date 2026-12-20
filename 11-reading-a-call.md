---
id: 11-reading-a-call
title: Reading a finished call
label: Finished call
terms: ["call", "history", "report"]
screen:
  - screen-call-history
  - screen-call-grid
  - screen-call-flow
url: /phones/<phone>/contacts/<contact>/calls/<call>
keywords:
  - call history
  - past calls
  - flow diagram
  - flow chart
  - events tab
  - timeline
  - why it stopped
  - expired
  - completed
  - failed
  - debug a call
related:
  - 10-watching-a-call
  - 16-troubleshooting
actions:
  - id: check-call-outcome
    description: Show how a call ended
    screen: screen-call-history
    target: ch-outcome
    type: highlight
    api: contact_call_flow_retrieve
  - id: find-unmatched-replies
    description: Show replies that matched no branch
    screen: screen-call-history
    target: ch-stat-2-value
    type: highlight
    api: contact_call_flow_retrieve
  - id: find-last-step
    description: Show the last step a call reached
    screen: screen-call-history
    target: ch-stat-3-value
    type: highlight
    api: contact_call_flow_retrieve
  - id: inspect-failed-reply
    description: Show the reply that did not match
    screen: screen-call-history
    target: ch-ev-2-flag
    type: highlight
    api: contact_call_flow_retrieve
---
# 11. Reading a finished call

**How to get there:** **Top bar → Phones → a phone → 👥 Bots (Agents) → click a
bot (agent).** The list below the live panel is every past call, newest first.

**URL:** `grossman.bot/phones/<phone>/contacts/<contact>/calls/<call>`

The parts in `<angle brackets>` are ids filled in as you click, so this one cannot be opened by typing it.

![A finished call](img/screen-call-history.svg)

| # | What it is |
|---|---|
| **1** | How the call ended |
| **2** | Replies that matched no branch — the number to watch |
| **3** | The last step reached — where it stopped |
| **4** | The reply that did not match, and what was expected |

## Getting there — the 📞 button

Calls are kept **per bot (agent)**, not in one big pile, and the way in is the
**📞** button at the end of that bot's row in the bots (agents) table
([Chapter 04](04-contacts.md#the-bot-agent-table)). Its tooltip is *Scenario
calls*. The ✏️ beside it edits the bot and the 🗑 removes it — the three are
easy to confuse, and only the first is read-only.

![One bot's scenario calls](img/screen-call-grid.svg)

| # | What it is |
|---|---|
| **1** | Whose calls these are — reached by 📞 on the bot's row |
| **2** | What started it — ⏰ a schedule or ⚡ a trigger |
| **3** | Sent / received, and mismatches beside it |
| **4** | 🏁 Flow opens the call |

It opens that bot's own list, under a header that repeats who you are looking
at — avatar, name, number, and the **ACTIVE** chip — so you cannot mistake
whose calls these are. Above the table: **📞 Scenario calls · 2 calls · page
1/1**.

The address is worth keeping:

```
/phones/<phone>/contacts/<contact>/calls
/phones/<phone>/contacts/<contact>/calls/<call>
```

## The list

Each row shows scenario, status, start time, duration, message counts,
mismatches, and whether it was **scheduled ⏰** or **triggered ⚡**. At the end
of every row is a **🏁 Flow** button — that is the one that opens the call.

| Status | Meaning |
|---|---|
| **Completed** | ran to the end |
| **Failed / Error** | a step failed |
| **Aborted** | someone stopped it |
| **Expired / Timeout** | ran out of time waiting for a reply |
| **Running / Pending** | still going |

Filter with the chips along the top. **Both the filter and the paging happen on
the server**, so the counts you see are for the whole history, not just the page
in front of you.

## The flow chart

**🏁 Flow** opens it. The title bar says the scenario's name and then the word
that governs everything on it:

> NEW TEST TRANSFER AGENT
> Flow chart · **Snapshot** · 🕒 12/20, 03:34 PM

![The flow chart of a finished call](img/screen-call-flow.svg)

| # | What it is |
|---|---|
| **1** | Snapshot — the scenario as it was when this call ran |
| **2** | What the call ran under — not what happened |
| **3** | How to read a card |
| **4** | Send steps on the left, expect steps on the right |
| **5** | The step id — the same one in the export and in every event |
| **6** | The raw timeline, with a count |

**Snapshot** means the scenario **as it existed when that call ran**, not as it
looks today. Editing a scenario never changes your old reports.

A row of chips under the tabs gives the call's terms of engagement — the
settings it ran under, not what happened:

| Chip | What it says |
|---|---|
| ⏰ **Scheduled** | what started it — the other value is ⚡ Trigger |
| 🎯 **Priority 15** | its place in the queue |
| 💬 **Delay 3:00** | the wait between steps |
| 🕒 **Estimated 18:00** | how long the scenario was expected to take |

Then the legend, which is the key to reading the cards:

| | Meaning |
|---|---|
| ✓ **Done** | the step finished |
| ✗ **Failed** | it did not |
| □ **Not reached** | never got there, because something earlier failed |
| 🔁 **×N** | attempts — how many times a step was retried |

**The two sides of the canvas become two columns.** Send steps sit on the left,
expect steps on the right, in the order they ran, so the shape of the
conversation is visible before you read a word of it.

Each card carries the step's **type** in colour (`INPUT`, `TEXT`,
`AGENT_TRANSFER`, `AGENT_SEND_BACK`), its **value**, its **step id**, its side
(`send` / `expect`), and on the right its outcome and the time — with the
offset from the start of the call in brackets:

> 🔁 **AGENT_TRANSFER**  agent_transfer
> `ff56397c`  expect    ✓   🕒 05:36:25 PM **(+121:43)**

**Click a leaf for full details** — the hint is on the screen, and the detail
is the step's whole stored definition, not a summary.

## The events tab

**🔭 Events**, beside the flow chart, carries a count in its tab — **21** for
the six-step call above. It is the raw timeline: every step started and done,
every message sent, every reply received, every timeout and every mismatch,
each with a timestamp and the same `(+mm:ss)` offset.

Each event is one line plus its payload:

| Event | Payload |
|---|---|
| `step_started` | the step id |
| `message_sent` | `message:` — free text, or `[template] check_contact` |
| `step_done` | the step id |
| `reply_received` | `message:` and `contact_id:` |
| `agent_transfer` | `code:` `action:` `agent_kind:` `agent_name:` |

**The `agent_transfer` event is the one to read.** It is where the platform
writes down what it decided about the thing on the other end:

> `code: NOT_HUMAN`   `action: continue`   `agent_kind: unknown`  
> `agent_name: Monica`

`agent_name` is the value captured by the step's template — and the value
`{{AgentName}}` is replaced with in the reply that follows
([Chapter 06](06-components.md#agent-transfer-and-reply-to-agent)). `code` and
`action` are the decision itself: what it concluded, and whether the call went
on or stopped there. A rest policy that ends a call at a transfer shows up
here, as an action that is not `continue`
([Chapter 26](26-rest.md)).

## Using the two together

This pairing is the point of the product.

- **The diagram tells you *where* it broke.**
- **The events tell you *what actually arrived*.**

The most common finding: the reply is right there in the events, but the step
still failed — which means the EXPECT step's match mode was too strict. See
[Chapter 06](06-components.md#match-mode).

---

**Next:** [The chat view](12-chat-view.md)
