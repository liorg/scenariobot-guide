---
id: 06-components
title: Scenario components — EXPECT, SEND and code steps
label: Scenario steps
terms: ["step", "component", "menu", "button", "variable", "pattern", "regex", "expect", "reply", "match"]
url: /phones/scenarios/<phone>/<scenario>/design
keywords:
  - EXPECT
  - SEND
  - sms step
  - expected sms
  - send sms value
  - sms code
  - card expect
  - card sender
  - step
  - component
  - pattern
  - pattern mode
  - regex
  - regular expression
  - generate a pattern
  - write a regex
  - match a reply
  - starts with
  - five digits
  - six digits
  - condition
  - custom code
  - Deno
  - fetch
  - parameters
  - placeholders
  - retry
  - arrow
  - arrows
  - pause
  - wait between steps
  - skip
  - stop
  - timing
  - wrong reply
  - menu
  - buttons
  - choices
  - add a step
  - step order
  - branching
  - save the answer
  - variable
  - matching pattern
  - multiple choice answers
  - connect steps
  - back to the menu
  - pairs
  - matching step
  - suggested next step
  - dashed box
  - json
  - json structure
  - json of a component
  - generate json
  - canvas json
  - step fields
  - opening message
  - welcome message
related:
  - 05-scenarios
  - 10-watching-a-call
actions:
  - id: find-expect-steps
    description: Show the EXPECT step types
    screen: screen-designer
    target: panel-expect
    type: highlight
  - id: find-send-steps
    description: Show the SEND step types
    screen: screen-designer
    target: panel-send
    type: highlight
  - id: read-scenario-canvas
    description: Show the conversation canvas
    screen: screen-designer
    target: panel-canvas
    type: highlight
---
# 06. Scenario components

**How to get there:** **Top bar → Phones → Scenarios → 🧩 Design** on a
scenario. The components are the two side columns of the designer.

**URL:** `grossman.bot/phones/scenarios/<phone>/<scenario>/design`

The parts in `<angle brackets>` are ids filled in as you click, so this one cannot be opened by typing it.

## EXPECT and SEND — which is which

This is the thing people get backwards, so it's worth stating plainly:

- **EXPECT** = what the **bot sends**, and then waits on. An EXPECT step
  describes a message the bot puts out *and* the reply shape it will accept
  back.
- **SEND** = what the **other side supplies** — the reply.

A conversation alternates EXPECT → SEND → EXPECT → SEND. **Two EXPECT steps in a
row means the bot sends twice and only waits once.**

## EXPECT steps

| Step | What it does | Its settings |
|---|---|---|
| **💬 Text** | sends free text, waits for a text reply | the message, match mode |
| **📋 Menu** | sends a WhatsApp list, waits for a selection | the message, the list items, match mode |
| **🔘 Buttons** | sends up to 3 buttons, waits for a tap | header, the buttons, match mode |
| **🎴 Code card** (*Card Expect* in the palette) | runs your own code against the reply | the code, sample input, failure action, timeout |
| **📩 Expected SMS** | waits for a text message to the phone's SIM and captures a value from it | senders, what to capture |
| **📧 Receive mail** | waits for an email to the phone's address and captures a value from it | senders, subject, what to capture, timeout |
| **🧑‍💼 Agent transfer** | recognises the bot handing the conversation to an agent, and catches the agent's name | who takes over, how to recognise it |

## Receive mail

**Every phone has an email address** — its number at `grossmanbot.download` —
and this card waits for a mail to arrive there and pulls a value out of it.
It is how a scenario gets a verification code that is sent by email rather
than by WhatsApp.

Narrow it with **who sends** (`noreply@bank.co.il`, or `@bank.co.il` for the
whole domain) and **which subject** — each can be *is*, *contains*, *starts
with* or *ends with*, and both ignore upper and lower case. Leave them empty
and any mail counts.

**What to capture** is one of `6 digits`, `4 digits`, `3+3 digits`, `Link`,
`Format` — `Your code is <?>` — or a regex. The subject and the body are both
searched. Only one value comes out: one `<?>`, or the regex's group 1, with
any further groups landing in `MailParam01` onwards.

The card has a **Test** box. Paste a real mail into it and it says whether
the value would be captured, and if not, which part failed.

Two things that are easy to get wrong: **the wait is counted from the last
message the scenario sent**, not from when the card is reached; and a mail
that arrives up to **ten minutes early still counts**, because services often
send the code before the scenario gets that far.

[Chapter 24](24-mail.md) covers the address, the Mail tab and what the
statuses mean.

## Expected SMS and Send SMS value

The SMS pair works exactly like the mail pair, against **text messages to the
phone's SIM instead of email**. They are only useful on a **rented** phone,
because that is the only kind with a SIM the platform can read
([Chapter 21](21-sms.md)).

