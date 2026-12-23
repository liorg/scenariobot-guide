---
id: 20-rented-phones
title: Rented phones
label: Rented phones
terms: ["rent", "rental", "rented phone", "per minute", "stop rental", "rental credit", "top up", "prepaid", "auto top-up"]
screen:
  - screen-rent-list
  - screen-rent-dialog
  - screen-rent-budget
url: /rent
two_fa: tab-hidden
keywords:
  - rent a phone
  - rented phone
  - rental
  - per minute
  - price per hour
  - price change
  - stop rental
  - end rental
  - shabbat
  - yom tov
  - no charge on shabbat
  - weekend
  - free time
  - sms
  - text message
  - rental SMS
  - no text message
  - stop link
  - available
  - taken
  - rental credit
  - top up
  - prepaid
  - rental budget
  - auto charge
  - budget used up
  - credit ran out
  - cannot start a rental
  - wipe
  - striped frame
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
    api: rent_v2_start
  - id: end-rental
    description: Show where to stop your rental
    screen: screen-rent-list
    target: rent-card-0-btn
    type: navigate-highlight
    api: rent_v2_stop
  - id: check-rental-cost
    description: Show what a rental has cost so far
    screen: screen-rent-list
    target: rent-card-0-amount
    type: navigate-highlight
    api: rent_v2_meter
  - id: check-rental-rest-bonus
    description: Show when a rental is not being charged for Shabbat or Yom Tov
    screen: screen-rent-list
    target: rent-card-0-rest
    type: navigate-highlight
    api: rent_v2_list
  - id: rental-budget
    description: Show the rental credit and what is left of it
    screen: screen-rent-budget
    target: rent-budget-left
    type: navigate-highlight
    api: rent_v2_budget_retrieve
  - id: expand-budget
    description: Show where to top up the rental credit
    screen: screen-rent-budget
    target: rent-budget-expand
    type: navigate-highlight
    api: rent_v2_budget_add
  - id: check-handset-online
    description: Show whether the handset is online
    screen: screen-rent-list
    target: rent-card-1-dot
    type: navigate-highlight
    api: rent_v2_list
  - id: check-whatsapp-installed
    description: Show whether WhatsApp is on the handset
    screen: screen-rent-list
    target: rent-card-1-wa
    type: navigate-highlight
    api: rent_v2_list
---
# 20. Rented phones

**How to get there:** **Top bar → Rented phones.**

