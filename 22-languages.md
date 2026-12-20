---
id: 22-languages
title: Languages and countries
label: Languages
terms: ["language", "country"]
screen:
  - screen-lang-menu
  - screen-settings-locale
url: /settings/locale
keywords:
  - language
  - change language
  - switch language
  - interface language
  - my languages
  - Hebrew
  - Arabic
  - Russian
  - German
  - Polish
  - RTL
  - country
  - countries
  - dial code
  - country code
  - phone prefix
  - mother tongue
  - translation missing
  - English instead of my language
related:
  - 14-settings
  - 04-contacts
  - 23-unwanted
actions:
  - id: change-language
    description: Show where to change the interface language
    screen: screen-lang-menu
    target: lang-btn
    type: highlight
    api: i18n_prefs_update
  - id: manage-my-languages
    description: Open the language and country settings
    screen: screen-settings-locale
    target: loc-side-3
    type: navigate-highlight
    api: i18n_meta_retrieve
  - id: add-a-language
    description: Show where to add a language to the menu
    screen: screen-settings-locale
    target: loc-lang-2
    type: navigate-highlight
    api: i18n_prefs_update
  - id: pick-countries
    description: Show where to choose which countries appear in phone fields
    screen: screen-settings-locale
    target: loc-country-table
    type: navigate-highlight
    api: i18n_prefs_update
  - id: set-default-country
    description: Show where to set the default country for phone numbers
    screen: screen-settings-locale
    target: loc-default-0
    type: navigate-highlight
    api: i18n_prefs_update
---
# 22. Languages and countries

**How to get there:** the **🌐 flag in the top bar** switches language.
**Top bar → ⚙️ Settings → 🌍 Language & countries** decides which languages
are in that menu and which countries appear in phone fields.