**📩 Expected SMS** waits for a message and pulls a value out of it.

- **Senders** — *Any sender*, or a list you add to (`Google`, `972501234567`).
- **Capture** — **Format**, where you write the message and mark the value, or
  a **regex** with a capture group, or one of the ready ones: *4 digits*,
  *6 digits*, *3-3 digits*. **Match case** is off unless you turn it on.
- **Only one captured value**, and it becomes the step's output. In Format
  mode, *Anything* marks a part that varies and is kept as `SmsParam01`,
  `SmsParam02` and so on.
- **Test against an SMS** — paste a real sender and text, and the card says
  whether the sender matched and whether a value was found.

**🔢 Send SMS value** is the SEND card that follows, and it defaults to the
value the last SMS card captured.

## Match mode

On **Text** (Menu and Buttons show it too, but see below):

| Mode | Matches when |
|---|---|
| **exact** | the reply is exactly this — upper/lower case and spaces at the ends are ignored |
| **contains** | the reply contains this somewhere |
| **pattern** | the reply matches this pattern (regular expression) |
| **any** | anything counts as a reply |

**`exact` is the most common cause of "they answered but the step still
failed".** Case and spaces at the ends are forgiven, but an extra word or a
different punctuation mark fails
it. `contains` is usually what was meant.

**On Menu and Buttons the step checks the kind of message, not its content.** A
list counts for a Menu step and buttons for a Buttons step, whatever items they
hold — so a different menu arriving still passes. To check what the reply
actually says, use a **Text** step with a match mode, or a code card.

## Pattern mode writes the pattern for you

Choosing **pattern** replaces the message box with an AI field — the **AI** icon
beside its title says so. Describe the
condition in your own words — Hebrew, English, Russian or Arabic — and press
**Generate regex**:

> *an answer that starts with yes or confirm, in any capitalisation*

**The pattern is a regular expression** — a regex. Describe it in whatever
words come to you, in any of those languages. Three descriptions people
actually type, and the shape of the regex each one produces:

- *מתחיל ב"קוד", רווח ו־5 ספרות* — starts with `קוד`, a space and five digits
  → `^קוד\s+\d{5}$`, so `קוד 12345` matches and `קוד 1234` does not.
- *a six-digit number anywhere in the message* → `\d{6}`.
- *yes or no and nothing else* → `^(yes|no)$`.

The regex is generated rather than looked up, so the exact text varies between
runs. **Read what came back and test it** before you rely on it — the sample
box below is there for exactly that.

You get back a working pattern, which you can edit by hand afterwards if you
want. **Ctrl/Cmd + Enter** generates without reaching for the button. Three small
shapes move on the button while it works.

**When the AI is off** the icon is grey and the description box is gone; the regex
field and the sample test stay, so you can write the pattern by hand.

**Test it before you rely on it.** Below the pattern there's a box for sample
messages, one per line. Each gets a ✅ or ❌ as you type — no need to run the
scenario to find out.

The **+ name** and **+ answer** buttons insert a placeholder into your
description, so you can ask for things like *a reply containing
`"{{payload.target_contact.name}}"`*. A pattern that uses one shows which
placeholders it depends on underneath.

The **📋** button copies the pattern, which is useful when you want the same
condition on another step.

Two things worth knowing:

- **Generation is instant the second time.** An identical description comes
  back from cache, marked as such.
- **A sample test is a shape test.** Placeholders are treated as "any word"
  while testing, because their real values only exist while a call is running.
  A ✅ means the pattern fits that kind of message, not that this exact text
  will match at run time.

## Agent transfer and Reply to agent

Many bots do not answer everything themselves — at some point they say *"I'm
transferring you to Danny"* and a person, or another bot, takes over. These two
cards are how a scenario notices that and carries on talking.

**🧑‍💼 Agent transfer** is an EXPECT card. It watches for the hand-off message and
pulls the agent's name out of it, into `{{AgentName}}`.

