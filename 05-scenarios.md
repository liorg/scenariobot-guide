---
id: 05-scenarios
title: Building a scenario in the designer
label: Scenario
terms: ["scenario", "designer", "canvas", "flow"]
screen:
  - screen-scenarios
  - screen-designer
  - screen-scenario-settings
url: /phones/scenarios
keywords:
  - scenario
  - undo
  - deleted a step by mistake
  - rename a scenario
  - change the scenario name
  - duplicate a scenario
  - same name
  - two scenarios with the same name
  - duplicate name
  - delete a scenario
  - copy a scenario
  - designer
  - canvas
  - build a flow
  - save
  - publish
  - draft
  - active
  - export
  - import
  - fullscreen
  - Monaco
  - scenario settings
  - all phones
  - every phone
  - filter by phone
  - where are my scenarios
  - scenarios moved
  - navigate
  - navigator
  - go to component
  - component palette
  - add component
  - long scenario
  - scroll canvas
  - pin panel
  - step
  - steps
  - component
  - deleted by mistake
  - bring back
  - suggested next step
  - json file
  - scenario json
  - json structure of a scenario
  - generate a scenario json
  - json generator
  - create a scenario from json
related:
  - 06-components
  - 07-playback
  - 08-templates
  - 28-ai-assistant
actions:
  - id: new-scenario
    description: Show where to create a scenario
    screen: screen-scenarios
    target: sc-new
    type: highlight
    api: scenario_create
  - id: open-designer
    description: Open a scenario in the designer
    screen: screen-scenarios
    target: sc-0-design
    type: highlight
    api: scenario_retrieve_mine
  - id: check-scenario-status
    description: Show whether a scenario is draft or active
    screen: screen-scenarios
    target: sc-0-status
    type: highlight
    api: scenario_list_mine
  - id: save-scenario
    description: Show where to save the scenario
    screen: screen-designer
    target: designer-ribbon
    type: highlight
    api: scenario_update
  - id: publish-scenario
    description: Show where to publish the scenario
    screen: screen-designer
    target: designer-ribbon
    type: highlight
    api: scenario_publish
  - id: edit-end-message
    description: Show where the end-of-call message is set
    screen: screen-scenario-settings
    target: ss-end
    type: highlight
    api: scenario_update
  - id: why-publish-blocked
    description: Show what is blocking publishing
    screen: screen-designer
    target: errors-panel
    type: highlight
---
# 05. Building a scenario

**What a scenario is:** a scripted WhatsApp conversation, drawn as a flow — what
the bot sends, what it expects back, and what happens when the answer isn't what
you expected. This chapter is how you create one, build it in the designer, and
save and publish it; [Chapter 09](09-schedules.md) is how you run it — on a
schedule or with **Run now**.

**How to get there:** **Top bar → Phones → Scenarios tab**. It sits next to
**My phones** and **Templates**, not inside a phone.