**URL:** [`grossman.bot/settings/locale`](https://grossman.bot/settings/locale)

![The language menu](img/screen-lang-menu.svg)

| # | What it is |
|---|---|
| **1** | The flag and name of the language you are reading now |
| **2** | A tick marks the current one |
| **3** | Your languages — only the ones you chose in Settings |
| **4** | **Manage languages** opens the settings tab below |

## Two different things

People mix these up, so the distinction is worth stating once:

| | What it controls |
|---|---|
| **Language** | the words **you** read — buttons, menus, errors |
| **Country** | which **dial codes** appear in phone fields, and which language the platform offers a *recipient* |

Changing your language does **not** change what your bots (agents) receive.
A bot (agent) in Israel is written to in Hebrew whichever language you read the
interface in.

## Changing the language

**There are two ways, and they behave differently.**

| Where | When it takes effect |
|---|---|
| The **🌐 flag** in the top bar | **immediately** — no save, no reload |
| Settings → 👤 **Personal details** → *Language* | **when you press Save changes** |

Both set the same thing, and either is remembered for your account, so the next
sign-in on another machine comes back in the same language. The dropdown in
Settings fetches the language as you pick it — that is the brief *Loading
language…* — but the interface only turns over once the dialog is saved. Pick
one there, change your mind, press Cancel, and nothing happened.

**Hebrew and Arabic flip the whole layout** right-to-left: the menu moves, the
tabs reverse, text aligns to the right. That is intended. Switching back to
English or Russian flips it back.

The first time you open a language it is fetched from the server and kept in
your browser, so later switches are instant and work offline.

## Your languages

![Language and country settings](img/screen-settings-locale.svg)

| # | What it is |
|---|---|
| **1** | The 🌍 tab, down the side of the settings dialog |
| **2** | Every language the platform offers — click to add or remove |
| **3** | ★ marks the interface language; it can't be removed |
| **4** | The countries table |
| **5** | An unticked country — it is not offered in phone fields |
| **6** | The default country for a new phone field |

The 🌐 menu does not list every language the platform has — it lists **the ones
you chose**, up to **four**. The idea is that the menu stays short enough to be
useful.

- Click a language to **add** it; click again to **remove** it.
- The language you are currently reading is marked **★** and cannot be removed —
  switch away first.
- At four, the rest grey out. Remove one to make room.

**Removing a language doesn't delete anything.** It only leaves your menu, and
its copy is dropped from your browser.

### Which languages exist

Each language carries a **phase**: phase 1 is complete and reviewed, higher
phases are newer. A language only appears here once it is enabled
platform-wide, so what you see is already translated.

**A missing translation falls back to English** — one string at a time, not the
whole screen. So an occasional English label among translated ones is a gap in
that language, not a bug in your account. It is worth reporting; it is fixed
centrally and arrives without an update on your side.

## Countries

The countries table decides **which dial codes you can pick in a phone field** —
when adding a phone, adding a bot (agent), or anywhere a number is typed.

| Column | What it does |
|---|---|
| the tick | include this country in phone fields |
| **Country** | name and flag |
| **Code** | the dial code, e.g. `+972` |
| **Mother tongue** | the one language, besides English, the platform writes to that number in |
| **Default** | the one pre-selected in an empty phone field |

**At least one country must stay selected.** Clearing them all is refused and
the tab is flagged, because a phone field with no country can't validate a
number.

**The default country also changes how typing behaves.** With Israel as the
default, typing `0501234567` is understood as a local number and the leading
`0` is dropped — the number is stored as `972501234567`. Typing a number that
starts with another country's code is recognised on its own.

Each country knows how many digits a valid number has, so a number that is too
short or too long is caught in the field rather than at send time.

## Mother tongue — what the recipient gets

Every country has **one mother tongue**: Israel → Hebrew, Germany → German,
the United States and the United Kingdom → English.

This matters in exactly one place, and it is not about you: the platform's own
messages to an outside number — **the first PING message** and the
**unsubscribe confirmation** ([Chapter 23](23-unwanted.md)) — are sent in
**English plus the mother tongue of that number's prefix**. A number starting
`+972` is written to in English and Hebrew; `+49` in English and German.

If the prefix belongs to no enabled country, or its mother tongue is English,
the message is English only.

## One guess, three defaults

**The platform looks your location up once, from your IP address, and uses
that one answer in three places.** It is a city-level lookup against a
geolocation database — country and city, nothing you typed, no permission
prompt, no GPS.

| What it seeds | Where it lands |
|---|---|
| **Your interface language** | the mother tongue of that country, before you have chosen one |
| **Your default country** | the dial code a phone field opens on, and how a local number is read |
| **Your rest zone** | the city and time zone the Shabbat and holiday calendar is taken from ([Chapter 26](26-rest.md)) |

**All three are a starting point, not a setting.** The moment you choose for
yourself — a language from the 🌐 menu, a default country in the table above,
a city in 💤 Rest — your choice is stored and the guess stops applying. That is
why the rest tab has a **Detect again** button at all: the guess is only ever
made for you once.

**The lookup is cached**, so it does not happen on every page.

## When you are not signed in

The sign-in and landing pages also have the 🌐 menu, with two entries: English,
and the mother tongue of **the country you appear to be in** — the same lookup
as above.

**Signed out, the guess is not saved anywhere.** It changes what you are
reading and nothing else: no account, no `localStorage` entry. A language you
pick by hand *is* remembered, and from then on the guess is skipped entirely.

If the country cannot be determined, English. Nothing breaks either way, and
your own choice replaces the guess as soon as you sign in.

## Common questions

**I changed language and one screen is still in English.**
That string has no translation in that language yet. Report it — the fix is
central and you will get it without doing anything.

**A colleague sees the app in a different language.**
The choice is per account, not per company.

**I can't find my country in a phone field.**
It isn't selected in the 🌍 tab, or the platform hasn't enabled it yet. Select
it there first.

**The layout is mirrored.**
Hebrew or Arabic is the interface language. Switch to English or Russian.

**A bot (agent) got a message in the wrong language.**
That follows the *number's* prefix, not your interface language — see
*Mother tongue* above.

---

**Next:** [When someone asks to stop](23-unwanted.md)