**URL:** [`grossman.bot/rent`](https://grossman.bot/rent)

> **The tab only appears after two-step verification**, like the API console.
> Until your mobile is verified there is no Rented phones button, and `/rent`
> sends you back to the phone list — see [Chapter 14](14-settings.md).

Rent a real phone with a real SIM and WhatsApp ready to go. It is yours from
the moment you start until the moment you stop, and you pay only for the
minutes you use.

## Pick a phone

![Choosing a phone to rent](img/screen-rent-list.svg)

| # | What it is |
|---|---|
| **1** | The hour price, that it is billed per minute, and that it runs until you stop |
| **2** | What is left of your rental credit, and roughly how long that buys |
| **3** | Find a number by how it starts — digits only, for example `+972 50` |
| **4** | **All · Available · Rented · Mine**, each with a count |
| **5** | What the last rental came to, after you stopped it |
| **6** | Your own rental: how long it has run, and how much it has cost so far |
| **7** | 🕯 while Shabbat or Yom Tov is in — the meter is paused |
| **8** | **Rent**, with the hour price on the button |
| **9** | Somebody else has this one |

Every phone is drawn as a handset, and the screen tells you its state:

| What you see | What it means |
|---|---|
| **Green screen, Available** | free to rent, WhatsApp installed and verified |
| **Blue badge, Business** | free to rent, with WhatsApp Business |
| **Orange frame, Mine** | your rental, with the clock and the amount on the screen |
| **Lock, Taken right now** | someone else is renting it |

The dot at the top of the screen says whether the handset is online, and under
the number you get the device model and its Android version.

Five handsets fit in a row on a computer and two on a phone. Paging is done on
the server, so **Previous** and **Next** fetch a new page rather than
scrolling. The list refreshes itself, so a phone somebody else takes
disappears without you reloading.

## Start a rental

Press **Rent** on an available handset.

![Renting a phone](img/screen-rent-dialog.svg)

| # | What it is |
|---|---|
| **1** | The hour price, and the minute it is actually billed in |
| **2** | Shown only if your rest policy earns it |
| **3** | Paid from your rental credit, not added to your bill |
| **4** | **Rent** — the meter starts at once |

The phone is handed to you clean; only the setup templates stay on it. It
appears in your phone list straight away and the meter starts immediately, not
when you first use it.

**Starting a rental needs two-step verification** — the same gate that puts the
tab there at all — **and it needs credit.** With nothing left, **Rent** opens
the top-up instead of starting anything.

## How you are charged

**Per minute, at the hour price ÷ 60.** Every minute that *starts* is charged,
so a rental of 2 hours and 14 minutes at $5 an hour costs **$11.17**.

**Until you stop.** There is no fixed length, nothing to extend, and nothing
that runs out on a clock. What ends a rental is you ending it — or your credit
running out.

**Paid up front.** The charge comes out of your **rental credit**, not your
monthly bill. It updates while the rental runs, and the final amount is set
when you stop.

### When the price changes

**A new price applies from the minute it was set — up or down. Minutes already
charged keep the price they had.**

This is the one rule worth reading twice, because it is not how the plan works.
A plan price that rises waits for next month
([Chapter 25](25-plans.md#when-a-price-changes)); a rental has no next month to
wait for, so it changes on the spot.

Worked through, at three different prices:

| Minutes | Hour price | Comes to |
|---|---|---|
| the first 60 | $5 | $5.00 |
| the next 30 | $10 | $5.00 |
| the next 15 | $2 | $0.50 |
| **total** | | **$10.50** |

You are never re-billed for time you have already used. A price rise cannot
reach backwards into the hour you have already run.

## Your rental credit

**Rentals are paid up front, and they are not on your monthly bill.** You top
up your rental credit, the meter draws from it, and rentals stop when it is
empty — so a rental can never cost you more than you have put in. The bill in
**Settings → 💳 Billing** is your plan and nothing else
([Chapter 25](25-plans.md#the-bill)).

That is the whole point of the split: **there is no spending you have not
already agreed to.** A plan you pay for after the month; rentals you pay for
before the minute.

![The rental credit tab](img/screen-rent-budget.svg)

| # | What it is |
|---|---|
| **1** | The 📱 tab — its dot means the credit is low or gone |
| **2** | What is left, and how many minutes that buys at today's price |
| **3** | How much of what you topped up is still there |
| **4** | **Top up** — a set amount or your own |
| **5** | Topping up by itself — after the pilot |
| **6** | While the pilot runs, a top-up costs nothing |

The same figure is on the strip at the top of **Rented phones**, so you can see
it without leaving the gallery.

> 🧪 **Pilot.** Card payment is not live yet. **Top up** shows the amount and
> marks the pilot, and adds the credit **free of charge**. Payment through
> CardCom opens right after the pilot — the window you see now is the one you
> will pay in then.

### Running out

It does not simply stop. There are three stages, and each one reaches you by
both a 📢 System notification and a text message:

| Stage | What happens |
|---|---|
| **Low** | a warning with what is left and a link to top up. Once per top-up, so it does not nag |
| **Empty** | a notice naming **the time your rentals will end** |
| **After a few minutes** | the rentals end: data deleted, phones back in the pool, exactly as if you had stopped them |

**The minutes between empty and the end are not charged.** They exist so you
can top up, and a top-up in that window cancels the ending — the rentals simply
carry on.

A rental ended this way says so: the notification begins *Your rental budget
ran out*, which is how you tell it apart from one you stopped yourself.

**Auto top-up** — charging a saved card the moment the credit runs low — is
locked until after the pilot.

## Shabbat and Yom Tov: no charge

**If you keep Shabbat and Yom Tov, the meter stops for them.** The rental keeps
running and nothing on the phone pauses — only the billing does.

It comes from your rest policy in **Settings → 💤 Rest**
([Chapter 26](26-rest.md)) — the same calendar the bots use, not a second
setting. **One box decides it:**

| In your rest policy | Free time |
|---|---|
| **🕯 Shabbat & Yom Tov** ticked, with a city chosen | candle lighting to havdalah, by that city's calendar, **including Yom Tov on a weekday** |
| weekend days only, box unticked | **nothing** — those days are charged in full |
| both | the Shabbat and Yom Tov windows, and nothing extra for the weekend days |

**Weekend days earn no bonus on their own**, however many you pick and
whichever they are. The bonus follows the Shabbat calendar, not the working
week: a Sunday-to-Thursday business that marks Friday and Saturday as its
weekend is still charged for them unless it ticks the box.

The two settings are independent. Weekend days say when your bots stop
talking; the box says when the meter stops.

- **It begins** — billing stops, the handset shows 🕯 with the time billing
  comes back, and you get a text message.
- **It ends** — the amount so far is worked out immediately and billing
  resumes. The text message tells you the total and how much time was free.

## Stop a rental

**Stop rental** on your handset, or the link in any of the rental text
messages. The dialog is specific before you commit:

| It shows | |
|---|---|
| **Total if you stop now** | what will come off your credit |
| **Billed time** | the minutes you paid for |
| **Free time** | the minutes Shabbat or Yom Tov took off |

Press through and the final amount is taken from your credit, everything
created on the phone is deleted, the phone goes back to the pool, and a green
banner across the top tells you the total. A text message says the same.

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

## Text messages, to you

Six moments reach you **by SMS**, on the mobile you verified in two-step
verification ([Chapter 14](14-settings.md#-two-step-verification)):

| When | What it says |
|---|---|
| you start | the number is yours, the hour price, that it is per minute until you stop, any bonus, and a link to stop |
| Shabbat or Yom Tov begins | no charge until the time billing resumes, and a link to stop |
| Shabbat or Yom Tov ends | billing resumed, the amount so far, and how much time was free |
| your credit runs low | what is left, roughly how many minutes, and a link to top up |
| your credit is used up | when your rentals will end, and a link to top up |
| you stop, or the credit runs out | the total, the billed time and the free time |

**Every one of them carries a link.** The rental messages open the stop dialog
for that phone; the credit ones open the top-up. Either way the message is
enough on its own — you do not have to go and find the screen.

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

## System notifications

Rentals raise **System** notifications, a level above the everyday ones
([Chapter 14](14-settings.md#notifications)):

| When | Says |
|---|---|
| Shabbat or Yom Tov begins | *Shabbat mode — no charge* |
| it ends | *Billing resumed* |
| your credit runs low | what is left, and a link to top up |
| your credit is used up | when the rentals will end |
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

**Next:** [SMS on a rented phone](21-sms.md) · [Plan and billing](25-plans.md)
