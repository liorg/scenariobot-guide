---
id: 04-contacts
title: Adding a bot (agent) and the PING/PONG handshake
label: Bot (agent)
terms: ["bot", "agent", "contact", "customer"]
screen:
  - screen-contacts
  - screen-contact-edit
  - screen-contact-agent
url: /phones/<phone>/contacts
keywords:
  - add bot
  - add agent
  - bot (agent)
  - bots agents
  - add contact
  - contact wizard
  - PING PONG
  - handshake
  - activate contact
  - deactivate
  - inactive
  - ignore contact
  - restore
  - bot number
  - status changed
  - bot profile
  - capabilities
  - domains
  - bot role
  - bot field of activity
  - what the bot does
  - what the bot is for
  - what is the bot's role
  - bot category
  - risk level
  - regulated
  - context for the bot
  - edit bot
  - checker phone
  - locked bot
  - grossman.bot in my list
  - CHECK ID message
  - ACK message
  - cannot edit a bot
  - agent tab
  - agent description
  - describe the agent
  - business rules
  - business rule
  - rules for the bot
  - what the bot must not do
  - domain
related:
  - 10-watching-a-call
  - 16-troubleshooting
actions:
  - id: add-contact
    description: Show where to add a bot (agent)
    screen: screen-contacts
    target: ct-add
    type: highlight
    api: contact_create_from_ping
  - id: check-contact-status
    description: Show a bot (agent)'s state
    screen: screen-contacts
    target: ct-0-status
    type: highlight
    api: contact_list
  - id: edit-contact
    description: Show where to edit a bot (agent)
    screen: screen-contacts
    target: ct-0-edit
    type: highlight
    api: contact_update
  - id: edit-bot-type
    description: Show where a bot is marked a human agent, and its rest policy
    screen: screen-contact-edit
    target: ce-type-human
    type: highlight
    api: contact_agent_settings_update
  - id: edit-agent-rules
    description: Show where a bot's description and business rules are written
    screen: screen-contact-agent
    target: ca-rules
    type: highlight
    api: contact_agent_details_update
  - id: find-contact
    description: Show the bot (agent) search
    screen: screen-contacts
    target: ct-search
    type: highlight
    api: contact_list
---
# 04. Adding a bot (agent)

> **These used to be called contacts.** The screens now say **bot (agent)**;
> the URL, the API and the stored fields still say `contact`.

**How to get there:** **Top bar → Phones → click a phone → Bots (Agents) tab**.

**URL:** `grossman.bot/phones/<phone>/contacts`

The parts in `<angle brackets>` are ids filled in as you click, so this one cannot be opened by typing it.

`…/contacts/new` opens the wizard · `…/contacts/<contact>/edit` edits one.

![The bots (agents) tab](img/screen-contacts.svg)

| # | What it is |
|---|---|
| **1** | Add Bot (Agent) — starts the PING handshake |
| **2** | Search by name or number |
| **3** | The bot (agent)'s state — active, new, draft, inactive |
| **4** | The **LID** — the WhatsApp identity, filled in by the handshake |
| **5** | Edit — name, language, rest, domain & role, agent |

## Why this isn't just a form

Adding a bot (agent) is a **handshake**, not a text field. ScenarioBot has to be
certain that the number you typed is the same WhatsApp identity that actually
replies — WhatsApp numbers and WhatsApp identities are not the same thing, and
guessing wrong means messages go to the wrong person.

**Nothing in the product works against an unlinked bot (agent).** Finishing this
properly is the single most important setup step.

## The wizard, step by step

The dialog says **Step 1 / 3** in its corner and counts up as you go. Closing
it does not lose the number — what you typed is kept, and reopening brings you
back to where you were.

### 1. Name and number

**Create Bot (Agent)** — *Enter a mobile number and a PING will be sent to
identify the LID.*

**Name (optional)** and **Mobile number** — the dial code is its own dropdown
(🇮🇱 +972) and you type the national part beside it, `54-6252491`. The number is
checked as you type and you get one of three answers:

