---
id: 20-rented-phones
title: Renting a physical phone
label: Rented phone
terms: ["rent", "rental", "handset"]
screen:
  - screen-rent-list
  - screen-rent-dialog
url: /rent
two_fa: tab-hidden
keywords:
  - rent
  - rented phone
  - rental
  - hire a phone
  - physical phone
  - end rental
  - expiry
  - wipe
  - battery
  - three warnings
  - striped frame
  - SMS
  - text message
  - rental SMS
  - message when it starts
  - message when it ends
  - no text message
  - did not get an SMS
  - which number texted me
related:
  - 21-sms
  - 03-phones
  - 14-settings
actions:
  - id: rent-phone
    description: Show where to rent a phone
    screen: screen-rent-list
    target: rent-row-1-btn
    type: navigate-highlight
    api: rent_start
  - id: choose-rental-length
    description: Show where to choose how long to rent for, and what it costs
    screen: screen-rent-dialog
    target: rd-opt-1
    type: highlight
    api: rent_start
  - id: end-rental
    description: Show where to end your rental
    screen: screen-rent-list
    target: rent-row-1-btn
    type: navigate-highlight
    api: rent_end
  - id: check-rental-time-left
    description: Show how long is left on a rental
    screen: screen-rent-list
    target: rent-row-1-left
    type: navigate-highlight
    api: rent_phone_list
  - id: check-handset-online
    description: Show whether the handset is online
    screen: screen-rent-list
    target: rent-row-1-dot
    type: navigate-highlight
    api: rent_phone_list
  - id: check-whatsapp-installed
    description: Show whether WhatsApp is on the handset
    screen: screen-rent-list
    target: rent-row-1-whatsapp
    type: navigate-highlight
    api: rent_phone_list
---
# 20. Renting a phone

**How to get there:** **Top bar → Rented phones.**

