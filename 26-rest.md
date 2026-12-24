---
id: 26-rest
title: Rest policy — Shabbat, holidays and weekends
label: Rest
screen: screen-rest
url: /settings/rest
terms:
  - rest
  - shabbat
  - holiday
  - yom tov
  - weekend
  - havdalah
  - candle lighting
keywords:
  - rest policy
  - rest days
  - day of rest
  - shabbat
  - shabbos
  - sabbath
  - holidays
  - yom tov
  - candle lighting
  - havdalah
  - weekend
  - weekend days
  - does not work on shabbat
  - closed on shabbat
  - human agent
  - transfer to a human
  - agent kind
  - rest window
  - rest calendar
  - zone
  - time zone
  - location for shabbat times
  - next shabbat
  - call ended during rest
  - why did the call end
  - 24/7
  - weekend and shabbat
  - shabbat on top of the weekend
  - rental bonus
  - free rental on shabbat
  - change history
  - who changed the rest policy
related:
  - 14-settings
  - 04-contacts
  - 06-components
actions:
  - id: edit-rest-policy
    description: Open the rest policy and choose weekend days and Shabbat & Yom Tov
    screen: screen-rest
    target: rest-days
    type: navigate-highlight
    api: rest_policy_me_update
  - id: check-rest-status
    description: Show the next rest window and when it ends
    screen: screen-rest
    target: rest-calendar
    type: navigate-highlight
    api: rest_policy_me_status
  - id: find-rest-zone
    description: Show the detected zone and where to redetect it
    screen: screen-rest
    target: rest-zone
    type: navigate-highlight
    api: rest_policy_detect
  - id: rest-history
    description: Show the change history of the rest policy
    screen: screen-rest
    target: rest-history
    type: navigate-highlight
    api: rest_policy_history_list
  - id: edit-rest-location
    description: Show where to pick the city for Shabbat times
    screen: screen-rest
    target: rest-location
    type: navigate-highlight
    api: rest_policy_location_list
---
# 26. Rest policy

**How to get there:** **Settings → 💤 Rest** — the tabs run down the side of
the settings dialog. The 🕯 or 💤 icon in the top bar, next to the AI badge,
opens it too.

