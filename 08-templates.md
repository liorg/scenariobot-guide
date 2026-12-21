---
id: 08-templates
title: Message templates and approval
label: Template
terms: ["template"]
screen:
  - screen-templates
  - screen-template-new
url: /phones/templates
keywords:
  - template
  - approved
  - pending
  - rejected
  - Cloud API template
  - send template
  - 24 hour window
  - create template
  - edit template
  - seed templates
related:
  - 05-scenarios
  - 12-chat-view
  - 16-troubleshooting
actions:
  - id: new-template
    description: Show where to create a template
    screen: screen-templates
    target: tpl-new
    type: navigate-highlight
    api: template_create
  - id: check-template-status
    description: Show a template's approval status
    screen: screen-templates
    target: tpl-0-status
    type: navigate-highlight
    api: template_list
  - id: publish-template
    description: Show whether a template is published
    screen: screen-templates
    target: tpl-0-published
    type: navigate-highlight
    api: template_publish
  - id: filter-templates
    description: Filter templates by status
    screen: screen-templates
    target: tpl-filter-2
    type: navigate-highlight
    api: template_list
---
# 08. Templates

**How to get there:** **Top bar → Phones → Templates tab.**

**URL:** [grossman.bot/phones/templates](https://grossman.bot/phones/templates)

One phone: `grossman.bot/phones/templates/<phone>` · create: `…/new` · edit: `…/<template>/edit` · test: `…/<template>/test`.

**It opens on every phone at once.** The phone selector starts at `--ALL--`,
which lists the templates of all your phones together and adds a **Phone**
column so you can tell them apart. Every row action still works there — each
one goes to its own template's phone.

**Except creating.** A template belongs to one phone, so **+ New template** is
greyed out until you pick a phone from the selector. That is the one thing
`--ALL--` cannot do.

![The templates tab](img/screen-templates.svg)

| # | What it is |
|---|---|
| **1** | Filter by status — the counts come from the server |
| **2** | New template — saves as a draft, nothing is sent yet |
| **3** | approved is the provider's answer, not yours |
| **4** | Published — only a published template can be used in a scenario |
| **5** | Editing a published template is blocked — unpublish first |

## What a template is

A **pre-approved WhatsApp message format** with numbered placeholders:

```
Hello {{1}}, your appointment is on {{2}}.
```

WhatsApp approves the wording in advance. You supply the values at send time.

## Why they exist

WhatsApp only lets a business send a free-form message within **24 hours** of
the person's last message. Outside that window, a template is the only thing
that will be delivered.

So: reminders, first contact, and anything that reaches out cold needs a
template. A reply inside an active conversation does not.

## What you can do here

| Action | Notes |
|---|---|
| **Create** | write the template with its `{{1}}`, `{{2}}` slots |
| **Validate** | check it and get back a list of issues, changing nothing |
| **Publish** | make it available to scenarios |
| **Unpublish** | take it back out of use |
| **Send test** | send it to a number — **approved only**, but publishing is not needed |

A template moves through **pending → approved → published**, and can also be
**rejected** or **paused**.

### The status column is a control

The status in each row is a dropdown, and you can set it by hand to `pending`,
`approved`, `rejected` or `pause`. It is how you **pause** a template without
deleting it.

Setting it to anything other than `approved` also unpublishes the template, so
pausing one takes it out of every scenario picker until you set it back.

This does not ask the provider for anything, and it cannot grant an approval
the provider hasn't given — on a Cloud API phone the next status check
overwrites whatever you typed. Treat it as a local switch, not an approval.

### The publish button says different things

The same button carries three labels, and on a linked phone it does two jobs at
once:

| Phone | Not published yet | Pressing it |
|---|---|---|
| **Linked (Baileys)** | **Approve & publish** | approves and publishes in one step — nothing external to wait for |
| **Cloud API** | **Draft** | publishes only; approval is Meta's and already happened or hasn't |
| either | **✓ Published** | unpublishes it |

With a single phone selected, a line above the table names its provider, and on
a linked phone it adds the reason: *Templates are approved automatically — no
external review*.

### Writing one

![The new template dialog](img/screen-template-new.svg)

| # | What it is |
|---|---|
| **1** | Name, language and category — all three go to Meta |
| **2** | **+ {{n}}** adds the next slot where the cursor is |
| **3** | 1,024 characters in the body; 60 in the header and footer |
| **4** | What the message will look like, with your examples filled in |
| **5** | Everything Meta would reject, counted before you send it |

**Only the body is required.** Header, footer and buttons are all optional,
and a template that is nothing but a body is perfectly normal. The header is
one of text, image, document or video — not several.

**Three categories, and the choice is not cosmetic**: `UTILITY`,
`MARKETING`, `AUTHENTICATION`. Meta reads it as a promise about what the
message is for, and judges the wording against it — a marketing sentence in a
utility template is one of the commonest rejections.

**Up to three buttons**, each a quick reply or a link.

**The issues box is the whole point of writing it here.** It counts what Meta
would reject — a missing example for a `{{n}}`, a body over the limit, a
parameter at the very start or end of the text — and it counts while you type,
so you fix it in seconds instead of waiting for a rejection
([Approval happens by itself](#approval-happens-by-itself)).

## The templates you start with

A new phone does not start empty. **Six templates appear on their own**, from
two different places:

| Template | Where it comes from | When |
|---|---|---|
| `check_contact` | created when the phone is provisioned | immediately, **already approved and published** |
| `hello_world` | the provider's standard catalog | within ~15 minutes |
| `sample_issue_resolution` | the provider's catalog | ~15 minutes |
| `sample_shipping_confirmation` | the provider's catalog | ~15 minutes |
| `sample_movie_ticket_confirmation` | the provider's catalog | ~15 minutes |
| `sample_purchase_feedback` | the provider's catalog | ~15 minutes |

The first is ours — a one-line **"Are you a bot?"** used by the bot (agent)
handshake. It is the one template that needs no waiting: on a linked phone it is
created, **approved and published in the same step as the phone itself**, so the
handshake works the moment the phone is connected. Nothing external approves it,
because nothing external needs to — it is our own template on our own phone.

That also repairs itself: if the template is already there but stuck pending or
unpublished, provisioning the phone again approves and publishes it.
The other five are the samples every new WhatsApp Business account is given,
and they are **imported**, not created here. That is why they can appear on the
Templates tab some minutes after the phone is connected rather than at once.

`sample_purchase_feedback` arrives **rejected**, with the reason
`INCORRECT_CATEGORY`. That is how it comes from the provider — nothing went
wrong, and it is a useful example of what a rejected template looks like.

If the tab looks empty just after connecting a phone, wait and refresh before
assuming something failed.

## Approval happens by itself

**You do not have to wait for anyone to approve a template you create.**

Within roughly two minutes of creating one, the system checks its status with
the provider, and a template that comes back approved is **published at the
same moment**. It then shows up in the scenario Input picker.

So the usual sequence is: write it, wait a couple of minutes, refresh, and it
is ready to use. There is no approval queue to watch and nobody to chase.

Two consequences worth knowing:

- **The publish button is often already done for you.** If a template is
  already published when you go to publish it, that is why.
- **A template that stays pending for much longer than a few minutes is a
  signal.** It usually means the phone's connection is down, not that approval
  is slow. Check the phone's status first.

This is also why the wording is worth getting right before you create the
template: nothing sits in review long enough for a second look.

### On a Cloud API phone, templates are shared

Templates belong to the **business account**, not to the phone. Twenty numbers
on the same WhatsApp Business Account see **one catalogue** — create a template
on one and it appears on all of them, and deleting it removes it everywhere.

Approval is Meta's, and it is real: a new template sits as *pending* until Meta
reviews it, which can take anything from minutes to a day. Nothing in this
product can speed that up.

That is the opposite of a linked phone, where templates are per phone and
approval is immediate.

### Rules that catch people out

- **A published template is locked.** You cannot edit or delete it until you
  unpublish.
- **Editing the text undoes approval.** Changing the content sends an approved
  template back to *pending*.
- **Any status other than approved also unpublishes it.**
- **Names allow lowercase letters, digits and underscores only** —
  `appointment_reminder`, not `Appointment Reminder`. A name with a capital
  letter or a space is rejected rather than corrected.
- **Renaming breaks the link to the provider's copy.** The name is how the two
  are matched, so a renamed template can come back as a second entry. Create a
  new one instead of renaming an established one.
- Each template has a category: **UTILITY**, **MARKETING** or
  **AUTHENTICATION**.
- **Deleting is safe when it half-worked before.** If a template failed to
  register the first time, the system repairs it on its own within about
  fifteen minutes — you do not need to delete and recreate it.

### Test sending

**It needs approved status, not published.** The 🧪 button is dead on a
template that is pending or rejected, with *Requires approved status* as its
tooltip — there is nothing WhatsApp would accept yet. Approved but unpublished
is fine, which is the point: you test before you expose it to scenarios.

The dialog asks for a number and shows **one field per slot**, each labelled
with where it belongs — `header.{{1}}`, `body.{{1}}`, and so on, since the
numbering restarts per part. **Every field is pre-filled from the template's
own examples**, so a test can be sent by typing nothing but the recipient.

Rejections come back itemised: the dialog lists what the provider objected to
rather than just failing.

### The rest of the table

| Column | What it holds |
|---|---|
| **Phone** | only in `--ALL--` |
| **Name**, **Lang**, **Category** | as they went to the provider |
| **Params** | `H2 · B1` — how many slots in the header and in the body |
| **Status** | the dropdown above |
| **Published** | the button above |
| **Preview** | the finished message, cut to one line; hover for all of it |
| | 🧪 test · ✏️ edit · 🗑 delete — the last two greyed on a published template |

The status filter carries the server's own counts, so `approved (14)` tells you
how many there are before you filter. Search waits for you to stop typing and
matches the name and the text. Both reset you to page one.

**Ten rows a page**, with the page numbers condensed to `1 … 4 5 6 … 20` once
there are more than seven pages.

## Sending one by hand

You do not need a scenario to send a template. In the chat view
([Chapter 12](12-chat-view.md)) the **📋** button next to the send arrow opens a
picker of this phone's approved, published templates, fills the parameters from
the examples, and sends.

That is the way to **reopen a conversation** with someone who hasn't written to
you in over 24 hours.

## Using one in a scenario

In the designer, an **Input** step has a **template** mode. It lists the
templates that are **both approved and published** for that phone, and gives you
a field per slot with a live preview of the finished message.

A template that's merely approved will not appear there. If one is missing from
the list, publishing it is usually the reason — though in practice approval and
publishing happen together, so a missing template more often means it has not
been approved yet.

`check_contact` and the five samples are ordinary templates and can be used in
a scenario like any other, as long as they are approved and published.

Note the numbering restarts per part: `{{1}}` in the header and `{{1}}` in the
body are different slots.

See [Chapter 06](06-components.md#input-has-two-modes).

---

**Next:** [Schedules](09-schedules.md)
