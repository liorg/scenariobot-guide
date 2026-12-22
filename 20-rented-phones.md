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
  - stop a rental
  - end rental
  - per minute
  - how much does a rental cost
  - price per hour
  - price change
  - Shabbat
  - Yom Tov
  - no charge on Shabbat
  - free time
  - wipe
  - striped frame
  - SMS
  - text message
  - rental SMS
  - message when it starts
  - message when it ends
  - no text message
  - which number texted me
  - stop link
related:
  - 21-sms
  - 03-phones
  - 25-plans
  - 26-rest
  - 14-settings
actions:
  - id: rent-phone
    description: Show where to rent a phone
    screen: screen-rent-list
    target: rent-card-1-btn
    type: navigate-highlight
    api: rent_start
  - id: end-rental
    description: Show where to stop your rental
    screen: screen-rent-list
    target: rent-card-0-btn
    type: navigate-highlight
    api: rent_end
  - id: check-rental-cost
    description: Show what a rental has cost so far
    screen: screen-rent-list
    target: rent-card-0-amount
    type: navigate-highlight
    api: rent_phone_list
  - id: check-rental-rest-bonus
    description: Show when a rental is not being charged for Shabbat or Yom Tov
    screen: screen-rent-list
    target: rent-card-0-rest
    type: navigate-highlight
    api: rent_phone_list
  - id: check-handset-online
    description: Show whether the handset is online
    screen: screen-rent-list
    target: rent-card-1-dot
    type: navigate-highlight
    api: rent_phone_list
  - id: check-whatsapp-installed
    description: Show whether WhatsApp is on the handset
    screen: screen-rent-list
    target: rent-card-1-wa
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

A real phone, with a real SIM and WhatsApp already on it, in a rack somewhere.
You rent it, it joins your phone list, and it behaves like any other phone you
own — until you stop the rental, which is the moment it is wiped and handed to
the next person.

**It runs until you stop it, and you pay for the minutes you used.** There is
no length to pick, nothing to extend and nothing that expires under you.

## Choosing one

![Choosing a phone to rent](img/screen-rent-list.svg)

| # | What it is |
|---|---|
| **1** | The hour price, that it is billed per minute, and that it runs until you stop |
| **2** | Find a number by how it starts — digits only, for example `+972 50` |
| **3** | **All · Available · Rented · Mine**, each with a count |
| **4** | What the last rental came to, after you stopped it |
| **5** | Your own rental: how long it has run, and how much it has cost so far |
| **6** | 🕯 while Shabbat or Yom Tov is in — the meter is paused |
| **7** | **Rent**, with the hour price on the button |
| **8** | Somebody else has this one |

Every phone is drawn as a handset, and the screen tells you its state:

| What you see | What it means |
|---|---|
| **Green screen, Available** | free to rent, WhatsApp installed and verified |
| **Blue badge, Business** | free to rent, with WhatsApp Business |
| **Orange frame, Mine** | your rental, with the clock and the amount on the screen |
| **Lock, Taken right now** | someone else is renting it |

Under the number you get the device model and its Android version, and the dot
at the top of the screen says whether that handset is online.

Five handsets fit in a row on a computer and two on a phone. Paging is done on
the server, so **Previous** and **Next** fetch a new page rather than scrolling.
The list refreshes itself, so a phone somebody else takes disappears without
you reloading.

## Renting one

Press **Rent** on an available handset.

![Renting a phone](img/screen-rent-dialog.svg)

| # | What it is |
|---|---|
| **1** | The hour price, and the minute it is actually billed in |
| **2** | Shown only if your rest policy earns it |
| **3** | Not paid now — it joins this month's bill |
| **4** | **Rent** — the meter starts at once |

The phone is handed to you clean; only the setup templates stay on it. It
appears in your phone list straight away and the meter starts immediately, not
when you first use it.

**Starting a rental needs two-step verification** — the same gate that puts the
tab there at all.

## How you are charged

**Per minute, at the hour price ÷ 60.** Every minute that *starts* is charged,
so a rental of 2 hours and 14 minutes at $5 an hour costs **$11.17**.

**Until you stop.** There is no fixed length, nothing to extend, and nothing
that runs out. The only thing that ends a rental is you ending it.