**URL:** [`grossman.bot/settings/rest`](https://grossman.bot/settings/rest)

![The rest policy tab](img/screen-rest.svg)

| # | What it is |
|---|---|
| **1** | The 💤 Rest tab, down the side of the dialog |
| **2** | Rest applies to a human agent only |
| **3** | Where you are, from your connection and your browser |
| **4** | **Detect again** |
| **5** | **💤 Weekend days** — none ticked means no weekend |
| **6** | **🕯 Shabbat & Yom Tov**, with the city whose times to use — on its own or on top of the weekend |
| **7** | What you chose, and whether rentals get the Shabbat bonus |
| **8** | The next window only, from the loaded calendar |
| **9** | **🕘 Change history** — every change to this policy, newest first |
| **10** | **Save changes** — existing bots change only if the box above is ticked |

## What it is

A **rest policy** is a standing instruction that the bot **must not talk to a
human agent** at certain times: Shabbat and Yom Tov, or whole days of a weekly
weekend.

It is a business rule, not a technical limit. A company that does not answer
customers on Shabbat does not want its automated conversation handing someone
to a human who isn't there — and the person on the other end should not be left
waiting for a reply that is not coming until Sunday.

## It applies to a human agent only

This is the single most important thing about the feature, and the banner on
the tab says it too:

- **AI agents and plain bots are not affected.** They keep working through
  Shabbat, Yom Tov and the weekend exactly as before.
- **Nothing happens unless a rest mode is set.** The default is **No rest** —
  the account runs 24/7 and this chapter changes nothing for you.
- **Rest is about the hand-off.** It is checked when a scenario transfers the
  conversation to an agent marked **human**, and when a bot whose only type is
  human would start a call.

What a bot *is* — AI agent, human agent, or plain bot — is set per bot in its
**Edit** dialog ([Chapter 04](04-contacts.md#bot-type-and-its-rest-policy)).

## Choosing when the bot rests

Two things, set independently: **💤 weekend days**, and **🕯 Shabbat & Yom
Tov**. Together they make four choices, and the line under them says which one
you have:

| Your choice | When the bot rests |
|---|---|
| **No days, Shabbat off** | never — 24/7 |
| **🕯 Shabbat & Yom Tov** only | from candle lighting to havdalah, including Yom Tov on a weekday, by the chosen city |
| **💤 Weekend** only | the ticked days, 00:00–24:00, in the bot's time zone |
| **💤 Weekend + 🕯 Shabbat & Yom Tov** | on a weekend day **or** during Shabbat and Yom Tov — whichever applies |

**Combine them when your business closes both ways.** A company shut every
Sunday that also keeps Shabbat and Yom Tov ticks Sunday and Shabbat & Yom Tov:
the bot rests on Sundays, from Friday's candle lighting to havdalah, and on a
Yom Tov that falls mid-week.

**Shabbat & Yom Tov is also what gives the rental bonus** — see
[below](#it-also-stops-the-rental-meter).

## The zone

The tab opens with your zone already filled in: the country and city are read
from your connection, and the time zone from your browser — *Giv'at Brenner,
IL · Israel*. It is a reading of where you are, not a choice you made, which
is why the row sits apart from the mode below it.

**You can override all of it.** Use **Detect again** after you move or travel,
or simply pick a different city and time zone by hand. The detection is a
starting point and is never saved on its own: nothing is stored until you save.

Location data is by DB-IP, credited at the foot of the tab.

## Shabbat times come from a loaded calendar

With **Shabbat & Yom Tov** ticked you pick a **location for Shabbat times**, and every entry in
that list names its own candle-lighting rule — *Ashdod · candles 18 min before
sunset*. The list holds only cities whose calendar has been loaded.

Under it, a box headed with that location shows **the next Shabbat or holiday
only** — its name, and its start and end in that location's time zone. Its
corner says how far ahead the calendar reaches: *Loaded until 12/20/2036*.

**If it says the calendar is not loaded,** Shabbat & Yom Tov is on but there are no
windows to act on, and the header icon says so too. That is an operations task,
not something the screen can fix — report it.

Windows are the real thing, not an approximation: candle lighting is the city's
own number of minutes before sunset, havdalah is tzeit at 8.5°, and outside
Israel the second day of a festival is included.

## Weekend days

Tick the days, Sunday first. Each ticked day is a **full 24 hours** in the
time zone shown below — there is no candle lighting and no calendar, so nothing
has to be loaded for the weekend to work. **No days ticked means no weekend.**

## Saving, and what your bots get

**Save changes** at the foot of the dialog saves this tab, like every other
tab in it.

**Every new bot copies this policy when it is created.** That is what makes the
tab worth filling in before you add bots rather than after.

**Existing bots are left alone** — unless you tick **Also apply to all my
existing bots**, which overwrites each of them with what you just saved.
Without the tick, a bot you already configured keeps what it has.

## It also stops the rental meter

Rest is not only about conversations. **If you rent a phone and chose Shabbat &
Yom Tov, its windows stop the billing** — the rental keeps running and nothing
on the phone pauses, but no minutes are charged from candle lighting to
havdalah, Yom Tov included
([Chapter 20](20-rented-phones.md#shabbat-and-yom-tov-no-charge)).

| Your choice | What the rental gets |
|---|---|
| **Shabbat & Yom Tov**, with a city chosen | candle lighting to havdalah by that city's calendar, including Yom Tov |
| **Weekend + Shabbat & Yom Tov** | the same — Shabbat and Yom Tov are free; the weekend days themselves are charged |
| **Weekend** only | nothing; those hours are charged |
| **No rest** | nothing |

**Only Shabbat & Yom Tov gives the bonus.** Weekend days alone, any days, do not.
The line under your choice says whether you get it. The bonus follows this tab —
your own policy — not any one bot's.

So ticking Shabbat & Yom Tov here is also a billing setting. A rented handset shows
🕯 while the meter is paused, and you get a text message at each end of
the window.

## The icon in the top bar

Beside the AI badge, one icon shows **your own** policy — not any one bot's:

| What you see | What it means |
|---|---|
| 🕯 or 💤, amber | in rest now — 🕯 for Shabbat or Yom Tov, 💤 for a weekend day; the tooltip gives the time it ends |
| 🕯 or 💤, grey | a policy is set, not in rest; the tooltip gives the next window |
| a green dot | no policy — active 24/7 |

It refreshes every minute, and flips exactly on the edge of a window rather
than up to a minute late. Clicking it opens this tab.

## Change history

**Every change to a rest policy is recorded**, yours and each bot's. The
**🕘 Change history** at the foot of the tab lists them newest first: what
changed — days, Shabbat & Yom Tov, city, time zone — what it was before and
after, and when. A bot's own history is in its **Rest** tab, with its type
changes too.

Only real changes count. Re-detecting your zone, or saving without changing
anything, adds nothing. **Also apply to all my existing bots** adds one entry
to each bot whose setting it actually changes — a bot that already had the
same setting gets none.

## What happens to a call during rest

Two different moments, and they are enforced in different places:

**A call that reaches a transfer to a human agent ends there.** The scenario's
**Agent transfer** step reports who took over
([Chapter 06](06-components.md#agent-transfer-and-reply-to-agent)); if that
agent is marked **human** and the bot is in rest, the call ends the normal way
— the end-of-call message, then 🏁. It is not recorded as a failure, because
nothing failed.

**A window that opens mid-call also ends it.** After a hand-off to a human the
call is re-checked before every step, so a conversation running into candle
lighting stops before the bot sends anything else.

**A bot that is a human agent and nothing else gets no call at all** while it
is in rest. The attempt is refused and no call row is created.

A bot that is **also** an AI agent or a plain bot is not blocked from starting
calls — only the transfer to the human is.

## Per bot, when one bot is different

Most accounts set this once and never touch it again. When one bot needs its
own hours, its **Edit** dialog has a **Rest** tab with the same fields plus a
choice: **Follow my default**, or **Own setting for this bot**
([Chapter 04](04-contacts.md#bot-type-and-its-rest-policy)). It shows the bot's
last few changes underneath.

Switching back to **Follow my default** drops the bot's own copy, and it
follows the account again from then on.

**A bot's own setting never affects the rental bonus.** Free rental time
during Shabbat and Yom Tov comes only from **your account's** policy on this
tab — a bot with Shabbat & Yom Tov ticked does not earn it when the account
has it off ([Chapter 20](20-rented-phones.md#shabbat-and-yom-tov-no-charge)).

---

**Next:** [Settings](14-settings.md) · [Adding a bot (agent)](04-contacts.md)
