---
id: 12-chat-view
title: The chat view — talking to a bot (agent) by hand
label: Chat
terms: ["chat", "conversation", "inbox"]
screen:
  - screen-calls-list
  - screen-chat-view
url: /phones/<phone>/calls
keywords:
  - bot (agent)
  - agent chat
  - chat
  - conversation
  - manual message
  - send a message
  - 24 hour window
  - unread
  - inbox
  - conversation list
  - free text
related:
  - 08-templates
  - 04-contacts
actions:
  - id: connect-unsynced-contact
    description: Show where to connect an unidentified chat
    screen: screen-calls-list
    target: cl-unsynced-0-connect
    type: highlight
    api: contact_connect
  - id: check-24h-window
    description: Show whether the 24-hour window is open
    screen: screen-chat-view
    target: chat-window-banner
    type: highlight
    api: contact_conversation_retrieve
  - id: send-template-message
    description: Show where to send a template
    screen: screen-chat-view
    target: chat-template-btn
    type: highlight
  - id: send-free-text
    description: Show where to send free text
    screen: screen-chat-view
    target: chat-send-btn
    type: highlight
    api: phone_send_text
---
# 12. The chat view

**How to get there:** **Top bar → Phones → a phone → 📞 Calls tab**, then click
a bot (agent).

**URL:** `grossman.bot/phones/<phone>/calls/<contact>`

The parts in `<angle brackets>` are ids filled in as you click, so this one cannot be opened by typing it.

`…/contacts/<contact>/chat` opens the same conversation from the Bots (Agents) tab.

## What it is

The plain WhatsApp conversation with a bot (agent) — the same thing you'd see on
the handset.

- full conversation history, scrolling back as you go
- updates on its own as new messages arrive
- **you can type and send a message yourself**
- **you can send an approved template**

## The chat screen

![The chat view](img/screen-chat-view.svg)

| # | Component | What it is |
|---|---|---|
| **1** | Bot (Agent) header | who you're talking to, their number, and how many messages are loaded |
| **2** | Window banner | whether the 24-hour window is **open**, **closed**, or never opened — the single most important thing on this screen |
| **3** | Their messages | incoming, on the left |
| **4** | Your messages | outgoing, on the right |
| **5** | Template button | send an approved template — the only thing that works when the window is closed |
| **6** | Send | free text, which needs the window open |

## The conversation list

![The conversation list](img/screen-calls-list.svg)

| # | What it is |
|---|---|
| **1** | Not identified yet — a ~ before the name, dashed ring |
| **2** | Active — the handshake finished |
| **3** | Inactive — set aside, still listed |
| **4** | Connect — links a bot (agent), or brings an inactive one back |
| **5** | Unwanted — this number asked to stop. No Connect, no sending, ever ([Chapter 23](23-unwanted.md)) |


The 📞 Calls tab groups bots (agents) into three sections, each with a count:

| Section | Who's in it |
|---|---|
| **Chats** | the working list — **active and not-yet-identified bots together** |
| **⏸ Inactive** | set aside |
| **⛔ Unwanted** | numbers that asked to stop ([Chapter 23](23-unwanted.md)) |

