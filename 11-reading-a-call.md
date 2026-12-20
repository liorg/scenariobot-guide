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
calls*.

**It is only there on an ✅ active bot.** A bot still at **NEW** has no calls
to show, so the button is not drawn at all — if you are looking for it and it
isn't there, the handshake was never finished
([Chapter 04](04-contacts.md#the-wizard-step-by-step)).

The ✏️ beside it edits the bot, and the 🗑 does **not** delete — it moves the
bot to *inactive* ([Chapter 04](04-contacts.md#deactivating-ignoring-restoring)).
Of the three, only 📞 changes nothing.

![One bot's scenario calls](img/screen-call-grid.svg)

| # | What it is |
|---|---|
| **1** | Whose calls these are — reached by 📞 on the bot's row |
| **2** | What started it — ⏰ a schedule or ⚡ a trigger |
| **3** | Sent out of expected, and mismatches beside it |
| **4** | 🔀 Flow opens the call |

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
of every row is a **🔀 Flow** button — that is the one that opens the call,
though clicking anywhere on the row does the same.

**The messages column is `sent / expected`**, not sent and received: how many
messages the scenario got out against how many replies it was waiting for.
💬 4/3 is a call that sent four and expected three — and a low first number
is the sign of a call that stopped early.

| Status | Meaning |
|---|---|
| **Completed** | ran to the end |
| **Failed** / **Error** | a step failed |
| **Cancelled** | someone stopped it |
| **Expired** / **Timed out** | ran out of time waiting for a reply |
| **Active** / **Pending** | still going |

**The chips along the top are built from the history itself.** **All** is
always there; after it comes one chip per status that this bot actually has,
and no others — so a bot that never failed is never offered a *Failed* filter.
A **↻** at the end re-reads the page.

**Both the filter and the paging happen on the server**, so the counts you see
are for the whole history, not just the page in front of you. Past seven pages
the numbers are abbreviated — `1 … 4 5 6 … 20`.

## The flow chart

**🔀 Flow** opens it. The title bar says the scenario's name and then the word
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
| ✓ **Done** | the step finished — *sent*, *delivered*, *read*, *matched*, *completed*, *done*, *success* or *ok* |
| ✗ **Failed** | it did not — *failed*, *error*, *timeout*, *mismatch* or *expired* |
| ▢ **Not reached** | drawn faded, with a dashed edge |
| 🔁 **×N** | attempts — a balloon on the corner of the card, and only when it is more than one |

**Not reached is not judged step by step.** The first failure ends the
reading: everything after it is faded, whatever the runtime recorded for it.
So one red card with a trail of faded ones behind it is the normal shape of a
broken call, and the red one is the only one worth opening.

**The two sides of the canvas become two columns.** Send steps sit on the left,
expect steps on the right, in the order they ran, so the shape of the
conversation is visible before you read a word of it.

Each card carries the step's **type** in colour (`INPUT`, `TEXT`,
`AGENT_TRANSFER`, `AGENT_SEND_BACK`), its **value**, its **step id**, its side
— **📥 expect** or **📤 send** — a **⏳ TTL** when the step has one, and on
the right its outcome and the time, with the offset from the start of the call
in brackets:

> 🔁 **AGENT_TRANSFER**  agent_transfer
> `ff56397c`  📥 expect    ✓   🕒 05:36:25 PM **(+121:43)**

On a failed card the runtime's own status word is printed beside the time, so
you can tell a *timeout* from a *mismatch* without opening anything.

### Clicking a leaf

**Click a leaf for full details** — the hint is on the screen. What opens is
the step's whole stored definition beside what actually happened, which is
where a disagreement between the two becomes obvious:

| Row | What it tells you |
|---|---|
| **Content** | what the step says — the value from the canvas |
| **Actual content** | what really arrived, **shown only when it differs** |
| **Match mode** | `equal`, `contain`, `regex` — the usual culprit |
| **Expected text** | what the step was matching on |
| **TTL**, **Variable**, **Leaf type**, **wa_type** | the step's own settings |
| **Status**, **Attempts** | the runtime's verdict, coloured by outcome |
| **On failure** | the action and its retry count, when it isn't *skip* |
| **message_id**, **Sent**, **Execution time** | for tracing one message end to end |
| **meta** | whatever else the runtime attached |

A code step shows its **source** in full at the bottom, so you can read the
Deno that ran without going back to the designer.

**Content against Actual content is the whole diagnosis.** When both are
there and they differ, the reply arrived and the match rejected it — look at
*Match mode* next, not at the bot.

## The events tab

**📡 Events**, beside the flow chart, carries a count in its tab — **21** for
the six-step call above. It is the raw timeline, each event with a timestamp
and the same `(+mm:ss)` offset, its raw `event_type` in monospace beside the
label, and its step id.

**Nine kinds of event, and the list is the call's whole vocabulary:**

| | Event | What it means |
|---|---|---|
| ▶️ | `step_started` | a step began |
| ✅ | `step_done` | it finished |
| ✉️ | `message_sent` | something went out — free text, or `[template] check_contact` |
| 📥 | `reply_received` | something came back — with `contact_id:` |
| ⏰ | `reply_timeout` | nothing came back in time |
| ⚠️ | `reply_mismatch` | something came back and did not match |
| 🔚 | `session_end_emoji_sent` | the closing marker went out |
| 🛑 | `call_failed` | the call stopped on a failure |
| 🏁 | `call_ended` | it finished |

**`reply_timeout` and `reply_mismatch` are the two to look for.** The flow
chart shows both as one red card; only here do you see which it was — nothing
arrived, or something arrived and was refused.

Any other field the runtime attached is printed after the line as `key: value`
chips. The transfer step is the richest of them:

> `code: NOT_HUMAN`   `action: continue`   `agent_kind: unknown`  
> `agent_name: Monica`

That is where the platform writes down what it decided about the thing on the
other end.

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