**Who takes over** is the part that matters, and you declare it yourself:
**🤖 AI agent**, **🧑‍💼 Human agent** or **❔ Unknown**. Choosing *Human agent*
raises a warning on the card, because the rest policy applies to that case
only: during Shabbat, a holiday or the weekend of that bot's zone, the call
ends at this step instead of carrying on
([Chapter 26](26-rest.md#what-happens-to-a-call-during-rest)). The card also
tells you which policy you currently have, or that you have none yet.

**Recognise the transfer** — three ways, and the editor has a Test box for all
of them:

| Mode | You write | The name comes from |
|---|---|---|
| **Template** | the message with `<?>` where the name goes and `<_>` for parts that change | the `<?>` |
| **Regex** | your own pattern | the group named `name`, else group 1 |
| **Any message** | nothing | nowhere — the next message counts as the transfer, with no name |

**Dropped on the canvas it already works.** A new Agent transfer card starts on
*Any message* with *Unknown* as who takes over, which is a valid card — so it
passes publishing before you have written anything in it. That also means a
card you forgot to fill in silently treats the very next message as the
hand-off.

So *`Transferring you to agent <?>`* catches **Danny** out of "Transferring you
to agent Danny". Only **one `<?>`** is allowed; clicking the button a second
time moves it rather than adding another. Leave it out entirely and the
transfer is still recognised — the name just stays empty. Matching ignores
upper and lower case.

**↩️ Reply to agent** is the SEND card that goes with it, and it is an ordinary
message with the caught value in it. It starts as `{{AgentName}}`, and the
buttons above the box insert `{{AgentName}}`, `{{AgentKind}}` and
`{{payload.lastMessage.Value}}`.

## Per-step timeout

**Every EXPECT step can have its own wait**, set from the **⏳ button** beside
the card. Left alone it inherits the scenario's interval; set, it replaces the
interval for that step and the badge shows the value (`45s`, `2m`, `2m30s`).

The **code card** additionally has its timeout in the card itself, with quick
presets.

Use it where one answer genuinely takes longer than the rest — a reply that
needs someone to go and look something up — rather than raising the interval
for the whole scenario.

## SEND steps

| Step | What it does | Its settings |
|---|---|---|
| **👆 Button select** | supplies a button tap | button id, display text |
| **☑️ Menu select** | supplies a list-row selection | row id, display text |
| **✏️ Input** | supplies free text, or a template | the text, or a template + its values |
| **🃏 Code card** (*Card Sender* in the palette) | generates the reply with your own code | the code, failure action |
| **🔢 Send SMS value** | sends on the value the SMS card captured | the value, by default the last capture |
| **✉️ Send mail code** | sends on the value the mail card captured | the value, by default the last capture |
| **↩️ Reply to agent** | writes back to the agent the bot just transferred to | the message, with `{{AgentName}}` |

**Button select and menu select carry both an id and a text** because WhatsApp
actually receives the text, while the scenario matches on the id.

### Input has two modes

- **Text** — free text, with `{{ }}` placeholders (below).
- **Template** — a pre-approved WhatsApp template, chosen from the ones
  published for this phone, with each slot filled in and a live preview.

Switching from template back to text clears the template selection, so pick your
mode before filling values in. Templates are the only way to open a conversation
outside WhatsApp's 24-hour window → [Chapter 08](08-templates.md).

## Steps that come in pairs

Most EXPECT steps have one SEND step that answers them:

| EXPECT | The SEND step that goes with it |
|---|---|
| 📋 Menu | ☑️ Menu select |
| 🔘 Buttons | 👆 Button select |
| 🎴 Card Expect | 🃏 Card Sender |
| 📩 Expected SMS | 🔢 Send SMS value |
| 📧 Receive mail | ✉️ Send mail code |
| 🧑‍💼 Agent transfer | ↩️ Reply to agent |
| 💬 Text | ✏️ Input — optional, not every message needs an answer |

**The designer offers the partner for you.** Add an EXPECT step and a dashed
box appears under it — **Suggested next step** — with the matching SEND step.
Click it and the step is added right after, ready to fill in. The values are
not copied: a Menu select still needs the id and the text of the item it picks.

It is only an offer:

- It appears under the **last EXPECT step you added**, and not on a scenario
  you just opened.
- **✕** closes it. It also goes away when you add another step, or when a SEND
  step already follows.
- It is never saved, and it does not affect validation, publishing or the call.
- A published scenario, or a member with *Read* permission, does not see it.

## The arrows between steps

The arrow joining two steps is not just a line. **Click it to decide what
happens in the gap.**

![What an arrow between two steps can do](img/canvas-arrows.svg)

| Set it to | What it does |
|---|---|
| *(nothing)* | wait the scenario's interval, then carry on |
| **a time** | **before an EXPECT it is that step's timeout**; anywhere else it is a fixed pause |
| **skip n** | **jump forward n steps** — it is not a wait |
| **wait until** | let the next EXPECT ignore up to *maxSkips* replies that don't match, instead of failing on the first |
| **stop** | the flow ends here |

**A time on an arrow means two different things.** Put it before an EXPECT and
it is how long that step will wait before giving up. Put it anywhere else and
it is a pause. Same control, same dialog — the step after it decides which.

**Skip n jumps over steps; it does not pause.** The name reads like a wait and
it is not one: the flow lands n cards further down and the ones in between
never run. The one place it behaves like a wait is **the time estimate**,
which counts it as n × the interval — so a scenario with skips is estimated
longer than it runs.

**Wait until is the tolerant EXPECT.** Normally the first reply that doesn't
match ends the step; with *wait until* in front of it, the step shrugs off up
to *maxSkips* of them and keeps listening. It is what you reach for when the
bot says something chatty before the answer you are waiting for.

There is an arrow above the first step too, so a scenario can pause before its
first message.

**All of it feeds the time estimate in the status bar**, along with each step's
own ⏳ wait and the retries on any step set to retry. That estimate is the
quickest check that a scenario is not accidentally an eight-hour one: add a few
pauses and watch it move.

> A **stop** arrow ends the flow there and the estimate counts nothing past it.
> Keeping steps below one is a way to park a draft section without deleting it
> — but it is easy to forget, so check the arrows before publishing if a
> scenario ends sooner than you expect.

## When the reply is wrong

Every step answers one question — *what to do if the component fails?* — and
there are exactly three answers:

| Behaviour | Effect |
|---|---|
| **Skip to next step** | give up on this step and carry on — **the default** |
| **Retry** | try again, up to a number of attempts, **and then skip** |
| **Stop scenario** | end the call here, immediately |

**Skip is the default, not stop.** A step you never opened will let the call
carry on past it. That is friendlier than it sounds for a long scenario and
worse than it sounds for a short one: a call can run to the end, be recorded
as completed, and have skipped the step you actually cared about. If a step
matters, set it to **Stop**.

**Retry is skip with patience.** It tries again — three times unless you say
otherwise — and when the attempts run out it skips, exactly as if you had
chosen skip. It never stops the call on its own.

The attempts show on the card as a **🔁 ×N** badge, and in a finished call's
flow chart as the same badge on the step
([Chapter 11](11-reading-a-call.md#the-flow-chart)).

On the **SEND code card** the same three use different words: **continue** (=
skip), **retry**, **stop**.

## Custom code steps

Both code cards hold **TypeScript**, edited in a proper code editor inside the
card and run in a Deno sandbox.

Every card is one default-exported async function, and its argument is always
typed **`ScenarioPayload`**:

```ts
export default async function (payload: ScenarioPayload) {
  // …
}
```

`ScenarioPayload` is available without an import — it is the type of everything
the step is given, so the editor can complete `payload.` for you and catch a
misspelt field before you save. Every example below uses it.

### A SEND code card generates a reply

```ts
export default async function (payload: ScenarioPayload) {
  const customer = payload.target_contact;

  return {
    success: true,
    selectedValue: customer.name,
  };
}
```

`selectedValue` becomes the reply. **The next step receives it as
`payload.lastMessage.Value`.**

### An EXPECT code card judges a reply

```ts
export default async function (payload: ScenarioPayload) {
  const received = payload.lastMessage.Value;

  if (!received?.trim()) {
    return { expected: "EMPTY", proceed: false };   // empty → stop
  }

  return {
    expected: received.trim(),
    proceed: true,
  };
}
```

Two keys matter: **`expected`** is the value written out, **`proceed`** decides
whether the scenario carries on.

**The key must be named `expected`.** Returning a differently-named key produces
a step that runs successfully and stores nothing — with no error anywhere.

### What your code can read

The editor knows the whole shape — type `payload.` and it lists it — but these
are the fields you will actually use:

| Field | Holds |
|---|---|
| `payload.target_contact` | the bot (agent): `.id`, `.name`, `.phone` |
| `payload.lastMessage.Value` | the previous step's reply or output |
| `payload.lastMessage.num` | which step that was |
| `payload.source_phone.phone` | the bot's own number, as `972…` — not an id |
| `payload.variables` | values earlier steps stored, e.g. `payload.variables.expected` |
| `payload.scenarioId` / `payload.stepId` | the ids of this run and this step |

`payload.variables` is the one people miss: it is how a value survives more than
one step, where `lastMessage.Value` only ever holds the step immediately before.

Plus anything you can reach over the network — see below.

### Calling an external service

The sandbox is **Deno**, so the standard web `fetch` is already there. Nothing
to install, nothing to import — no `axios`, no `require`, no `node-fetch`.

```ts
export default async function (payload: ScenarioPayload) {
  const customer = payload.target_contact;

  const r = await fetch("https://jsonplaceholder.typicode.com/todos/1");
  const todo = await r.json();

  return {
    success: true,
    selectedValue: `${customer.name} — ${todo.title}`,
  };
}
```

That is the whole pattern: fetch, read the response, put something into
`selectedValue`. The next step receives it as `payload.lastMessage.Value`, so a
value fetched here can be sent in the following message.

### The domain has to be approved first

**A code step can only call domains on your trusted list.** The check runs when
you **save** the scenario, not when it runs — so an unapproved URL is a save
error, with the step and the URL named:

> `https://api.example.com — domain 'api.example.com' is not in trusted domains`

You add a domain in [Settings → ⚙️ Advanced](https://grossman.bot/settings/advanced)
([Chapter 14](14-settings.md)), and it is **verified before it is accepted**: the
platform resolves it and completes a TLS handshake with it. A domain that does
not exist, does not answer on 443, or has a certificate expiring within a week
is refused there and then — which means by the time you write the `fetch`, the
address is known to work.

The rules the URL in your code must follow:

| Rule | Why |
|---|---|
| **`https` only** | no plain HTTP, ever |
| **port 443 only** | `https://api.example.com:8443/…` is refused |
| **no IP addresses** | write the domain |
| **no credentials in the URL** | `https://user:pass@…` is refused |
| **the host must be written literally** | see below |
| **the exact host must be on the list** | `sub.api.example.com` is not covered by `api.example.com` |

**The host must be literal — the path does not.** This is the distinction to
remember:

```ts
// ✅ fine — the host is written out, only the path is built
await fetch(`https://api.example.com/orders/${id}`);

// ❌ refused — "dynamic host is not allowed, write the domain literally"
await fetch(`https://${host}/orders`);
```

Two things that surprise people:

- **Every subdomain is its own entry.** Approving `example.com` does not approve
  `api.example.com`. Add the host you actually call.
- **URLs in comments are checked too.** A documentation link or a commented-out
  endpoint will block the save with a complaint about a domain you are not
  calling. Take the `https://` out of comments, or approve it.

If your domain is non-Latin, write the **punycode** form in the code
(`xn--6dbbec0c.co.il`, not `דוגמה.co.il`) — that is the form the list stores.

The annotation is types only — it is erased before the code runs, so it costs
nothing and buys you the editor's help. It is also the fastest way to catch the
mistake below: a misspelt `payload` field is a **type error** in the editor,
where plain JavaScript would hand you `undefined` at run time and send a message
with a blank in it.

**The conversation waits while you fetch.** This code runs between two WhatsApp
messages, with the person on the other end looking at their phone. A service
that takes eight seconds to answer is an eight-second silence in the middle of
your conversation, so keep these calls to things that answer quickly.

Four habits that make the difference between a step that works and one that
fails strangely:

**1. Set a timeout.** Without one, a hung service hangs the step.

```ts
const r = await fetch(url, { signal: AbortSignal.timeout(5000) });
```

**2. Check the status.** `fetch` does **not** throw on a 404 or a 500 — it
returns a response with `ok: false`. A missing check means `r.json()` tries to
parse an error page and the real cause disappears.

```ts
if (!r.ok) {
  return { success: false, selectedValue: `HTTP ${r.status}` };
}
```

**3. Wrap it.** A network failure throws, and an unhandled throw is a failed
step with nothing useful recorded.

```ts
try {
  const r = await fetch(url, { signal: AbortSignal.timeout(5000) });
  if (!r.ok) return { success: false, selectedValue: `HTTP ${r.status}` };
  const data = await r.json();
  return { success: true, selectedValue: String(data.title ?? "") };
} catch (e) {
  return { success: false, selectedValue: `fetch failed: ${e}` };
}
```

Returning `success: false` with a readable reason is what turns a mystery into a
line you can read in the call's events ([Chapter 11](11-reading-a-call.md)).

**4. `selectedValue` is text.** An object returned there is not a message. Pick
the field you want, or format it yourself — `String(...)`, a template string, or
`JSON.stringify` if you really do want the raw shape.

### Don't put secrets in a code card

An API key typed into a code card is **stored in the scenario** and visible to
anyone who can open that scenario — and it travels with every copy of it, which
is exactly what [parallel executions](13-executions.md) make lots of.

If a call needs authentication, put a small endpoint of your own in front of it
and let that endpoint hold the credentials. The scenario then calls something
that is safe to read — and that endpoint's own domain is the one you approve,
which is the tidier list anyway.

The same goes for what comes back: whatever you put into `selectedValue` can end
up in a WhatsApp message, so don't select a field you wouldn't want sent.

### An EXPECT card can fetch too

The same `fetch` works on an EXPECT card, which is how you validate an answer
against your own system rather than against a pattern:

```ts
export default async function (payload: ScenarioPayload) {
  const received = (payload.lastMessage.Value ?? "").trim();

  const r = await fetch(`https://your-api.example.com/orders/${encodeURIComponent(received)}`,
                        { signal: AbortSignal.timeout(5000) });

  return {
    expected: received,
    proceed: r.ok,          // the order exists → carry on
  };
}
```

Note `encodeURIComponent`. `received` is whatever the person typed, and dropping
it into a URL unescaped is how a stray `?` or `/` turns into a different
request.

### The editor

The code box is a real editor — the same one as VS Code — with TypeScript
checking as you type, autocomplete on `payload.`, and the errors listed
underneath.

| Control | Does |
|---|---|
| **⤢** | **expands the editor to fill the designer** |
| **⤡** or **Esc** | back to the small box |
| **▶ Check** | runs your code — also **Ctrl/Cmd + Enter** |
| **copy** | the whole file to the clipboard |

**Use the expand button.** The inline box is about ten lines tall — enough to
see what a card does, not enough to write one. Expanded, it covers the designer,
turns on the minimap, and keeps the error list visible beneath. Your cursor
position and undo history survive the switch, both ways.

Esc collapses it, unless the autocomplete or find box is open — then Esc closes
that first, as you would expect.

### Checking it

The **check** button runs your code against a sandbox before you save. On an
EXPECT card, the "expected text" field is used as the sample input.

Publishing checks every code card automatically.

## `{{ }}` parameters

In any text field on a **Text** (EXPECT) or **Input** (SEND) step, you can drop
in a value that gets filled at run time:

```
Hi {{payload.target_contact.name}}, we have you down for tomorrow.
```

Underneath the text box, each placeholder appears as a **yellow chip**. Pressing
the **×** on a chip removes that one occurrence — if the same placeholder
appears three times, each chip removes only its own.

Two **quick-add buttons** insert the common ones:

| Button | Inserts |
|---|---|
| **name** | `{{payload.target_contact.name}}` |
| **answer** | `{{payload.lastMessage.Value}}` |

These are the same two things custom code can read, which is not a coincidence.

Spaces inside the braces are fine: `{{ payload.target_contact.name }}` works.

**A misspelled path becomes an empty string, silently.** Nothing warns you.
`{{payload.target_contact.nmae}}` passes every check and sends a message with a
blank where the name should be. **If a sent message is missing a value, check
the spelling of the placeholder first.**

Placeholders are for text fields only. Inside a code card you read `payload`
directly instead.


## The JSON of each step

Every card on the canvas is stored as one JSON object, in order, in the
scenario's `canvas` list. This is the same shape in an exported file
([Chapter 05](05-scenarios.md#the-json-of-a-scenario)) and in the API. You never
have to write it by hand; it is here for reading a file, building one from
code, or comparing two versions.

### Keys every step has

| Key | Holds |
|---|---|
| `id` | the step's id, unique in the scenario. It is the one shown in the flow chart and in the call's events |
| `type` | which component it is — one of the fourteen below |
| `side` | `expect` or `send` |

An EXPECT step may also carry these two. **When a key is missing, its default
applies**, so a card you never opened is shorter than the examples here.

| Key | Holds | Missing means |
|---|---|---|
| `ttl` | the step's own wait from the ⏳ button: `{"mins": 2, "secs": 30}` | the scenario's interval |
| `onFailure` | `{"action": "retry", "retryCount": 3}` — `action` is `skip`, `retry` or `stop` | `skip` |

## JSON of the Text step (EXPECT, text)

```json
{
  "id": "a1k7m2p",
  "type": "text",
  "side": "expect",
  "value": "How can I help",
  "matchMode": "contain"
}
```

`matchMode` is `exact`, `contain`, `pattern` or `any`; missing means `exact`.
With `any` still write something in `value`: publishing refuses an empty one.
In `pattern` mode `value` is the regular expression itself, and two more keys
may appear: `regexPrompt`, the description it was generated from, and
`regexTests`, the list of sample messages.

## JSON of the Menu step (EXPECT, menu)

```json
{
  "id": "b4t9x0c",
  "type": "menu",
  "side": "expect",
  "value": "Choose a service",
  "items": [
    {"id": "billing", "name": "Billing", "description": "Invoices and payments"},
    {"id": "support", "name": "Technical support", "description": ""}
  ],
  "matchMode": "contains"
}
```

`value` is the menu's name. `matchMode` is `exact` or `contains` — with an
*s*, unlike Text. An item's `id` is generated when you leave it empty.

## JSON of the Buttons step (EXPECT, buttons)

```json
{
  "id": "c7w2n5d",
  "type": "buttons",
  "side": "expect",
  "header": "Do you confirm the appointment?",
  "buttons": [
    {"id": "yes", "name": "Yes", "description": ""},
    {"id": "no", "name": "No", "description": ""}
  ],
  "matchMode": "exact"
}
```

The text is in `header`, not in `value`. The buttons have the same three keys
as menu items.

## JSON of the Code card step (EXPECT, card_expect)

```json
{
  "id": "d3r8q1f",
  "type": "card_expect",
  "side": "expect",
  "code": "export default async function (payload: ScenarioPayload) { … }",
  "label": "",
  "varName": "selectedValue",
  "matchMode": "any",
  "expectedText": "12345",
  "ttl": 90,
  "onFailure": {"action": "retry", "retryCount": 2, "timeoutSecs": 30}
}
```

- `code` is the whole TypeScript file as one string. It is shortened here.
- `expectedText` is only the sample input for **▶ Check**.
- `ttl` is a **number of seconds** when it is set inside the card.
- `onFailure.timeoutSecs` is how long the code may run: 1–300, 30 if missing.
- `label`, `varName` and `matchMode` are written with these values and have no
  control on the card.

## JSON of the Expected SMS step (EXPECT, sms_expect)

```json
{
  "id": "e6y5s4g",
  "type": "sms_expect",
  "side": "expect",
  "senders": [{"op": "equals", "value": "Google"}],
  "capture": {"mode": "format", "format": "Your code is <?>", "regex": "", "caseSensitive": false},
  "compiled": {"from_regex": ["(?i)^Google$"], "normalize_from": true, "text_regex": "(?i)Your\\s*code\\s*is\\s*(?<value>[\\w-]+)", "digits_only": false}
}
```

| Key | Values |
|---|---|
| `senders[].op` | `equals`, `contains`, `startsWith`, `endsWith`. An empty list means any sender |
| `capture.mode` | `6`, `4`, `33`, `format`, `regex` |
| `capture.format` | used in `format` mode: exactly one `<?>` for the value, `<_>` for parts that vary |
| `capture.regex` | used in `regex` mode: group 1 is the value |
| `compiled` | the patterns the call really runs — see below |

## JSON of the Receive mail step (EXPECT, mail_expect)

```json
{
  "id": "f0u3v7h",
  "type": "mail_expect",
  "side": "expect",
  "senders": [{"op": "endsWith", "value": "@bank.co.il"}],
  "subjects": [{"op": "contains", "value": "code"}],
  "capture": {"mode": "6", "format": "", "regex": "", "linkDomain": "", "caseSensitive": false},
  "compiled": {"from_regex": ["@bank\\.co\\.il$"], "subject_regex": ["code"], "text_regex": "(?i)(?<!\\d)(\\d{6})(?!\\d)", "digits_only": false}
}
```

Like the SMS step, with three differences: `subjects` filters by subject the
same way `senders` filters by address, `capture.mode` can also be `link`, and
`capture.linkDomain` then limits which links count.

## JSON of the Agent transfer step (EXPECT, agent_transfer)

```json
{
  "id": "g9p1z6j",
  "type": "agent_transfer",
  "side": "expect",
  "agentKind": "human",
  "match": {"mode": "format", "format": "Transferring you to agent <?>", "regex": ""},
  "compiled": {"text_regex": "Transferring\\s+you\\s+to\\s+agent\\s+(?<name>[^\\n.,!?;:]+)"}
}
```

`agentKind` is `ai`, `human` or `unknown`. `match.mode` is `format`, `regex` or
`any`.

## JSON of the Input step (SEND, input)

Free text:

```json
{
  "id": "h2m6k8l",
  "type": "input",
  "side": "send",
  "value": "Hi {{payload.target_contact.name}}"
}
```

A template:

```json
{
  "id": "p3k6e9w",
  "type": "input",
  "side": "send",
  "value": "",
  "templateId": "2f0c9b1e-…",
  "templateName": "check_contact",
  "templateLang": "en_US",
  "templateParams": {"header": [], "body": ["Dana", "10:30"]}
}
```

`templateParams` holds the values in the order of the template's slots. When
`templateId` is set, the template is sent and `value` is not required.

## JSON of the Button select step (SEND, button_select)

```json
{
  "id": "i5c4b3n",
  "type": "button_select",
  "side": "send",
  "buttonId": "yes",
  "buttonText": "Yes"
}
```

The id and the text are the ones of the button being chosen. Both are required.
It answers a [`buttons`](#json-of-the-buttons-step-expect-buttons) step.

## JSON of the Menu select step (SEND, menu_select)

```json
{
  "id": "j8x7d0q",
  "type": "menu_select",
  "side": "send",
  "menuId": "support",
  "menuText": "Technical support"
}
```

The id and the text are the ones of the item being chosen. Both are required. It
answers a [`menu`](#json-of-the-menu-step-expect-menu) step.

## JSON of the Code card step (SEND, card_sender)

```json
{
  "id": "k1f9w2r",
  "type": "card_sender",
  "side": "send",
  "code": "export default async function (payload: ScenarioPayload) { … }",
  "label": "",
  "varName": "selectedValue",
  "onFailure": {"action": "continue", "retryCount": 3, "timeoutSecs": 10, "fallbackValue": "not available"}
}
```

`onFailure.action` is `continue`, `retry` or `stop`; missing means `continue`.
`timeoutSecs` is 1–120, 10 if missing. `fallbackValue` is what is used instead
of the result when the action is `continue`.

## JSON of the Send SMS value step (SEND, sms_input)

```json
{
  "id": "l4g2t5s",
  "type": "sms_input",
  "side": "send",
  "value": "{{payload.lastMessage.Value}}"
}
```

`value` is the only field. It starts as the value the SMS step captured.

## JSON of the Send mail code step (SEND, mail_input)

```json
{
  "id": "m7h5y8u",
  "type": "mail_input",
  "side": "send",
  "value": "{{payload.lastMessage.Value}}"
}
```

`value` is the only field. It starts as the value the mail step captured.

## JSON of the Reply to agent step (SEND, agent_send_back)

```json
{
  "id": "n0j8a1v",
  "type": "agent_send_back",
  "side": "send",
  "value": "Hello {{AgentName}}, I need help"
}
```

`value` is ordinary text, and may hold `{{AgentName}}`, `{{AgentKind}}` and
`{{payload.lastMessage.Value}}`.

## The compiled block

Three EXPECT steps — SMS, mail and agent transfer — store the regular
expression made from what you filled in. **It is written by the designer. If
you change `capture`, `senders`, `subjects` or `match` in a file, `compiled`
does not follow**, and the call runs the old pattern until the card is edited
in the designer.

When you write the JSON yourself, these can be copied as they are:

| Step | You want | `text_regex` | `digits_only` |
|---|---|---|---|
| SMS, mail | a 6-digit code (`capture.mode` `6`) | `"(?i)(?<!\\d)(\\d{6})(?!\\d)"` | `false` |
| SMS, mail | a 4-digit code (`4`) | `"(?i)(?<!\\d)(\\d{4})(?!\\d)"` | `false` |
| SMS, mail | a 3-3 code, like 123-456 (`33`) | `"(?i)(?<!\\d)(\\d{3}-?\\d{3})(?!\\d)"` | `true` |
| Agent transfer | the next message, whatever it is (`match.mode` `any`) | `"^[\\s\\S]+$"` | not used |

Around it, an SMS step with any sender has
`"from_regex": [], "normalize_from": true`, and a mail step with any sender and
subject has `"from_regex": [], "subject_regex": []`. For a sender filter, a
`format` or a `regex`, fill in the card in the designer.

## JSON of the arrows (arrowData)

What you set on an arrow is not part of a step. It is kept beside the canvas,
in `arrowData` (`arrow_data` in the API), under the **position** of the step
the arrow leads to, counting from 0:

```json
{
  "0": {"type": "time", "mins": 0, "secs": 30},
  "2": {"type": "skipCount", "count": 1},
  "3": {"type": "waitUntil", "maxSkips": 3},
  "5": {"type": "stop"}
}
```

An arrow with nothing set has no entry. **Because the key is a position and not
a step id, adding, moving or deleting a step does not carry the setting with
it** — check the arrows below the place you changed.

## Questions people ask while building

Short answers to how people phrase things in the designer — *the bot*, *a step*,
*the menu*. In this guide **bot (agent)** is the bot being tested; the steps you
draw belong to the **scenario**.

### Adding a step to the bot

Drag a card from the EXPECT or SEND column onto the canvas, or use
**🧩 Components** on the ribbon. Components adds *after the selected step*, so to
put a message between two steps, select the upper one first. After an EXPECT
step, the [suggested next step](#steps-that-come-in-pairs) adds its partner in
one click.

### Which step runs first, and how steps connect

Steps run **top to bottom**; the card at the top runs first. You don't wire
steps together — the order on the canvas is the flow. The arrow between two
steps only sets what happens in the gap (a pause, skip or stop).

### Branching, going back, returning to the menu

**Not supported.** A scenario only moves forward: one answer cannot lead to one
step and another answer to a different step, and no step can send the
conversation back to an earlier one or to a menu. The one way to ask again is
**Retry** on the same step. Build a separate scenario for each path.

### Accepting several answers, or only a number

A **Text** step with match mode **pattern**: describe it — *yes or sure*,
*digits only* — and ✨ Generate writes the regex. **any** accepts everything,
which is why a step set to any moves on whatever the reply was.

### Keeping an answer for later

The next step can use the reply as `{{payload.lastMessage.Value}}` (the
**answer** button). To keep a value for longer, an EXPECT code card returns it
and it lands in `payload.variables`. Saving to the same name again overwrites
the old value.

### Images, files, reminders, opening hours, keywords

None of these exists today: no step sends an image or a file; there is no
reminder when no reply came; there is no condition on the time of day (a
schedule decides when a scenario runs); and a **trigger** scenario has no
keyword — any message from the bot (agent) starts it.

### The opening message

In a **scheduler** scenario it is the first step on the canvas — usually a
template. A **trigger** scenario has none: the bot (agent) writes first and the
scenario starts on an EXPECT step.

---

**Next:** [Playback](07-playback.md)