**The charge joins your balance** in **Settings → Billing**, on its own
*Phone rental* line beside the plan ([Chapter 25](25-plans.md#renting-a-phone)).
It updates while the rental runs, and the final figure is fixed when you stop.
The whole rental is billed to the month it **started** in, even if it runs past
the end of that month.

### When the price changes

**A new price applies from the minute it was set — up or down. Minutes already
charged keep the price they had.**

This is the one rule worth reading twice, because it is not how the plan works.
A plan price that rises waits for next month ([Chapter 25](25-plans.md#when-a-price-changes));
a rental has no next month to wait for, so it changes on the spot.

Worked through, at three different prices:

| Minutes | Hour price | Comes to |
|---|---|---|
| the first 60 | $5 | $5.00 |
| the next 30 | $10 | $5.00 |
| the next 15 | $2 | $0.50 |
| **total** | | **$10.50** |

You are never re-billed for time you have already used. A price rise cannot
reach backwards into the hour you have already run.

## Shabbat and Yom Tov: no charge

**If you keep Shabbat and Yom Tov, the meter stops for them.** The rental keeps
running and nothing on the phone pauses — only the billing does.

Who gets it, and for how long, comes from your rest policy in
**Settings → 💤 Rest** ([Chapter 26](26-rest.md)) — the same calendar the bots
use, not a second setting:

| Your rest policy | Free time |
|---|---|
| **Shabbat**, with your city chosen | candle lighting to havdalah, by that city's calendar, **including Yom Tov** |
| **Weekend**, with **both** Friday and Saturday ticked | Friday 00:00 to Sunday 00:00 in your timezone — a flat 48 hours |

A weekend of other days is charged normally. The Shabbat mode is the one that
follows a real calendar; the weekend mode is a pair of clock times.

**What you see and get told:**

- **It begins** — billing stops, the handset shows 🕯 with the time billing
  comes back, and you get a text message.
- **It ends** — the amount so far is worked out immediately and billing
  resumes. The text message tells you the total and how much time was free.

## Stopping

**Stop rental** on your handset, or the link in any of the rental text
messages. The dialog is specific before you commit:

| It shows | |
|---|---|
| **Total if you stop now** | the figure that will be charged |
| **Billed time** | the minutes you paid for |
| **Free time** | the minutes Shabbat or Yom Tov took off |

Press through and the final amount is charged, everything created on the phone
is deleted, the phone goes back to the pool, and a green banner across the top
tells you the total. A text message says the same.

**Take anything you want to keep before you stop.** A scenario built on a
rented phone is gone when the rental ends — export it first
([Chapter 05](05-scenarios.md#export-and-import)) and import it onto a phone of
your own.

What survives is only the **setup templates** — the ones every phone starts
with — so the next renter gets a working phone rather than an empty one.

**The handset stays linked to WhatsApp.** Stopping clears your data off the
phone and returns it to the pool; it does not unregister the number from
WhatsApp. That is why the next renter gets a phone that works straight away,
and also why its SMS tab can show messages meant for whoever had it before.

**You cannot delete a rented phone.** Deleting is for phones you added; a
rented one is stopped, not deleted — the handset stays in the pool.

## While it is yours

**A rented phone and one of your own are the same phone.** The tabs, the bots,
the scenarios, the schedules — all identical. **Three things differ**, and only
while the rental runs. Two are added:

| | |
|---|---|
| **An 📬 SMS tab** | the fourth tab on the phone, beside Calls, Bots (Agents) and Mail ([Chapter 21](21-sms.md)) |
| **The striped frame** | green and white, around the card in your phone list ([Chapter 03](03-phones.md#reading-a-card-at-a-glance)). In the rental gallery the handset is framed in orange instead, with the clock and the running total on its screen |

And one is taken away:

| | |
|---|---|
| **No 🔌 Disconnect, no 🔗 Reconnect** | the card's first button is **⏏ Remove from rental** instead, and that is the only one of the three you get |

**You cannot disconnect a rented phone, and there is nothing to reconnect.**
The handset stays linked to WhatsApp throughout — the rental is over the
number, not over the link — so the pair of buttons that would connect and
disconnect a phone of your own has nothing to act on. Stopping the rental is
the whole of it.

That also means the usual first move for a phone behaving oddly — disconnect
and reconnect ([Chapter 16](16-troubleshooting.md)) — is not available here. On
a rented phone a dead link is the rack operator's to fix, which is what the
*Verified* badge is telling you.

**The SMS tab is not just for reading.** It is what a scenario reaches for
when a step needs a code or a message that arrived by text rather than by
WhatsApp — the 📩 Expected SMS and 🔢 Send SMS value steps in the designer
([Chapter 06](06-components.md#expected-sms-and-send-sms-value)). A scenario
that needs those needs a rented phone to run on.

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
gallery shows it as taken, and there is no sharing of a rented number between
two accounts.

## The text messages

Four moments reach you **by SMS**, on the mobile you verified in two-step
verification ([Chapter 14](14-settings.md#-two-step-verification)):

| When | What it says |
|---|---|
| you start | the number is yours, the hour price, that it is per minute until you stop, any bonus, and a link to stop |
| Shabbat or Yom Tov begins | no charge until the time billing resumes, and a link to stop |
| Shabbat or Yom Tov ends | billing resumed, the amount so far, and how much time was free |
| you stop | the total, the billed time and the free time |

**Every one of them carries the stop link.** Opening it goes straight to the
stop dialog for that phone, so a rental can be ended from the message without
finding the screen first.

**It comes from the rented phone itself**, using that handset's own SIM — so
the sender is the number you rented, which is also the number named in the
message.

**No verified mobile, no SMS.** The text goes only to a number confirmed by
two-step verification — never to one merely typed into a profile. The same skip
applies if your verified mobile *is* the number you rented, since the phone
would be texting itself.

Two differences from the bell worth knowing:

- **The SMS is in English**, whatever language the interface is in. The bell
  and the email follow your language; this does not.
- **It needs the handset online.** The message is queued and sent by the
  physical phone, so a handset that is off or disconnected delays it. If it
  cannot go out within the hour it is dropped rather than sent late — a text
  saying your rental started is worthless once it has ended.

## System notifications in the bell

Rentals raise **System** notifications, a level above the everyday ones
([Chapter 14](14-settings.md#notifications)):

| When | Says |
|---|---|
| Shabbat or Yom Tov begins | *Shabbat mode — no charge* |
| it ends | *Billing resumed* |
| you stop | *Rental ended* |

**A System notification is always emailed**, even with *Errors only* switched
on. It is the one level that setting does not filter, because the things that
raise it — your money and your phones — are not things to find out about late.
In the bell it sorts to the top, the row is tinted purple, and the bell itself
turns 📢.

## Worth knowing

**It is a shared pool.** Someone else may take the number you were looking at.
The gallery refreshing under you is that, not a glitch.

**The number is real and so is its history.** It was registered on WhatsApp like
any other number, and the SMS tab shows whatever arrives on it — including
messages meant for whoever used it before you.

**Verification is about the link, not about you.** The *Verified* badge tells
you the platform's connection to that handset is live. A number that is not
verified will not send, and the rack operator is the one who fixes it.

---

**Next:** [SMS on a rented phone](21-sms.md)