Above the three sections is the locked **Checker phone** row, which only shows automatic
checks ([Chapter 04](04-contacts.md#the-checker-phone--a-locked-row-you-did-not-add)).

**Active and unidentified share one list on purpose**, ordered by the most
recent message, exactly as WhatsApp orders a chat list. What you are looking
for is the conversation, and whether its bot finished the handshake is a
property of the row rather than a reason to look somewhere else.

**A section only exists when it has something in it**, and the counts along the
top say which: *3 active · 1 not identified · 2 inactive*.

**Ignored bots (agents) are in none of them** — they are off the list by design
([Chapter 04](04-contacts.md#ignored)).

You tell the states apart by the row itself:

| Row | How it looks |
|---|---|
| **Active** | solid avatar in the phone's colour |
| **Not identified** | **dashed** amber avatar, name in italics with a `~` in front |
| **⏸ Inactive** | **dotted** grey avatar, faded row, ⏸ badge on the avatar and a chip by the name |
| **⛔ Unwanted** | red avatar, faded row, ⛔ badge and chip |

The `~` means *not synced yet*: the name came from WhatsApp or from the number,
and the bot (agent) has not been linked.

### The 🔗 Connect button

It appears on a row in two cases, and opens the same dialog in both:

| On a row that is | Pressing 🔗 |
|---|---|
| not identified | links it |
| inactive | brings it back to Active |

**It is never on an unwanted row**, in either section — there is nothing to
press, which is the point.

That dialog is also where **⏸ Cancel** (make inactive) and **🚫 Ignore** live. It
has its own address — `…/calls/<contact>/connect` — so it survives a refresh.

It asks for the name, number, language and email, and shows the WhatsApp name
and the LID read-only. One option worth knowing: **"move the messages to the
existing bot (agent)"** — if that number already belongs to another bot (agent),
connecting merges into it, and the checkbox decides whether this conversation's
messages come along.

If the number is already linked to a different WhatsApp identity you get a
conflict warning with a **Connect anyway** button. Read it before using it: the
number and the identity disagreeing usually means you are linking the wrong row.

## The 24-hour window

This is the thing to understand before sending anything by hand.

WhatsApp lets a business send **free-form text only within 24 hours** of the
person's last incoming message. Outside that window, only an approved template
gets through.

The coloured strip under the bot (agent)'s name tells you where you stand.
**A red ⛔ strip is not about the window at all** — that number asked to stop,
and nothing can be sent to it ever again ([Chapter 23](23-unwanted.md)).
Otherwise:

| Strip | Means | What you can send |
|---|---|---|
| 🟢 **green** — "chat window open" | they messaged you recently; it counts down the time left | anything — free text or a template |
| 🔒 **red** — "the 24-hour window closed" | more than 24 hours since their last message | **template only** |
| 📭 **amber** — "no incoming message yet" | they have never written to you | **template only** — a template is what opens the conversation |

The countdown is measured from **their** most recent message, not yours.
Replying to them does not extend it; only a new message from them does.

### The strip does not stop you

You can still press send on free text while the window is closed. **It is a
warning, not a lock.**

What happens next depends on how the phone is connected:

- On a **Cloud API** phone, WhatsApp rejects it and the error appears above the
  input box.
- On a **Baileys** phone there is no such restriction, and it goes through.

The strip shows the WhatsApp rule in both cases, so what you read is the same
wherever the phone runs.

## Sending a template

The **📋 button** beside the send arrow is always available. When the window is
closed its outline turns green — a quiet hint that it is now the way through.

Pressing it opens the picker:

1. **Choose a template.** The list holds only templates that are **approved and
   published** for this phone. Search by name. Each row shows a preview.
2. **Fill the parameters.** One field per `{{1}}`, `{{2}}`, grouped by part
   (header, then body). They come **pre-filled with the template's own
   examples**, so you can send a test with no typing at all.
3. **Check the preview.** The green box shows the finished message with your
   values substituted.
4. **Send.**

Every parameter must have a value — the send button stays disabled and a
warning appears until they all do.

If the phone has no approved, published template, the picker says so and points
you at the Templates tab ([Chapter 08](08-templates.md)).

### Simulating a button press

If the template has quick-reply buttons, the picker shows them, and below them
a **"simulate a reply after sending"** row.

Pick one and, about a second after the template goes out, the system sends that
button's label back **as if the bot (agent) had tapped it**. The scenario waiting on
that reply then carries on.

**This is for testing.** It puts a message into a real conversation with a real
person, so it is a way to walk a scenario through its next step without waiting
for someone to answer — not something to use on a live customer.

Leave it on **"none"** for an ordinary send.

## Reading the conversation

**Message types** render the way they arrive: text, images, voice notes,
button messages, and menus. Tapping a button or a menu row in the chat **sends
that choice as a message** — useful for driving a scenario forward by hand.

**Ticks and timing.** A message sent today shows the time; older ones show the
date. Day separators divide the history.

**The three dots** appear after you send, while the system waits for a reply.
They disappear on their own after ten seconds or when something arrives.

**Scrolling back.** Older messages load as you scroll up, thirty at a time, and
your position is kept. The counter in the header shows how many are loaded — a
`+` means there are more above.

## How it differs from scenario calls

This is the **human conversation**. Scenario calls are a separate view
([Chapter 11](11-reading-a-call.md)), even though both involve the same phone
and the same bot (agent).

Messages a scenario sent do appear here — they were real WhatsApp messages. But
this screen shows them as chat, with no step structure, no statuses and no
diagram.

## When to use it

- checking what a person actually said, in context
- answering someone by hand when a scenario isn't the right tool
- **reopening a conversation that has gone quiet**, with a template
- pushing a stuck scenario along by tapping a button or simulating a reply
- reading the history before picking a reply during the bot (agent) handshake
  ([Chapter 04](04-contacts.md))

---

**Next:** [Parallel executions](13-executions.md)