**URL:** [`grossman.bot/phones/scenarios`](https://grossman.bot/phones/scenarios)

> **This moved.** Scenarios used to be a tab *inside* a phone, so you had to
> pick the phone before you could see its scenarios. Now the tab shows
> **every scenario on every phone you own** in one list, and a phone is a
> filter rather than a detour. An old `/phones/<phone>/scenarios` link still
> works — it lands on the new screen with that phone already filtered.

**One phone only:** pick it in the filter, or go straight to
`grossman.bot/phones/scenarios/<phone>`.

## The three columns

```
EXPECT  |  CANVAS  |  SEND
```

- **CANVAS** in the middle is the conversation, top to bottom.
- **EXPECT** is what the **bot sends and then waits on**.
- **SEND** is what the **reply side supplies**.

That naming reads backwards to most people the first time. The full explanation
and every step type is in [Chapter 06](06-components.md).

A conversation alternates **EXPECT → SEND → EXPECT → SEND** down the canvas.

Drag components onto the canvas and connect them. Works with a mouse and with
touch on a tablet.

## While you work

| Action | How |
|---|---|
| Save | **Ctrl/Cmd + S**, or the save button |
| Undo | **Ctrl/Cmd + Z** — up to 50 steps |
| Redo | **Ctrl/Cmd + Y** or **Ctrl/Cmd + Shift + Z** |
| Duplicate a step | the duplicate action on the step |
| Reorder | drag, or the up/down arrows |
| Export / import | buttons on the ribbon — see below |

**Deleted a step by mistake?** **Ctrl/Cmd + Z** takes it back — up to 50 steps
of history. Nothing is written until you save, so
undo is the fix for anything on the canvas.

An **errors panel** flags problems as you go and pops open by itself whenever
new issues are found.

The two side columns can be **resized, pinned and collapsed**, and your layout
choice is remembered between sessions.

![The scenarios tab](img/screen-scenarios.svg)

| # | What it is |
|---|---|
| **1** | The tab — beside **My phones** and **Templates** |
| **2** | The phone filter — **All phones**, or one of them |
| **3** | **+ New** — on *All phones* you pick the phone first |
| **4** | Which phone a scenario belongs to — shown only on *All phones* |
| **5** | The bot (agent) this scenario talks to |
| **6** | draft or active — only an active one runs |
| **7** | Design — opens the canvas |
| **8** | Playback — replay it without sending |
| **9** | **AI** on a row — opens the designer and continues the scenario with the assistant |
| **10** | **AI plus** — a new scenario, built with the assistant |

## Creating a new scenario

1. Go to **Top bar → Phones → Scenarios tab**.
2. Press **+ New**. On **All phones** you pick the phone first; with the filter
   on one phone, that phone is used.
3. Give it a **name** and choose the **bot (agent)** it talks to.
4. On its row, press **🧩 Design** and build the steps on the canvas.
5. **Save**, then **publish** — a new scenario starts as a **draft**, and only an
   active one runs.

You don't need a JSON file or the API for this.

**Rather be asked?** The **AI** button shaped like a **plus** makes the same draft and
then builds the steps with you, one question at a time
([Chapter 28](28-ai-assistant.md#building-a-new-scenario-with-ai)).

## Finding one

The list is **newest first, 10 to a page**, with the count beside the title.

- **All phones** is the default, and each row carries its phone as a chip.
- **Filter to one phone** and the chip goes away — the phone is in the address.
- Switching the filter always returns you to **page 1**.
- The ↻ button reloads without touching your filter.
- **Deleting a scenario** is done from this list, on its row —
  not from the designer ([Deleting a scenario](#deleting-a-scenario)).

**Two scenarios can have the same name**. Nothing stops
it when you create or rename one — only an import checks names. The list then
shows two identical rows, and the way to tell them apart is to **open each in
🧩 Design** and look at its steps. Rename one in ⚙️ settings once you know which
is which.

Both the filter and the open scenario live in the URL, so a link to a scenario
is a link anyone with access can open — and the browser's Back button closes
the designer rather than leaving the app.

## Deleting a scenario

You delete a scenario from the **Scenarios list** — Top bar → Phones →
Scenarios — on the scenario's own row. The designer has no delete: open the
list, find the row (filter to its phone if the list is long), and delete it
there. From code, the same thing is the API operation `scenario_delete`
([Chapter 19](19-api-reference.md)).

## The designer

![The scenario designer](img/screen-designer.svg)

| # | Component | What it is |
|---|---|---|
| **1** | Ribbon | grouped tools — History, File, **View**, AI, Scenario — and the scenario's name |
| **2** | EXPECT panel | the step types that **wait for a reply** — drag one onto the canvas |
| **3** | 🧑‍💼 Agent transfer | the newest EXPECT step — it matches the moment a human takes over ([Chapter 06](06-components.md#agent-transfer-and-reply-to-agent)) |
| **4** | SEND panel | the step types that **send something** |
| **5** | ↩️ Reply to agent | its partner on the SEND side — the two are almost always used together |
| **6** | Canvas | the conversation itself, top to bottom. A blue edge is an EXPECT step, an amber one a SEND step |
| **7** | Errors panel | what is wrong, and what publishing would reject |
| **8** | Status bar | event type, interval, the time estimate and step count, **how many steps are valid**, draft or active, saved or not |

**The ribbon's Scenario group has a ❓ Help button** — a reference to the
designer itself: every step type, every arrow, and what the Deno cards can do.
It is the fastest answer to *what does this card actually do*, and it is
written by the same people who wrote the card.

**Save is greyed out while a scenario is published**, and reads *Published*
instead. That is the rule from [Saving vs publishing](#saving-vs-publishing)
shown as a disabled button: unpublish first, or you cannot edit. **Publish**
is greyed out the other way round — until every step is valid, with a tooltip
saying so.

**The status bar's `✓ N valid` / `⚠ N errors` counter is the one to watch.**
It is the same check publishing runs, live, as you type — so a scenario that
says ✓ will publish, and one that says ⚠ will not.

The two panels can be pinned open or left to slide out on hover, and the
preference is remembered between sessions. **📌 pins one open**; unpinned, it
closes again when the pointer leaves. When a panel holds more step types than
fit, **▲ ▼** appear at its top and bottom: click to page, hold to keep
scrolling.

### Two ways round a long scenario

A scenario of thirty steps is hard to work with by scrolling, so the ribbon's
**View** group has two dialogs:

| | |
|---|---|
| **🧭 Navigate** | every step in the scenario as a list — pick one and the canvas scrolls to it and selects it |
| **🧩 Components** | every step type there is, EXPECT and SEND together, to add without hunting through the side panels |

**🧩 Components adds *after the step you have selected*,** not at the bottom —
and then selects what it just added. The window closes once you press **Add**,
and the canvas scrolls to the new step. Open it again and the next one goes
right after it, so a few in a row build up in order in the middle of an
existing flow.

The canvas also has **▲ ▼ buttons** when there is more above or below. Click to
page, hold to scroll continuously — and **dragging a card over one scrolls the
canvas while you drag**, which is how you move a step a long way without
letting go.

### Adding without dragging

Click a step type in a side panel instead of dragging it: it stays selected,
marked 🎯, and **Enter** drops it at the end of the canvas. Useful for building
a long run of steps quickly, and the only practical way on a keyboard.

Drag still works — from either side panel, from the collapsed strip, and by
touch with a long press.

### The suggested next step

Add an EXPECT step and the designer offers the SEND step that answers it, in a
**dashed box right under the card**: a Menu suggests Menu select, Buttons
suggest Button select, and so on. Click the box to add it, or **✕** to dismiss
it. The box is only an offer — it is not a step, and nothing of it is saved
([all the pairs](06-components.md#steps-that-come-in-pairs)).

## Export and import

**Export** writes the scenario to a `.json` file you can keep, send, or load
onto another phone.

**The templates travel with it.** If any step sends a template, the file carries
the full definition of each one — body, header, footer, buttons, examples — so
the scenario can be rebuilt on a phone that has never seen those templates. If a
template the canvas uses no longer exists on this phone, the export says so and
asks whether to continue without it.

### Importing

**Import** reads such a file and tells you what it will do **before** writing
anything.

**A name that already exists on this phone is a conflict, and you choose** — the one place names are checked:

| Choice | Result |
|---|---|
| **Override** | replaces the existing scenario of that name |
| **New** | creates a separate one, with a free name suggested for you |

**Override turns the scenario back into a draft.** If it was published, it is
unpublished — the new content hasn't been checked yet, so it is not allowed to
keep running. Publish it again once you're happy with it.

**This is also how you copy a scenario**. There is
no duplicate button: export it, import the file, and choose **New**. It works
onto the same phone as well as onto another one — importing a scenario back onto
the phone it came from gives you a second copy under the suggested free name.

### Templates are matched by content, not by file

This is what makes a file portable. For each template the scenario uses:

1. **Already on this phone?** Reused — nothing is created.
2. **Same content in the same language, under any name?** That one is reused. An
   identical template you already approved is not duplicated just because it is
   called something else.
3. **Neither?** It is **created and submitted for approval automatically**, under
   its name from the file. If that name is taken by a different template, a
   number is added — `welcome_2`.
4. **In the file but not valid?** Listed and skipped rather than created.
5. **Not in the file and not on the phone?** Listed as missing — the step will
   have no template, and publishing will tell you.

The preview lists the decision for every template before you commit, so you can
see exactly what is about to be created.

**A template created this way still needs approval.** It goes through the same
submission as one you create by hand. If the provider doesn't approve it
straight away it stays pending — the import still succeeds, and the scenario
simply cannot be published until the template is approved
([Chapter 08](08-templates.md)).

**The file name decides nothing.** The scenario's name is the one in the
designer, and templates are matched by their own content and name. Renaming the
file on disk changes nothing about the import.

### What is not imported

- **The bot (agent)**, if it belongs to a different phone — bots (agents) are per
  phone, so one from elsewhere is dropped rather than carried over.
- **The publish state** — every import lands as a draft.
- **The end-of-call message** — `endMessage` is written to the file but not read
  back. A new scenario gets the default; an override keeps the one it had. Set it
  again in ⚙️ settings.
- **The priority** — it is not in the file. A new scenario gets 15.

## The JSON of a scenario

A whole scenario is one JSON object. This is what **Export** writes and what
**Import** reads, so a file built by hand, by a script or by an AI is loaded the
same way as an exported one. This is a complete, valid scenario of type
`trigger`:

```json
{
  "fileName": "Billing menu",
  "description": "The bot opens with a menu, we pick Billing and give an order number",
  "eventType": "trigger",
  "interval": {"mins": 3, "secs": 0},
  "canvas": [
    {
      "id": "a1b2c3d",
      "side": "expect",
      "type": "menu",
      "value": "Main menu",
      "items": [
        {"id": "billing", "name": "Billing", "description": ""},
        {"id": "support", "name": "Support", "description": ""}
      ],
      "matchMode": "contains"
    },
    {
      "id": "b2c3d4e",
      "side": "send",
      "type": "menu_select",
      "menuId": "billing",
      "menuText": "Billing"
    },
    {
      "id": "c3d4e5f",
      "side": "expect",
      "type": "text",
      "value": "order number",
      "matchMode": "contain",
      "onFailure": {"action": "stop"}
    },
    {
      "id": "d4e5f6g",
      "side": "send",
      "type": "input",
      "value": "12345"
    }
  ],
  "arrowData": {
    "2": {"type": "time", "mins": 1, "secs": 0}
  },
  "endMessage": "the end",
  "metadata": {"version": 1, "templates": {}}
}
```

| Key | Holds | Required |
|---|---|---|
| `canvas` | the steps, in order, top to bottom | **yes** — a file without it is refused |
| `fileName` | the scenario's name | no — the name in the designer is used |
| `description` | the description from ⚙️ settings | no |
| `eventType` | `trigger` or `scheduler` | no — `scheduler` if missing |
| `interval` | the wait between steps, `{"mins": 3, "secs": 0}` | no — 3 minutes if missing |
| `arrowData` | what is set on the arrows, by the position of the step below each one, counting from 0 | no — `{}` |
| `botContact` / `phone` | the bot (agent) the scenario talks to, and its number | no — pick it in ⚙️ settings |
| `estimatedTime` | the duration estimate: `hours`, `mins`, `secs`, `totalSeconds`, `stepCount` | no — the designer calculates it |
| `endMessage` | the end-of-call message | no — written on export, not read on import |
| `metadata` | `version`, `exportedAt`, and the full definition of every template used | only when a step sends a template |

Every object in `canvas` needs an `id`, a `side` and a `type`; the other keys
depend on the type. [Chapter 06](06-components.md#the-json-of-each-step) has the
full JSON of all fourteen.

### A real file

The six steps of a transfer test look like this, trimmed to the fields that
matter:

```json
{ "id": "pewu7o4", "side": "send",   "type": "input",
  "templateName": "check_contact", "templateLang": "en_US" }

{ "id": "kzb6l2d", "side": "expect", "type": "text",
  "value": "yes", "matchMode": "contain" }

{ "id": "41zsefp", "side": "send",   "type": "input",
  "value": "i want agent please" }

{ "id": "5lh1n82", "side": "expect", "type": "text",
  "value": "transfer", "matchMode": "contain" }

{ "id": "2dp21ig", "side": "expect", "type": "agent_transfer",
  "match":    { "mode": "format", "format": "hello  <?> how can " },
  "compiled": { "text_regex": "hello\\s+(?<name>.+?)\\s+how\\s+can" },
  "agentKind": "unknown" }

{ "id": "6fwl7bt", "side": "send",   "type": "agent_send_back",
  "value": "this is your name {{AgentName}}" }
```

**Note the `compiled` block.** You wrote `hello <?> how can`; the platform
stored the regular expression it turned into, with a named group. That is what
fills `{{AgentName}}` in the step after it
([Chapter 06](06-components.md#agent-transfer-and-reply-to-agent)). Compiling
happens when you save, not when the call runs, so the file is self-contained.

**The step ids are the ones you will see again.** `pewu7o4` and `kzb6l2d` turn
up in the flow chart and in every event the call writes
([Chapter 11](11-reading-a-call.md)) — which is how a line in a log is tied
back to a card on the canvas.

## Rules for generating a scenario JSON

What a script or an AI has to keep to, so that the file imports and can be
published:

1. **One JSON object with a `canvas` list.** Every step has `id`, `side` and
   `type`. The `id` is any short text that is unique in the scenario.
2. **`side` follows from `type`.** `expect`: `text`, `menu`, `buttons`,
   `card_expect`, `sms_expect`, `mail_expect`, `agent_transfer`. `send`:
   `input`, `button_select`, `menu_select`, `card_sender`, `sms_input`,
   `mail_input`, `agent_send_back`. There are no other types.
3. **EXPECT is what the bot under test sends; SEND is our reply.** Answer a
   `menu` with `menu_select`, `buttons` with `button_select`, and so on —
   [the pairs](06-components.md#steps-that-come-in-pairs). The id and the text
   in the answer must be ones that exist in the step above.
4. **Steps run from top to bottom.** There is no branch, no loop and no jump
   back, so each path is its own scenario.
5. **`trigger` starts with an EXPECT step**, because the bot (agent) writes
   first. **In a `scheduler` scenario the first `input` step must send a
   template** (`templateId`); publishing is blocked without it.
6. **Do not invent a `templateId`.** It belongs to one phone. Leave the step
   with a `value` and pick the template in the designer.
7. **`compiled` is required** in `sms_expect`, `mail_expect` and
   `agent_transfer`. Copy one of the
   [ready ones](06-components.md#the-compiled-block); for anything else, fill in
   the step in the designer, which writes it.
8. **Fill in every required field:**

| Type | Required |
|---|---|
| `text`, `menu` | `value` — for `text` also when `matchMode` is `any` |
| `buttons` | `header` |
| `button_select` | `buttonId`, `buttonText` |
| `menu_select` | `menuId`, `menuText` |
| `input` | `value` or `templateId` |
| `card_expect`, `card_sender` | `code` |
| `sms_expect`, `mail_expect` | `compiled.text_regex` |
| `agent_transfer` | `compiled.text_regex`, `agentKind` |
| `sms_input`, `mail_input`, `agent_send_back` | `value` |

**To load it:** save the object as a `.json` file, open or create a scenario in
the designer, and press **Import** on the ribbon. From code, send it to
`POST /api/phones/{phone_id}/scenarios/io/commit` as
`{"scenario": { … }, "mode": "new"}`; the same path ending in `preview` checks
the file without writing. **The result is always a draft**: an import checks
only the shape, and the full check runs when you publish.

## Scenario settings

The **⚙️ settings** button on the ribbon holds everything that applies to the
whole scenario rather than one step, on two tabs.

![Scenario settings — General & end of call](img/screen-scenario-settings.svg)

| # | What it is |
|---|---|
| **1** | Two tabs — the other one holds the timings |
| **2** | Where a scenario is renamed |
| **3** | Started by a schedule, or by an incoming event |
| **4** | Which bot (agent) this scenario talks to |
| **5** | The last message before the 🏁 marker |
| **6** | Puts the default back |

**📝 General & end of call**

- **the name** — this is where you rename a scenario; the ribbon shows the
  name, the settings dialog is where it is changed
- description
- **event type** — **Trigger** (starts on an incoming event) or **Scheduler**
  (started by a schedule)
- **bot (agent)** — which bot (agent) identity the bot presents as
- **🏁 end of call message** — see below

**⏱ Time Settings**

- **Wait between steps**, with presets — 1s, 5s, 10s, 30s, 1m, 3m, 5m
  — beside the minutes and seconds boxes, and a **↺ Default** button that puts
  the standard interval back. **Zero is not saved**: leave it at 0 and the
  default is stored instead, and the tab warns you while it is there.
- **⚡ priority** (default 15) — which scenario wins when several could match
- **⏳ estimated duration** — calculated automatically, or switch to ✏️ manual
  and give hours, minutes and seconds

### The end-of-call message

The last thing a call sends before the 🏁 marker that closes it.

**Left alone it is "the end".** Write your own and that is sent instead — up
to 1,000 characters — and the **↺** button beside the label puts the default
back. Clear the field and nothing is sent but the 🏁.

**Three messages close a call, in this order.** A ✅ when the last step
succeeded, then the end-of-call message, then 🏁🏁. They arrive within seconds
of each other, and the last of them is what the bot (agent) table shows as the
**last message** — so a row whose last message is 🏁🏁 is a row whose call
finished.

**The message is fixed when the call starts, not when it ends.** Each call
takes a copy at the moment it is created, so editing the scenario changes the
next call and never one already running — the same snapshot rule as the flow
diagram ([Chapter 11](11-reading-a-call.md)).

It is sent however the call ends, including when a rest policy ends it at a
transfer to a human agent ([Chapter 26](26-rest.md)).

## Saving vs publishing

**Save** keeps it as a draft. A draft can be edited freely and will not run.

**Publish** makes it runnable. Publishing runs three checks first, and is
blocked until all pass:

1. components and their required fields
2. the templates used by scheduler steps
3. custom code compiles — the scenario is compiled on the Worker

When a check fails you get the **list of issues back**, not just a refusal, and
the errors panel shows them. Only after all three pass does the scenario become
active.

Once published, **the save button is disabled** and shows "published". To edit
again, unpublish first.

## Testing before it goes out

- **Playback** holds a real conversation with the bot (agent) — and is also
  how a scenario is written in the first place →
  [Chapter 07](07-playback.md)
- **Check code** validates a custom-code step against a sandbox →
  [Chapter 06](06-components.md#custom-code-steps)
- **Load / performance** — how the bot holds up with many conversations at
  once is a different test: a parallel execution →
  [Chapter 13](13-executions.md#this-is-how-you-test-performance)

A real send still needs a real linked bot (agent).

---

**Next:** [Scenario components](06-components.md)
