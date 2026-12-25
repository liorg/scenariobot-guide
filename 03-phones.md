---
id: 03-phones
title: Connecting a WhatsApp phone
label: Phone
terms: ["phone", "device", "whatsapp", "qr", "number", "pair code"]
screen:
  - screen-phone-card
  - screen-phone-detail
  - screen-phone-info
url: /phones
two_fa: add-phone-gated
keywords:
  - bots (agents)
  - add phone
  - connect phone
  - QR code
  - pair code
  - link device
  - disconnected
  - reconnect
  - phone card
  - battery
  - signal
  - Cloud API
  - Baileys
  - provision
  - responsibility
  - my responsibility
  - who is responsible
  - check the phone
  - refresh the session
  - weekly
  - suspicious activity
  - report abuse
  - delete phone
  - delete a phone
  - remove a phone
  - undo a deletion
  - cancel deletion
  - deleting
  - phone disappeared
  - how long does deleting take
  - what happens when I delete a phone
  - when does the slot free up
related:
  - 20-rented-phones
  - 04-contacts
  - 16-troubleshooting
  - 15-tips
actions:
  - id: manage-phone
    description: Open phone management
    screen: screen-phone-card
    target: btn-manage
    type: navigate-highlight
    api: phone_list
  - id: disconnect-phone
    description: Show where to disconnect a phone
    screen: screen-phone-card
    target: btn-disconnect
    type: navigate-highlight
    api: phone_logout
  - id: check-phone-status
    description: Show the phone connection status
    screen: screen-phone-card
    target: status-badge
    type: navigate-highlight
    api: phone_list
  - id: check-phone-signal
    description: Show the reception indicator on a phone card
    screen: screen-phone-card
    target: signal-bars
    type: navigate-highlight
    api: phone_list
  - id: check-rental-battery
    description: Show that a card's phone is out on rental
    screen: screen-phone-card
    target: rent-battery-fill
    type: navigate-highlight
    api: phone_list
  - id: open-phone-tabs
    description: Show the tabs inside a phone
    screen: screen-phone-detail
    target: pd-tab-0
    type: highlight
---
# 03. Connecting a phone

**How to get there:** **Top bar → Phones**. This is the screen you land on after
signing in.