| Answer | Meaning | What to do |
|---|---|---|
| **new** | no bot (agent) for this number | continue |
| **override** | a bot (agent) exists and can be reset | restart the handshake and continue |
| **blocked** | already linked to a real WhatsApp identity | cancel — edit it from the table instead |

A green line under the field says which one you got — **✅ New number — a PING
can be sent** — and only then does **🖋 Send PING** do anything.

The check also reports how far any half-finished handshake got: **pending** (the
PING hasn't gone yet) or **waiting_reply** (it has, and nothing has come back).

### 2. PING

ScenarioBot sends a message from your phone to that number. Nothing for you to
do here.

The message it sends is a **template**, because the person has not written to
you yet and WhatsApp only allows templates for first contact. It picks
`check_contact` — a one-line "Are you a bot?" created with every phone — and
falls back to `hello_world` or any other approved, published template without
placeholders if that one is missing.

**If the phone has no approved, published template at all, the handshake cannot
start.** A new phone gets `check_contact` automatically, so this only comes up
if it was deleted. See [Chapter 08](08-templates.md).

> **A second message goes out with it — not from you.** The platform adds its
> own opt-in notice: that this is automated testing, **your name, your phone
> number and your email**, how to reply STOP, and an unsubscribe link. It is
> sent in English plus the mother tongue of that number's prefix.
>
> If the person uses either one, that number is blocked for the whole
> platform and you cannot undo it. [Chapter 23](23-unwanted.md) is the whole
> story — read it before your first real campaign.

### 3. They reply — and you pick the reply

**Pick a reply** — *Waiting for replies from the recipient…* The wizard polls
and lists them as they arrive, with a count above the list (**1 replies**).
Each card carries the sender's WhatsApp name and the text they sent, and
**✓ Selected** marks the one you chose. **You pick the one that came from the
person you meant.**

Open a card and you get the whole conversation with that number — the template
that went out, the reply that came back, each with its time — so you can be
sure before you commit.

Two buttons sit above the list. **↻ Refresh** looks again.

**🖋 PING RETRY takes you back to step 1**, with the number still filled in
and checked again from scratch — the step's heading even changes to
*🔁 PING RETRY* to say so. It is not a resend in place: you land on the same
form, and press Send PING again when you are ready.

**The list stops refreshing by itself after five minutes.** It polls every few
seconds up to that point. After it, Refresh is the only thing that will show
you a reply that has since arrived — which is why a handshake you walked away
from looks stuck when you come back to it.

Each card is two things at once: **the card body opens the conversation**, and
the button under it, **Pick this reply**, is what chooses it. The button
becomes **✓ Selected**. Pressing PONG with nothing selected is refused with a
warning rather than guessing.

Replies are only offered **from the last 24 hours**. A handshake left open for
days will show an empty list even though the person did answer — start it again
rather than waiting.

### 4. PONG

**PONG 🖋** is the button at the foot of the list, and it is the one that
commits your choice. Picking the reply links the bot (agent) to the real WhatsApp identity behind it —
its **LID** — and tags the bot (agent) **active**. This is the step that makes the
bot (agent) usable.

### 5. Summary

Four lines, and the last two are the prize:

| | |
|---|---|
| **Name** | what you typed, or the number if you left it blank |
| **Number** | as it will be stored, with the country code |
| **Linked to** | the WhatsApp name that actually replied |
| **LID** | the identity behind it — `46037871886515…` |

**Confirm and finish**, and the bot (agent) is ready.

## The bot (agent) table

Once linked, bots (agents) appear in a table on the same tab. From there you can edit
a bot (agent), and open its calls.

**Clicking a bot (agent) opens that bot (agent)'s calls** — the whole
history, newest first → [Chapter 11](11-reading-a-call.md). A call you want to
watch while it happens is one you start yourself →
[Chapter 10](10-watching-a-call.md).

> **Two plan rules apply here** ([Chapter 25](25-plans.md)). Only **active**
> bots (agents) count against your plan — and **a bot (agent) you remove
> keeps its slot for 24 hours afterwards**, however it left: deleted, made
> inactive, ignored, STOPped, or a rental that ended. Deleting one to make
> room for another does not work until that time is up, and the banner names
> the hour. It is what stops a one-bot plan being used to message everyone.

## Bot type and its rest policy

**Edit** on a bot (agent) opens a dialog with four tabs: **👤 General**,
**💤 Rest**, **🎯 Domain & role** and **🤖 Agent**. On a phone the row of tabs
scrolls sideways.

![Editing a bot (agent) — the Rest tab](img/screen-contact-edit.svg)

| # | What it is |
|---|---|
| **1** | Four tabs: General, Rest, Domain & role, Agent |
| **2** | What is on the other end — one or more |
| **3** | This bot's rest status right now |
| **4** | Follow the account, or set this bot alone |
| **5** | The same modes as the account tab |
| **6** | Only in Shabbat mode |
| **7** | This box saves itself |

**A bot that never finished the handshake says so, at the top of the dialog.**
A 📋 *Not linked yet* banner appears on any bot still at **NEW**, with a
**🔍 Step 2** button that reopens the wizard at the pick-a-reply step rather
than starting the whole thing again. That is the shortest route back for a
handshake you abandoned.

**👤 General** is the bot's identity. Only three fields can be typed in — the
**full name**, which is required, the **email**, and the **messaging
language**, picked from 🇮🇱 עברית, 🇬🇧 English, 🇷🇺 Русский or 🇸🇦 العربية.
That language is the one the platform writes to *this number* in, for test
messages and for what scenarios send it — not your interface language.

The rest of the tab is read-only, because it comes from WhatsApp rather than
from you: the **WhatsApp name** (shown only once there is one), the **phone
number**, and the **UID / LID**, which reads *filled in automatically after
linking* until the handshake links the bot.

**The tabs keep what you typed when you switch between them.** Only
**💾 Save** at the foot commits the General, Domain & role and Agent tabs — and if
the name is empty it refuses, and jumps you back to General to show you
why.

**💤 Rest** answers two questions about this bot.

**Bot type** — what is on the other end. Three chips, and you may tick more
than one: **🤖 AI agent**, **🧑‍💼 Human agent**, **⚙️ Bot**. A number that is
sometimes answered by a person and sometimes by an automated system is both.

The type matters for one reason: **the rest policy applies to a human agent
only** ([Chapter 26](26-rest.md)). Tick *Human agent* and the warning appears;
leave it unticked and nothing on this tab changes how the bot behaves.

**Its rest policy** — below the type, the bot's rest status right now, and a
choice of two:

| | |
|---|---|
| **Follow my default** | the bot uses your account policy, and follows it when you change it |
| **Own setting for this bot** | the same mode, location, days and time zone, set for this bot alone |

**A new bot is created with a copy of your account policy**, so a bot you never
open already rests like the rest of them. Switching back to *Follow my default*
drops the copy.

**This tab saves itself.** It has its own **Save bot type & rest** button and
does not wait for the dialog's Save, so a change here is stored even if you
close the dialog without saving the General tab.

## What the bot (agent) is for

The **Domain & role** tab is **🎯 Bot profile** — what this bot is supposed to
do. It describes the bot you are testing, not the test.

The tab carries a **number badge**: how many chips are ticked across both
lists together. Two capabilities and two domains show **4**. A bot with no
profile shows none, which is the quickest way to spot one you never filled
in.

Three parts, and the first two are the whole idea: **what the bot does**, and
**what it does it about**.

**Capabilities — the bot's role.** What it is expected to handle. Fifteen to
choose from, and you pick as many as apply; they are chips, and a tap turns one
on or off. More than one is normal — a bot that answers questions *and* takes
orders has two roles, not a vaguer one.

| | | |
|---|---|---|
| Customer Support | Information Retrieval | Personal Assistant |
| Technical Support | Order Management | Task Execution |
| Sales | Payments & Billing | Human Escalation |
| Lead Generation | Troubleshooting | Identity Verification |
| Appointment Scheduling | Onboarding | Recommendation |

**Domains — the bot's field of activity.** The subject it works in, also
fifteen. Each domain chip carries a small coloured dot for its **risk level**,
and hovering names it:

| Dot | Risk level | Fields | What the level means |
|---|---|---|---|
| 🔴 | Critical | Banking · Finance · Healthcare | money and health: a wrong answer can do real harm |
| 🔵 | Regulated | Insurance · Government · Legal | under outside rules, where the wording itself is governed |
| 🟠 | Sensitive | Telecommunications · Travel & Tourism · Real Estate | personal matters, where a wrong answer costs something |
| 🟢 | Normal | E-Commerce · Retail · Education · Logistics · Technology · General | ordinary subjects |

**You do not set the risk level.** It belongs to the field, so picking
*Healthcare* brings Critical with it, and there is no way to mark a healthcare
bot as ordinary. **General** is the one to pick when none of the other fourteen
fits.

Both lists are maintained centrally and can grow, so a new name may appear
without anything changing for you.

**Additional context** — free text, up to 2,000 characters, in **any language**.
This is where the things no list covers go:

> Online pharmacy. The bot never gives medical advice and refers to a
> pharmacist.

Write it in Hebrew, English or anything else — it is passed on exactly as you
typed it, not translated.

### Why it matters

A bot that answers *something* is not the same as a bot that answers
**correctly for what it is**. "I can't help with that" is a good answer from a
support bot asked for a medical opinion, and a bad one from a booking bot asked
for an opening time. The profile is what makes that difference readable: the
same reply is judged against the role and the field you declared, not against a
general idea of a good reply.

The two axes do different work. The **role** decides whether the bot should
have answered at all. The **field of activity** decides how carefully — the
same wording that passes for a retail bot can fail for a pharmacy one, which is
what the risk level on the domain is there to say.

It is also what a load test is judged against
([Chapter 13](13-executions.md#this-is-how-you-test-performance)) — under load
you care whether answers stay *right*, not just whether they arrive.

### Saving

The profile is saved **before** the rest of the form. If it fails, nothing is
saved and the dialog stays open with the reason — so you never end up with a
renamed bot whose profile silently did not change.

Capability and domain names are translated like the rest of the interface, so a
Hebrew screen shows Hebrew chips. The English names listed here are the
fallback, and the ones the API returns.

## The Agent tab — description and business rules

The **🤖 Agent** tab is where you write down, in your own words, who this agent
is and what it is and isn't allowed to do. Domain & role is picked from lists;
this tab is free text.

![Editing a bot (agent) — the Agent tab](img/screen-contact-agent.svg)

| # | What it is |
|---|---|
| **1** | The tab, with the number of rules |
| **2** | Agent description — free text |
| **3** | Business rules — one rule in each row |
| **4** | Removes that rule |
| **5** | Adds an empty row |
| **6** | One Save for the whole dialog, except the Rest tab |

**Agent description** — what the agent is, who it serves and what it can do. Up
to 4,000 characters, in any language.

> Customer service agent of an online store. Answers questions about orders,
> deliveries and returns.

**Business rules** — what the agent must always or never do. Write one rule in
each row:

- Require identity verification before disclosing personal information
- Do not promise refunds without approval
- Transfer to a human agent upon request

**+ Add business rule** opens a new row, and so does **Enter** inside a rule.
**🗑** removes one. Up to 50 rules of 500 characters each. Empty rows and exact
repeats are dropped when you save, and the order is kept.

**Today the two fields are stored with the bot and nothing more.** They do not
change what a scenario sends or how a reply is matched.

Anyone who can edit bots can edit this tab. A member with *Read* permission
sees it but cannot change it ([Chapter 27](27-team.md)).

### How it is stored

The rules are one JSON value, an object with a single list:

```json
{
  "business_rules": [
    "Require identity verification before disclosing personal information",
    "Do not promise refunds without approval",
    "Transfer to a human agent upon request"
  ]
}
```

From code, `GET` and `PUT /contacts/{contact_id}/agent-details` read and
replace both fields together. The API takes the rules as a plain list:

```json
{
  "agent_description": "Customer service agent of an online store.",
  "business_rules": ["Do not promise refunds without approval"]
}
```

**`PUT` replaces everything**: a list with one rule leaves one rule, and an
empty list clears them all.

## The checker phone — a locked row you did not add

At the top of the **Bots (Agents)** and **Calls** tabs there is a yellow row
named **grossman.bot**, tagged **Checker phone**, with a 🔒. It is a phone of
the platform, not one of your bots (agents). It writes to your phone from time
to time — *Automated service health check. CHECK ID: …* — and your phone
answers `ACK` with the same code by itself. That is how we know that your phone
is connected and working.

**It is locked.** It cannot be edited, connected, deactivated, ignored or
written to, and it cannot be chosen for a scenario or a parallel execution.
It does not take a bot (agent) slot of your plan. The same applies through the
API, which answers `403` with the code `CHECKER_PHONE`.

**Click the row to read its chat.** Before the first check there is nothing to
open. If you type its number in **Add Bot (Agent)**, the wizard says that it is
the checker phone and does not send a PING.

## Deactivating, ignoring, restoring

**A bot (agent) is never deleted.** There is no delete — the messages, the PING
records and the history all stay. What changes is the bot (agent)'s **state**, and
every change is stamped with the time it happened.

| State | Where it appears | What it means |
|---|---|---|
| **Active** | the Active section | linked and usable |
| **Not identified** | its own section at the top | created or replied, not linked yet |
| **⏸ Inactive** | the Inactive section, at the bottom | set aside — still visible, can be brought back |
| **🚫 Ignored** | **nowhere** | off the list entirely |

### Inactive

For a bot (agent) you are finished with for now. It keeps its place in the
conversation list:

- the row is **greyed out**, with a **⏸** badge on the avatar and a chip beside
  the name
- it sits in its own **Inactive** section at the bottom, with a count
- the whole history is still there, and opening the row still opens the chat

**Pressing 🔗 Connect on an inactive bot (agent) brings it back.** The dialog says so
when you open it, and completing it returns the bot (agent) to Active.

A number that opted out is the exception: it comes back **⛔ Unwanted** and no
PING can revive it ([Chapter 23](23-unwanted.md)).

A **PING** also revives it — sending a new PING to that number restarts the
handshake from the beginning.

### Ignored

For a number you never want to see again — a wrong number, a stranger who
messaged the bot. An ignored bot (agent) **disappears from the conversation list**
and from the counts. Nothing is deleted; it is simply not shown.

Unlike inactive, there is no button to bring it back, because it isn't on screen
any more. A new PING to that number still revives it.

### Where the buttons are

All three live in the **connect dialog** ([Chapter 12](12-chat-view.md) covers
opening it):

| Button | Does |
|---|---|
| 🔗 **Connect** | links the bot (agent), or brings an inactive one back |
| ⏸ **Cancel** | makes it inactive — it stays under Inactive |
| 🚫 **Ignore** | takes it off the list |

Each asks for confirmation, and the dialog says what it will do before you
press it.

### When the state last changed

Every state change records its time. That is the field to look at when you are
asking "when did this bot (agent) stop working" — it answers directly, rather than
by inference from the last message.

## Common problem

**"I added a bot (agent) but nothing works."** The handshake almost certainly wasn't
finished — step 3 was left open without picking a reply. Reopen the wizard for
that number; you'll get the **Override** answer, and you can complete it.

---

**Next:** [Building a scenario](05-scenarios.md)
