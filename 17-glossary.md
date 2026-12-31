---
id: 17-glossary
title: Glossary of terms
label: Glossary
keywords:
  - bot (agent)
  - agent
  - glossary
  - terms
  - definitions
  - what does X mean
  - vocabulary
  - what is a scenario
  - what is a bot
  - what is a call
  - what is a phone
  - what is a schedule
  - what is a template
  - what does it mean
  - meaning
  - what is a pattern
  - regular expression
related:
  - 01-what-it-does
  - 06-components
  - 04-contacts
---
# 17. Glossary

One heading per term, so a definition can be linked to and quoted on its own.
Thirteen of the core terms carry their Hebrew name beside the English, because
the interface is translated and a reader may know a term only in Hebrew — the
English page and the Hebrew screen have to meet somewhere.

## Aborted

A call someone stopped by hand. Distinct from failed.

## Active

A phone whose WhatsApp session is connected and working.

## Agent kind

What is on the other end of a hand-off: **AI agent**, **human agent** or
unknown. Declared on the Agent transfer step, and separately per bot as its
**bot type**. The rest policy acts on *human* only.

## Agent transfer

The EXPECT step that recognises the bot handing the conversation to an agent
and catches the agent's name into `{{AgentName}}`.

## AI assistant

The chat behind the **AI** button. It answers from this guide, shows where things
are, and builds a scenario by asking questions
([Chapter 28](28-ai-assistant.md)).

## Balance

What you have been charged minus what you have paid. Charges accrue as you go;
you pay when you choose.

## Bot (agent)

A verified WhatsApp identity a phone can talk to. Verified through the
PING/PONG handshake. The API and the URLs still call this a `contact`.

## Bot (agent) language

The language the platform writes to a number in, taken from the number's dial
code, not from your interface language.

## Bot (agent) setting

Which bot (agent) a scenario talks to, set in scenario settings. Stored as
`bot_contact`.

## Bot profile

What a bot (agent) is for: its **role**, its **field of activity** and a
free-text note. Set in the bot's **Edit** dialog
([Chapter 04](04-contacts.md#what-the-bot-agent-is-for)). It describes the bot
being tested, not the test.

## Call

One run of one scenario against one bot (agent). A bot (agent) can only have one
running at a time.

## Canvas

The middle column of the designer, holding the conversation top to bottom.

## Capability

**The bot's role** — what it is expected to do. One of fifteen: Customer
Support, Technical Support, Sales, Lead Generation, Appointment Scheduling,
Information Retrieval, Order Management, Payments & Billing, Troubleshooting,
Onboarding, Personal Assistant, Task Execution, Human Escalation, Identity
Verification, Recommendation. Part of the bot profile, and several can be set
at once, because one bot often fills more than one role.

## Code card

A step that runs your own TypeScript, as one default async function taking
`payload: ScenarioPayload`. Exists in both EXPECT and SEND forms.

## Cooldown

The 24 hours a removed bot (agent) keeps its plan slot, so a small plan cannot
be cycled through many numbers.

## Designer

The full-screen scenario editor.

## Disconnected

A phone whose WhatsApp session has dropped. Nothing runs against it.

## Domain

**The bot's field of activity** — one of fifteen: Banking, Insurance, Finance,
Healthcare, E-Commerce, Retail, Telecommunications, Education, Government,
Travel & Tourism, Real Estate, Logistics, Technology, Legal, or General when
none of the others fits. Part of the bot profile, and each field carries a risk
level. The role says what the bot does; the field says what it does it
about.

## Draft

A saved but unpublished scenario. Editable, not runnable.

## End-of-call message

The last message a call sends before the 🏁 marker. Set in scenario settings;
"the end" when left alone, nothing but the 🏁 when cleared. Copied onto the
call when it starts, so editing the scenario never changes a call in flight.

## Events tab

The raw timestamped timeline of a call.

## EXPECT

What the bot **sends and then waits on**. The left/right column of the
designer.

## Expired / Timeout

A call that ran out of time waiting for a reply.

## Flow diagram

The visual record of a finished call, showing which steps ran and which failed.

## Grossman.bot

The company and brand. Makes ScenarioBot; may carry other products in future.

## Linked

A bot (agent) that completed the handshake and is usable.

## Mail address

The inbox every phone has, its number at `grossmanbot.download`. Mail sent
there can be read in the Mail tab and captured by a Receive mail card.

## Match mode

How strictly a reply must match: exact, contains, pattern, any.

## Mother tongue

The one language a country maps to. Decides the second language of the
platform's own messages to a number with that dial code.

## Opt-in message

The notice the platform sends with the first PING: who is testing, how to reply
STOP, and an unsubscribe link.

## Override

The wizard's answer when a partly-finished bot (agent) already exists for a
number.

## Parallel execution

Running one scenario against many phones at once. This is how load and
performance are measured
([Chapter 13](13-executions.md#this-is-how-you-test-performance)).

## Pattern

The regular expression a reply has to match, used by the **pattern** match
mode. You describe the condition in your own words — Hebrew, English, Russian
or Arabic — and the platform generates the regex for you
([Chapter 06](06-components.md#pattern-mode-writes-the-pattern-for-you)), with
a sample box to test it against real messages before you rely on it.

## Phone

A connected WhatsApp number. Owns its own bots (agents) and scenarios.

## PING / PONG

The two halves of the bot (agent) handshake: a message out, and picking the
reply that comes back.

## Placeholder

A `{{ }}` value in a text field, filled at run time. Shown as a yellow chip.

## Plan

What your account may have: how many phones, bots (agents) and schedules, and
whether the API and parallel executions are included.

## Playback

Reading a scenario as a chat window rather than a diagram. Doesn't send
anything.

## Published

A scenario cleared to run. Read-only until unpublished.

## Rest policy

A standing instruction that the bot must not talk to a **human agent** at
certain times: Shabbat and Yom Tov, or whole days of a weekly weekend. Set per
account and copied onto each new bot.

## Rest window

One stretch of rest with a start and an end — a Shabbat from candle lighting
to havdalah, a festival, or a ticked weekend day from 00:00 to 24:00.

## Risk level

How sensitive a field of activity is. It belongs to the field, not to the bot,
and shows as a coloured dot on the domain chip:

- **Critical** — Banking, Finance, Healthcare
- **Regulated** — Insurance, Government, Legal
- **Sensitive** — Telecommunications, Travel & Tourism, Real Estate
- **Normal** — E-Commerce, Retail, Education, Logistics, Technology, General

## Scenario

The conversation script: a WhatsApp conversation drawn as a flow — what the bot
sends, what it expects back, and what to do when the answer isn't what you
expected. You build it in the designer ([Chapter 05](05-scenarios.md)), then run
it on demand or on a schedule ([Chapter 09](09-schedules.md)). The same scenario
serves automation, load testing and monitoring.

## ScenarioBot

The product itself: designing, testing, automating and monitoring WhatsApp
conversational scenarios. Built by Grossman.bot.

## Schedule

A rule that fires a scenario at chosen times.

## SEND

What the reply side supplies. The other side column of the designer.

## Snapshot

The copy of a scenario stored with each call, so old reports never change when
you edit.

## Template

A WhatsApp-approved message format with numbered slots. Required outside the
24-hour window.

## Trigger

A scenario that fires on an incoming event rather than a timer.

## Unwanted

A number that asked to stop. Blocked for every customer on the platform,
enforced in the database, revocable only by support.

---

**Next:** [API Explorer](18-api-explorer.md)