**URL:** [grossman.bot/phones](https://grossman.bot/phones)

Also [grossman.bot/phones/new](https://grossman.bot/phones/new) to add one, and `grossman.bot/phones/<phone>/reconnect` to reconnect.

## The phone list

Every number you've connected, as a card showing its nickname, number, label,
colour and live status.

| Status | Meaning |
|---|---|
| **Active** | linked and working |
| **Disconnected** | the WhatsApp session dropped — nothing will run |

Each card has actions for disconnecting and reconnecting. **Clicking the card
itself opens that phone** — see [Phone Detail](#what-is-inside-a-phone) below.

This screen has three tabs: **My phones**, **🤖 Scenarios**
([Chapter 05](05-scenarios.md)) and **Templates**
([Chapter 08](08-templates.md)). Scenarios and templates belong to the account
rather than to one phone, which is why they live out here beside the list.

**A fourth appears if you work with other people.** **Users** is where an
application's owner invites colleagues and sets what each may do
([Chapter 27](27-team.md)) — and only the owner sees that tab at all.

> **Adding, connecting and deleting a phone is the owner's.** Working in
> somebody else's application, even with Read & write, you see the phones and
> use them but cannot change the list
> ([Chapter 27](27-team.md#three-permissions)).

### Reading a card at a glance

![A phone card in the phone list](img/screen-phone-card.svg)

| # | Component | What it tells you |
|---|---|---|
| **1** | The card itself | the nickname you gave it and the number, and a click anywhere but a button opens the phone |
| **2** | Signal bars | reception — **green** active, **grey** busy, **outline** disconnected |
| **3** | Status badge | the same thing in words, as a coloured bar |
| **4** | The first button **depends on the phone** | see below |
| **5** | **Manage** | opens the phone — its calls, bots (agents), SMS and mail |
| **6** | **ℹ Phone details** | the mail address, the SMS number, and where a phone is deleted |
| **7** | Rental marker | beside the bars, and only on a rented phone — the meter is running ([Chapter 20](20-rented-phones.md)) |
| **8** | Rented frame | the green-and-white striped border, the other sign that a phone is **rented** and not yours |

**The last two only ever appear together.** A phone of your own has neither, so
a card with a striped frame is a card with a clock running on it.

**⚙️ Manage and ℹ️ Phone details are on every card. The first button is not:**

| The phone is | The button |
|---|---|
| **rented** | **⏏ Remove from rental** — ends the rental early. The handset stays linked to WhatsApp and goes back to the pool |
| your own, **active** | **🔌 Disconnect** — drops the link to WhatsApp; it asks first |
| your own, **disconnected** | **🔗 Reconnect** |

**A rented phone cannot be disconnected at all**, and that is deliberate: the
handset is not yours to unlink. Ending the rental is the only thing you can do
to it from here ([Chapter 20](20-rented-phones.md#stop-a-rental)).

Clicking anywhere on the card except a button opens the phone.


Three things on the card tell you where a phone stands without opening it.

**📶 Signal bars** — on every phone:

| Bars | Means |
|---|---|
| four, **green** | active and working |
| four, **grey** | an action is in progress — the card is also dimmed |
| empty outline with a **red ✕** | disconnected |

**A green-and-white striped frame** means the phone is **rented** — the frame
runs all the way round the card, so a rented phone is recognisable from across
the screen without reading anything ([Chapter 20](20-rented-phones.md)).

**A rental marker**, on rented phones only, beside the signal bars. A rental
has no end time to count towards — it runs until you stop it
([Chapter 20](20-rented-phones.md#how-you-are-charged)) — so what it tells you
is that the meter is running, not how much is left.

**Disconnect asks first.** The dialog says *"Disconnect this phone? The phone
will become disconnected and won't receive messages"*, names the phone, and
offers **Cancel** or **🔌 Disconnect**. Nothing happens until you confirm.

### A dimmed card means something is happening

Disconnecting is not instant — the card dims, the bars go grey and the status
reads **disconnecting**, with the buttons disabled until it finishes. It clears
itself when the phone's status actually changes.

If the phone was **already** disconnected there is no change to wait for, so the
dimming clears on a timer instead, after about three minutes.

## Two kinds of phone

Before adding one, the choice that shapes everything after it:

| | **Linked phone** (Baileys) | **Cloud API** |
|---|---|---|
| How it connects | you scan a QR with a real handset | official credentials from Meta |
| What you need | the handset, nearby | a WhatsApp Business Account, a phone number id and an access token |
| The handset | must stay on and online | **not needed at all** |
| Setup | minutes | Meta's business verification first |
| Templates | per phone | shared across every number on the same business account |

A linked phone is the quick way to start and the right choice for a number you
already own and keep powered on. Cloud API is Meta's official route: nothing to
keep charged, nothing to re-scan, and it is the one that scales.

The rest of the product behaves identically either way. Scenarios, bots (agents),
schedules and the chat view do not care which you picked.

## Adding a phone

**Phones → + Add Phone.**

### Or rent one instead

You don't have to supply a handset. **Rented phones** are real phones with real
SIMs that the platform keeps on a rack — you take one for as long as you want
it, it works like any other phone, and it goes back when you stop. You are
charged by the minute, from a **rental credit** you top up in advance rather
than on your monthly bill
([Chapter 20](20-rented-phones.md#your-rental-credit)).

**Phone details**, on the card, shows the two addresses an outside service can
reach this phone on.

![The phone details dialog](img/screen-phone-info.svg)

| # | What it is |
|---|---|
| **1** | Rented or not — a rented one shows how long it has run and what it has cost |
| **2** | The phone's own inbox address, with **Copy** |
| **3** | The SIM's number — live only while the phone is rented |
| **4** | **Delete phone** — not offered while the phone is rented |

The **email address** every phone has ([Chapter 24](24-mail.md)); the **number
for SMS** only a rented one does ([Chapter 21](21-sms.md)). The mail address
always has a **Copy** button beside it; the SMS number gets one once the phone
is rented, and until then the row reads *SMS is available only on a rented
phone*.

Both hints name the card that receives what arrives — **Receive mail** and
**Receive SMS** ([Chapter 06](06-components.md)) — which is the quickest way to
see that an address is not just for reading by hand.

A rented phone also has an **SMS tab**, which a phone of your own does not
([Chapter 21](21-sms.md)). And it cannot be deleted — you end the rental
instead.

### Before you can: two gates

**Add Phone** is greyed out until both of these are true, and the button's own
message says which one is in the way:

| Gate | What to do |
|---|---|
| **Beta access** — adding phones is limited while the platform is in beta | bot (agent) **contact@grossman.bot** |
| **Two-step verification** — your mobile number must be verified | [Settings → 🔐](https://grossman.bot/settings/2fa), see [Chapter 14](14-settings.md) |

Beta access is checked first, so if you are not on the list yet, verifying your
number will not unlock the button. Verification is the one you can resolve
yourself, and it takes a minute.

### Step 1 — Choose the provider

Pick **linked phone** or **Cloud API**. The wizard asks for different things
after this, and the choice cannot be changed later — a number moves between
providers by removing it and adding it again.

### Step 2 — Phone details

Nickname, number, a label (Business, Private, Marketing, Support, Sales,
General) and a colour. Accept the terms to continue.

The label and colour are only for your own organisation — they don't change
behaviour.

**Your two-step verification mobile cannot be added here.** The number you
verified in [Settings → 🔐](https://grossman.bot/settings/2fa) is rejected with
*This number is your two-step verification mobile and cannot be added as a bot
phone* — a bot phone that received your codes could read them itself. Use a
different number ([Chapter 14](14-settings.md)).

**For Cloud API** you also supply the business account id, the phone number id
and an access token, all from Meta's dashboard. They are checked against Meta
before the phone is created, so a wrong value is rejected here rather than
producing a phone that never works.

### Step 3 — Connect

**Linked phone:** open WhatsApp on the handset → **Linked devices** → scan the
code shown on screen. Keep the handset nearby, because the code refreshes on a
timer. A **pairing code** is offered as an alternative if scanning isn't
practical — you type an 8-character code into WhatsApp instead.

**Cloud API:** nothing to do. There is no QR and no pairing code; the
credentials are the connection. The phone turns active once it has registered,
which takes a few seconds.

### Step 4 — Confirm

The phone joins the list and turns active.

## Reconnecting

If a phone shows **disconnected**, use **Reconnect** on its card. The same
wizard opens with the number already filled in, and you rescan.

**A Cloud API phone has no session to lose**, so it does not drop the way a
linked phone does. If one shows disconnected, the usual cause is an expired or
revoked access token rather than anything on a handset.

The session behaves like any WhatsApp Web session: it stays linked until
something ends it. See [Chapter 15](15-tips.md) for what keeps it alive.

> **Your plan sets how many phones you may add.** At the limit, **Add Phone**
> is blocked and a banner says so. **Rented phones are not counted** — they
> are billed by the minute instead ([Chapter 25](25-plans.md)).

## The daily health check

**Once a day the platform tests every active phone, by messaging it.** You do
not start it, you cannot schedule it, and in the normal case you never hear
about it.

A dedicated number sends each phone a short WhatsApp template:

> Automated service health check. CHECK ID: `4821` . No action is needed.

The phone answers it by itself, with the same code, and the check passes. The
whole exchange is between two machines; nothing reaches your bots and nothing
is recorded as a call.

**The sender is a Business account you can check.** It shows as
**grossman.bot** with our logo, `contact@grossman.bot` and
`https://grossman.bot/` on its profile. If you have ever wondered whether a
message like that is real, open the sender's profile — that is what it is
there for. And the message means what it says: **no action is needed**, from
you or from whoever holds the handset.

**You hear about it only when something changes.** Two notifications exist,
and both are about a change of state:

| | |
|---|---|
| **the check failed** | the phone did not answer today, and did answer before |
| **the phone is back** | it answered again after having failed |

**A phone that stays broken does not notify you every day.** You are told
once, when it breaks, and once when it comes back. That is deliberate: a
notification that arrives daily stops being read.

**Cloud API phones are not checked.** The test is about a linked handset still
being reachable through WhatsApp, which is a question that only applies to
Baileys phones ([Chapter 03](03-phones.md#two-kinds-of-phone)).

### What a failure actually means

There are two ways to fail, and they point at different things:

| What happened | What it means |
|---|---|
| the message **reached** the phone, no answer came back | the handset has WhatsApp but is not responding — its container, or the app on it |
| the message **never arrived** | the phone is disconnected from WhatsApp — reconnect it ([Chapter 03](03-phones.md#reconnecting)) |

A third case is not your problem and does not notify you: if WhatsApp itself
rejected the test message, the fault is on our side and the check is thrown
away rather than blamed on your phone.

## Deleting a phone

**🗑️ Delete phone** is in the **ℹ️ phone details** dialog, and only there —
not on the card and not in the header. That is deliberate: it is the one button
in the app that destroys a phone's history, so it is kept one click away from
anything you press routinely. (On a rented phone it is not shown at all.)

It does not delete anything immediately — it *schedules* the deletion, and that
gap is the point.

What you see straight away: the card turns translucent and carries **Deleting
in 9:58**, and the phone's screen shows a banner with the countdown, **Export
scenarios** and **Cancel deletion**.

> Export the scenarios you want to keep before the waiting period ends. They
> cannot be restored after deletion.

That is the only chance. Once the countdown reaches zero the work starts and
**Cancel deletion** stops working — asking again answers *Deletion already
started and cannot be canceled*.

### What actually goes

Once it starts, in this order: the phone is logged out of WhatsApp, its
container and worker are removed, and then every contact, call, message,
scenario and schedule belonging to it is deleted. The phone disappears from the
list when the last step finishes.

**The mail address survives** ([Chapter 24](24-mail.md)). It is detached rather
than deleted, so the address is not lost and not handed to anyone else.

Notifications are kept too, but they lose their link to the phone — an old
notification about a deleted phone no longer opens anything.

### Three things people get caught by

**The slot does not free up immediately.** A phone being deleted still counts
against your plan's phone limit until it is actually gone — the ten-minute wait
plus however long the steps take. **Add Phone** stays blocked until then
([Chapter 25](25-plans.md)).

**The same number cannot be re-added while the old one is deleting.** You get
*This phone is being deleted*. Wait for it to finish, or cancel the deletion
and keep the phone you have.

**A rented phone cannot be deleted at all** — the button is not there, and you
end the rental instead ([Chapter 20](20-rented-phones.md)). The handset goes
back to the pool for someone else, so deleting it was never yours to do.

While a phone is being deleted it is also frozen: connecting, pausing,
resuming, disconnecting and renaming are all refused.

### If it gets stuck

The banner says **Deletion is stuck. Our team has been notified and will finish
it.** That is accurate — a failed step retries on its own, and after enough
attempts it is flagged for an operator to finish by hand. Nothing is half
deleted in a way that leaves your data readable: each step either completes or
rolls back.

## Your phone, your responsibility

**The number you connect stays yours.** ScenarioBot drives it; it does not take
it over. Everything it sends goes out under your name, from your number, and
counts as yours.

That has four practical consequences, and they are worth reading once before
your first real campaign rather than after it:

**You are responsible for what goes out.** Every message a scenario sends is
your message. Before putting a scenario on a schedule, read what it will
actually say — a playback recording is the quickest way, and it is itself a
real conversation ([Chapter 07](07-playback.md)).

**Look in from time to time.** Open the phone and read the recent conversations
([Chapter 12](12-chat-view.md)) and the last few calls
([Chapter 11](11-reading-a-call.md)). A scenario that has quietly been sending
the wrong thing, or a person replying to a message they never asked for, both
show up there first and nowhere else.

**Refresh the link about once a week.** A linked phone's session stays valid
until something ends it — but a session that has been open for months is the one
that drops at the worst moment. Reconnecting it on a quiet day is a minute's
work; discovering it dropped mid-campaign is not. A Cloud API phone has no
session to refresh, but its access token does expire.

**Anything that looks wrong — write to us.** A message you did not send, a
conversation you do not recognise, a sign-in you cannot place: mail
**contact@grossman.bot** with the phone's number and roughly when. Do not wait
to be sure.

> **The responsibility for the phone is yours alone.** ScenarioBot provides the
> tooling; the number, the content it sends and the consent of the people it
> writes to remain the account holder's. If a number is used in a way that
> breaks WhatsApp's rules, it is that number that gets banned.

Related: a recipient can block your number across the whole platform by replying
STOP ([Chapter 23](23-unwanted.md)). That is a safety net, not a substitute for
watching your own phone.

## What is inside a phone

![A phone's own screen](img/screen-phone-detail.svg)

| # | What it is |
|---|---|
| **1** | Back to the phone list |
| **2** | The phone itself — name, number, live status |
| **3** | Rental meter — only on a rented phone |
| **4** | Calls — the WhatsApp conversations |
| **5** | Bots (Agents) — who this phone can talk to |
| **6** | SMS — rented phones only |
| **7** | Mail — every phone has an address |


Clicking a phone card opens **Phone Detail**, which has up to four tabs:

| Tab | Contents | Chapter |
|---|---|---|
| **📞 Calls** | chat view and call history | [12](12-chat-view.md), [11](11-reading-a-call.md) |
| **👥 Bots (Agents)** | bot (agent) list and the bot (agent) wizard | [04](04-contacts.md) |
| **📱 SMS** | text messages on the SIM — **rented phones only** | [21](21-sms.md) |
| **📧 Mail** | the mail this phone received — **every phone has one** | [24](24-mail.md) |

**A tab that doesn't apply falls back to Calls.** The SMS tab only exists on a
rented phone, so a bookmark pointing at the SMS tab of a phone of your own
opens on **Calls** instead of erroring. The old scenarios address does the
same.

### The header above the tabs

Three things sit beside the phone's name and number:

| | |
|---|---|
| **⏱ meter** | rented phones only. It ticks every second, counting **up** from when the rental started, with the amount so far beside it |
| **ℹ️ Phone details** | the mail address, the number for SMS, and the only route to deleting the phone |
| **Remove from rental** | rented phones only — the same thing as **End** on the rental list |

**Remove from rental** asks first, and the confirmation is blunt about what
goes: *Everything on the phone (bots, calls, scenarios, SMS) will be deleted.*
Confirm it and you are returned to the phone list, because the phone is no
longer yours ([Chapter 20](20-rented-phones.md#stop-a-rental)).

**Nothing ends a rental except you.** There is no clock running out, so the
only thing that empties a rented phone is this button, or **Stop rental** in
the rental gallery.

**Scenarios are not in here.** They moved out to a tab beside the phone list,
because a scenario is yours rather than one phone's —
[Chapter 05](05-scenarios.md).

The back arrow at the top-left returns to the phone list.

---

**Next:** [Adding a bot (agent)](04-contacts.md)