**URL:** [grossman.bot/rent](https://grossman.bot/rent)

> **The tab only appears after two-step verification**, like the API console.
> Until your mobile is verified there is no Rented phones button, and `/rent`
> sends you back to the phone list — see [Chapter 14](14-settings.md).

## What it is

A pool of **real phones with real SIM cards**, sitting on a rack and connected
to the platform. You rent one for a while, it becomes yours, and when the time
is up it goes back to the pool.

The difference from a phone you add yourself ([Chapter 03](03-phones.md)) is
simply whose handset it is. Once rented it behaves like any other phone — the
same bots (agents), scenarios, schedules and templates — **plus** an SMS tab, because
a rented phone has a SIM that receives text messages
([Chapter 21](21-sms.md)).

That is what makes it useful for testing: you get a working number with a real
WhatsApp registration, without buying a SIM.

## The list

![The rented phones list](img/screen-rent-list.svg)

| # | Column | Shows |
|---|---|---|
| **1** | Number | the phone's number, and a **Mine** or **Available** chip |
| **2** | WhatsApp | WhatsApp, Business, or *Not installed* |
| **3** | Verified | whether the link to the handset is live, and when it was checked |
| **4** | Device | green dot = the handset is online, red = unplugged |
| **5** | Time left | your rental's countdown, ticking every second |
| **6** | Action | **Rent** on an available row, **End** on yours |

Your own rentals are highlighted and listed first. A greyed-out **Rent** means
the row cannot be rented — see below.

The list refreshes itself every half a minute, so a phone someone else takes
disappears without you reloading.

**Search** filters by number.

> **A rental is charged by the hour and does not use a plan phone slot.**
> The price per duration is shown as you pick, the amount joins your balance
> for that month, and **the price is fixed when you book**
> ([Chapter 25](25-plans.md)). A duration priced at zero shows as **Free**.

## Renting one

Press **Rent** on an available row. The dialog is headed with the number you
are renting, and asks one question: **how long**.

![Renting a phone](img/screen-rent-dialog.svg)

| # | What it is |
|---|---|
| **1** | Pick how long — each length has its own price |
| **2** | It is not paid now — it joins this month's bill |
| **3** | What you get, and what is lost at the end |
| **4** | **Start** — the phone is yours, and the clock begins |

**Four lengths, each with its own price:**

| Rental time | Price |
|---|---|
| **1 hour** | $5 |
| **3 hours** | $15 |
| **8 hours** | $40 |
| **24 hours** | $120 |

**Nothing is charged to a card here.** The line under the choices says where
the money goes instead — *$15 is added to your balance (Settings →
Billing)* — and the figure follows whichever length you picked. It joins the
current month's bill, on its own **Phone rental** line beside the plan
([Chapter 25](25-plans.md#renting-a-phone)).

And under that, the terms, in the dialog's own words:

> The phone is handed over clean (setup templates are kept). When the time is up
> it returns to the pool and everything created on it is deleted.

Press **Start** and the phone is yours. It appears in your phone list straight
away, and the clock starts at once — not when you first use it.

**Rent is never greyed out into silence.** When a row cannot be rented the
button is dimmed but still live, and pressing it tells you which of three
reasons it is — shown as an error at the top of the screen rather than left
for you to guess:

| Reason | What to do |
|---|---|
| the device is **offline** | wait — the handset is unplugged or the rack is down |
| **WhatsApp is not installed** on that SIM | pick another number; nothing can run on it |
| another action is still running | wait a second |

**The price is the same per hour at every length** — $5, whether you take one
hour or twenty-four. There is no discount for the long blocks, so the length
is a question about the work, not about the money.

**What the long block buys is room to finish.** The rental dialog asks for the
length once and has no *add an hour* in it, and the terms are plain about what
happens when the time is up: the phone returns to the pool and **everything
created on it is deleted**. A one-hour rental that runs out is not one you can
pick up again — renting the same number afterwards gives you a phone handed
over clean, with the bots, scenarios and calls from the first hour gone.

So pick the length by how long the work will really take, and round up. The
hour costs the same either way, and the hour you did not buy is the one that
costs you the setup.

## While it is yours

**A rented phone and one of your own are the same phone.** The tabs, the bots,
the scenarios, the schedules — all identical. **Three things differ**, and only
while the rental runs. Two are added:

| | |
|---|---|
| **An 📬 SMS tab** | the fourth tab on the phone, beside Calls, Bots (Agents) and Mail ([Chapter 21](21-sms.md)) |
| **The striped frame** | green and white, around the card in the phone list, with the rental battery beside the signal bars ([Chapter 03](03-phones.md#reading-a-card-at-a-glance)) |

And one is taken away:

| | |
|---|---|
| **No 🔌 Disconnect, no 🔗 Reconnect** | the card's first button is **⏏ Remove from rental** instead, and that is the only one of the three you get |

**You cannot disconnect a rented phone, and there is nothing to reconnect.**
The handset stays linked to WhatsApp throughout — the rental is over the
number, not over the link — so the pair of buttons that would connect and
disconnect a phone of your own has nothing to act on. Ending the rental is the
whole of it ([Ending it](#ending-it)).

That also means the usual first move for a phone behaving oddly — disconnect
and reconnect ([Chapter 16](16-troubleshooting.md)) — is not available here. On
a rented phone a dead link is the rack operator's to fix, which is what the
*Verified* column is telling you.

**The SMS tab is not just for reading.** It is what a scenario reaches for
when a step needs a code or a message that arrived by text rather than by
WhatsApp — the 📩 Expected SMS and 🔢 Send SMS value steps in the designer
([Chapter 06](06-components.md#expected-sms-and-send-sms-value)). A scenario
that needs those needs a rented phone to run on.

### How it looks in the phone list

A rented phone is marked twice, so you never confuse it with one of your own:

**A green-and-white striped frame** around the whole card — the hire-plate look.
It is there for as long as the rental lasts and disappears when it ends.

**A 🔋 battery gauge** next to the signal bars, which **drains as your time
runs out**:

| Battery | Means |
|---|---|
| green, over half full | plenty of time |
| amber | under half |
| **red** | the last stretch — the same moment you get the warning notification |

The remaining time is printed beside it and ticks every second. The phone's own
screen shows the same countdown next to its name.

A draining battery is a better signal than a number: you read it without
thinking, which is the point when the thing it measures is destructive.

## What a rented phone may not be used for

Two limits, and neither is about capacity:

**It cannot be the number for your own two-step verification.** The account's
security may not rest on a SIM that changes hands: the number was somebody
else's last week and will be somebody else's next week, and whoever holds it
next would receive your codes. Use a number of your own in
[Settings → 🔐](https://grossman.bot/settings/2fa)
([Chapter 14](14-settings.md#-two-step-verification)).

This is not the same as reading a verification code **sent to the rented
number by an outside service** — that is exactly what the 📬 SMS tab is for,
and it is the main reason to rent a phone at all ([Chapter 21](21-sms.md)).

**It belongs to one account at a time.** A phone out on rental is not
*Available* to anybody else until the rental ends, however idle it looks. The
list shows it as taken, and there is no sharing of a rented number between two
accounts.

## You get told three times

Rentals are the one thing in the platform that **deletes your work on a timer**,
so there are three notifications in the bell
([Chapter 14](14-settings.md#notifications)):

| When | Level | Says |
|---|---|---|
| you rent it | ℹ️ info | the rental started, and when it ends |
| part-way through | ⚠️ warning | *Rental ending soon* — with the end time |
| at the end | ❌ error | *Rental ended* — the phone went back and its data is gone |

The warning comes at a **proportion of the rental**, not a fixed number of
minutes before the end. At the usual 80%, an hour's rental warns you with twelve
minutes left — and a three-minute rental warns you with thirty-six seconds.
Short rentals give short warning.

All three are in your own language, with the time in your own timezone.

> **If you have "Errors only" switched on for email, the warning will not
> reach your inbox** — only the *ended* one does, because it is the only one
> logged as an error. The bell shows all three either way. If you want the
> advance warning by mail, turn **Errors only** off in
> [Settings → ⚙️ Advanced](https://grossman.bot/settings/advanced).

The end-of-rental notification **cannot be clicked through to the phone**, which
is correct — by then it isn't yours.

**You cannot delete a rented phone.** Deleting is for phones you added; a rented
one is ended, not deleted — the handset stays in the pool for the next person.

## And a text message, to you

Two of those moments also reach you **by SMS**, on the mobile you verified in
two-step verification ([Chapter 14](14-settings.md#-two-step-verification)) — so a rental starting
or ending finds you even with the app closed.

**It comes from the rented phone itself**, using that handset's own SIM. The
sender is the number you rented, which is also the number named in the message:

> Hi {name}! This phone (+972…) is now rented to you. Thank you for choosing
> Grossman.Bot. Time left: 1h (until Nov 30 00:59).

and at the end:

> Your rental of +972… has ended - we are done here. Thank you for choosing
> Grossman.Bot!

**No verified mobile, no SMS.** The text goes only to a number confirmed by
two-step verification — never to one merely typed into a profile. If you have
not verified a mobile, both messages are skipped and the bell is your only
notice. The same skip applies if your verified mobile *is* the number you
rented, since the phone would be texting itself.

Two differences from the bell worth knowing:

- **The SMS is in English**, whatever language the interface is in. The bell
  and the email follow your language; this does not.
- **It needs the handset online.** The message is queued and sent by the
  physical phone, so a handset that is off or disconnected delays it. If it
  cannot go out within the hour it is dropped rather than sent late — a text
  saying your rental started is worthless once it has ended.

Only the start and the end are texted. The *ending soon* warning stays in the
bell.

## Ending it

**End** on your row, **Remove from rental** on the phone's own screen, or let
the clock run out. All three do the same thing, and the confirmation says it
plainly:

> Everything on the phone (bots (agents), calls, scenarios, SMS) will be deleted.

Ending it from the phone's own screen sends you back to the phone list, since
the phone stops being yours the moment it goes through.

**Take anything you want to keep before the time runs out.** A scenario you
built on a rented phone is gone when the rental ends — export it first
([Chapter 05](05-scenarios.md#export-and-import)) and import it onto a phone of
your own.

What survives the wipe is only the **setup templates** — the ones every phone
starts with — so the next renter gets a working phone rather than an empty one.

**The handset stays linked to WhatsApp.** Ending a rental clears your data off
the phone and returns it to the pool; it does not unregister the number from
WhatsApp. That is why the next renter gets a phone that works straight away,
and also why its SMS tab can show messages meant for whoever had it before.

Expiry is swept on the server every half a minute or so, so a phone may show
*Ended* for a few seconds before it reappears as available. The sweep is also
what sends the notification, so the bell and the list agree.

## Worth knowing

**It is a shared pool.** Someone else may take the number you were looking at.
The list refreshing under you is that, not a glitch.

**The number is real and so is its history.** It was registered on WhatsApp like
any other number, and the SMS tab shows whatever arrives on it — including
messages meant for whoever used it before you.

**Verification is about the link, not about you.** The *Verified* column tells
you the platform's connection to that handset is live. A number that is not
verified will not send, and the rack operator is the one who fixes it.

---

**Next:** [SMS on a rented phone](21-sms.md)
