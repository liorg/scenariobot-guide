---
id: 14-settings
title: Settings, two-step verification and notifications
label: Settings
terms: ["settings", "profile", "avatar", "2fa", "two-step", "verification", "notification"]
screen:
  - screen-settings
  - screen-notifications
  - screen-user-menu
url: /settings
keywords:
  - settings
  - profile
  - personal details
  - two-step verification
  - 2FA
  - OTP
  - verify number
  - dark mode
  - light mode
  - notifications
  - email alerts
  - advanced
related:
  - 02-signing-in
  - 18-api-explorer
  - 20-rented-phones
  - 15-tips
actions:
  - id: open-two-step-verification
    description: Open two-step verification
    screen: screen-settings
    target: settings-tab-two-step
    type: navigate-highlight
    api: two_factor_status_retrieve
  - id: open-trusted-domains
    description: Open trusted domains and email notifications
    screen: screen-settings
    target: settings-tab-advanced
    type: navigate-highlight
    api: auth_settings_retrieve
  - id: edit-personal-details
    description: Open personal details
    screen: screen-settings
    target: settings-tab-personal
    type: navigate-highlight
    api: auth_settings_retrieve
  - id: change-avatar
    description: Show where to upload a picture
    screen: screen-settings
    target: settings-avatar
    type: navigate-highlight
    api: auth_avatar_upload
  - id: save-settings
    description: Show the Save button
    screen: screen-settings
    target: settings-save
    type: navigate-highlight
    api: auth_settings_update
---
# 14. Settings and account

**How to get there:** the **⚙️** button in the top bar, near your avatar.
Settings opens as a dialog over the screen you were on; **✕** or **Cancel**
closes it.

**URL:** [grossman.bot/settings](https://grossman.bot/settings)

![The settings dialog](img/screen-settings.svg)

| # | Component | What it is |
|---|---|---|
| **1** | Title bar | Settings opens over the screen you were on; **✕** closes it |
| **2** | The tabs | they run **down the side**, not across the top — eight of them |
| **3** | Alert dot | an orange dot marks a tab that needs attention |
| **4** | Avatar | click it to change the photo |
| **5** | Package | read-only — **Change plan** beside it opens the 💎 Plan tab |
| **6** | Save changes | one button for the whole dialog |

> **In somebody else's application almost all of this is read-only**, and a
> line at the top of the dialog says so. **The only thing you can change there
> is your own name.** Plan, billing, rental credit, rest policy, two-step
> verification and language all belong to your own application — switch to it
> and the dialog is yours again ([Chapter 27](27-team.md#settings-when-you-are-a-member)).
>
> The **application's name**, which members see in the picker and the top bar,
> is the owner's to set here.

Settings has **eight tabs**, listed down the side of the dialog. Four of them
have a chapter of their own — 💎 **Plan** and 💳 **Billing** in
[Chapter 25](25-plans.md), 📱 **Rental credit** in
[Chapter 20](20-rented-phones.md#your-rental-credit), 🌍 **Language &
countries** in [Chapter 22](22-languages.md), 💤 **Rest** in
[Chapter 26](26-rest.md). Each tab has its own address, so you can link
straight to one:

| Tab | URL | What's in it |
|---|---|---|
| 👤 **Personal details** | [/settings/personal](https://grossman.bot/settings/personal) | name, email, avatar, language, package |
| 📱 **Rental credit** | [/settings/rent-budget](https://grossman.bot/settings/rent-budget) | what is left to spend on rentals, and topping it up |
| 💤 **Rest** | [/settings/rest](https://grossman.bot/settings/rest) | when the bot must not talk to a human agent |
| 🔐 **Two-step verification** | [/settings/2fa](https://grossman.bot/settings/2fa) | your mobile number and the WhatsApp code |
| ⚙️ **Advanced** | [/settings/advanced](https://grossman.bot/settings/advanced) | trusted domain, email notifications |

**💳 Billing and 📱 Rental credit are two different pockets.** The bill is your
plan, paid after the month; the credit is for rentals, paid before the minute.
Money in one is never money in the other
([Chapter 20](20-rented-phones.md#your-rental-credit)).

**Five of the eight tabs can show an orange dot**, and each has its own
reason:

| Tab | The dot is on while… |
|---|---|
| 💳 **Billing** | there is a balance due |
| 📱 **Rental credit** | the credit is low, or gone |
| 🌍 **Language & countries** | no country is selected — the list may not be empty |
| 🔐 **Two-step verification** | your number is not verified |
| ⚙️ **Advanced** | a trusted domain is not valid |

**🔐 lights up the moment you change the number, before you save.** The tab
counts you as verified only while the number in the field is the one that was
verified — edit a digit and the dot is back, because that number has not been
confirmed by anybody.

**One Save for the whole dialog — with one exception.** **Save changes** at the
bottom saves every tab together, so you can set your name, add a domain and
change your languages in one go. The exception is **💤 Rest**: standing on
that tab, Save saves **the rest policy only** and nothing else on the dialog.
Finish your other edits from another tab.

**Save refuses rather than guesses, and takes you to the problem.** A domain
that does not parse sends you to ⚙️ with the reason; an empty country list
sends you to 🌍 with *Select at least one country*. Nothing is written until
both are right.

**A domain you typed but never pressed + on is still saved.** Leaving it in the
box is treated as meaning it, not as abandoning it — so it will not quietly
disappear when you press Save.

The verification code is the other thing that does not wait for Save: it takes
effect the moment it is accepted.

---

## 👤 Personal details

| Field | Notes |
|---|---|
| **Full name** | shown in the top bar and used in the WhatsApp code message |
| **Email** | **read-only** — it is your sign-in identity, so it cannot be changed here |
| **Avatar** | click the circle to pick an image; it uploads immediately and the circle shows your initials until it finishes |
| **Language** | the interface language — the 🌍 tab decides which ones are on offer ([Chapter 22](22-languages.md)) |
| **Package** | your plan's name — **read-only here**; **Change plan** beside it opens the 💎 Plan tab ([Chapter 25](25-plans.md)) |

**The language preview is live.** Pick a language and the dialog's own labels
switch at once, before you save, so you can see what you are choosing. The rest
of the app follows **after you press Save**.

Hebrew and Arabic flip the whole layout to right-to-left.

---

## 🔐 Two-step verification

**You need this.** Until your mobile number is verified you cannot
[add a phone](03-phones.md) or [create a schedule](09-schedules.md), and an
orange banner sits at the top of every screen. The banner cannot be dismissed —
it is a requirement, not a hint. Pressing **Verify now** on it brings you here.

### How to verify

1. **Type your mobile number** in the field. The dial code is a dropdown of
   its own — the countries you picked in 🌍 ([Chapter 22](22-languages.md))
   — and you type only the national part beside it. An Israeli number works in
   the familiar form: `054-123-4567` becomes `+972 54 123 4567` on its own.
2. Press **Verify**.
3. **A WhatsApp message arrives** with a six-digit code. It comes from the
   platform's own WhatsApp number, not from one of your phones.
4. **Type the code** into the six boxes. You do not have to press anything —
   the code is checked as soon as the sixth digit lands. Pasting the whole code
   works too; it fills all six boxes at once.
5. The banner disappears and the tab shows **✓ Verified** with the date.

### What can go wrong

| Message | What it means |
|---|---|
| **Add a mobile number first** | the field is empty or too short |
| **Please wait Ns before requesting a new code** | codes are a minute apart — the **Resend** button counts down |
| **Too many codes. Try again in Ns** | five codes an hour is the limit |
| **Wrong code (N attempts left)** | five tries per code, then you need a new one |
| **The code has expired** | a code lasts **7 minutes**; press **Resend** |
| **Too many attempts** | press **Resend** for a fresh code |
| **The mobile number changed** | you edited the number after the code was sent — press **Verify** again |
| **Could not send the code over WhatsApp** | the sending service could not reach WhatsApp; try again shortly |

**The code may take a few seconds.** The button shows progress for up to eight
seconds and then opens the boxes anyway — if the message has not arrived yet it
usually will within a few more seconds. Only "could not send" means it is not
coming.

### It has to be your own number, not a bot's

**The number you verify cannot be one of your own bot phones.** The platform
refuses it in both directions:

| What you try | What happens |
|---|---|
| verify a number you already added as a bot phone | refused — *This number is one of your bot phones* |
| add your verified mobile as a bot phone | refused — *This number is your two-step verification mobile* |

The reason is simple: a bot phone is automated, and the code arrives as a
WhatsApp message on that phone. If the two were the same number, the automation
could read its own verification code and the check would prove nothing.

So use a real personal handset — the one in your pocket — and keep the bot
numbers for bots. One verified mobile per account.

### Changing your number un-verifies it

Saving a **different** mobile number resets verification: the banner comes back
and you verify the new number. That is the whole point — verification says *this
person can be reached on this number*, so a new number is a new claim.

Reformatting the same number is not a change. `0541234567`, `972541234567` and
`+972-54-123-4567` are the same number, and saving one over another resets
nothing.

### Where the code comes from

The code is sent as an approved WhatsApp **template message** over the
platform's Cloud API connection — the same connection used for the phone health
checks. It is not sent from any of your own phones, so verification works
before you have added a single phone.

---

## ⚙️ Advanced

### Trusted domains

The domains your **scenario code is allowed to call**. A `fetch` in a code step
to anywhere else is refused when you save the scenario
([Chapter 06](06-components.md#the-domain-has-to-be-approved-first)). Leave it
empty if none of your scenarios call out.

**A domain is checked before it is accepted.** Saving does not simply store what
you typed — the platform resolves the domain and completes a TLS handshake with
it. It is accepted only if all of this holds:

| Requirement | Rejected with |
|---|---|
| `https`, port 443 | *https only* · *only port 443 is allowed* |
| a real domain, not an IP | *ip addresses are not allowed — use a domain* |
| no `user:pass@` in the URL | *credentials in url are not allowed* |
| not internal — `localhost`, `.local`, `.internal`, `.lan`, `.home`, `.corp`, `.intranet` | *internal domains are not allowed* |
| resolves to **public** addresses only | *domain resolves to a non-public address* |
| answers on 443 with a valid certificate | *certificate invalid* · *connection to port 443 failed* |
| that certificate has **more than 7 days** left | *certificate expires too soon* |

So the save can fail for reasons that are nothing to do with typing — a
certificate about to lapse, or DNS pointing somewhere private. The message says
which.

Things worth knowing:

- Type or paste the **URL** — `https://api.example.com`. It is the address that
  is checked, and only the domain part is stored.
- **Up to twenty** domains.
- **It is all or nothing.** If any domain in the list fails its check, the save
  is rejected whole — *Some domains failed verification; nothing was saved* —
  and each failing domain is marked with its own reason. Fix or remove them and
  save again.
- A saved domain shows **who issued its certificate and when it expires** —
  *Sectigo Limited · valid until 1/26/2027*. That is the check's own result,
  kept where you can see it coming.
- **Each host is separate.** `api.example.com` does not cover
  `sub.api.example.com`; add both if you call both.
- **Up to 20 domains** per account.
- **All or nothing.** If you change the list and one entry fails, nothing is
  saved — fix it and save again. Every failure is listed at once, not one at a
  time.
- Removing a domain from the list **revokes** it, and the next save of any
  scenario that calls it will fail. Check your scenarios before removing one.

### Email notifications

| Toggle | Effect |
|---|---|
| **Send notifications by email** | off by default. On, you get notifications by email as well as in the bell |
| **Errors only** | appears when the first toggle is on. **On by default** — only failures reach your inbox, **except 📢 System notifications, which are always emailed** |

With **Errors only** off you get an email for every notification, including the
successful calls.

**Emails arrive as a digest.** A run against twenty phones is one email listing
them, not twenty emails. They go to your account's email address — the one shown
on the Personal tab — in your chosen language, with times in your own timezone.

If you expected an email and did not get one, the usual reasons are: email
notifications are off, **Errors only** is on and the notification was a success,
or there is no email address on the account.

**📢 System is the exception to all of this.** Rentals and the daily
health check write at that level, and it is emailed whatever the toggles say,
with a 📢 at the front of the subject. It is reserved for the two things
you cannot afford to read about late: your money and your phones.

---

## 💤 Rest

**When the bot must not talk to a human agent** — Shabbat and holidays, or a
weekly weekend. The whole tab is [Chapter 26](26-rest.md); what matters here is
that it lives in this dialog and is saved by this dialog's **Save**, like the
other tabs.

Two things people miss:

- **It does nothing until a mode is chosen.** The default is *No rest*.
- **It only ever affects a hand-off to a human agent.** AI agents and plain
  bots are untouched.

The 🕯 or 💤 icon in the top bar, next to the AI badge, is this tab's status and
opens it.

## Light and dark mode

The **🌙 / ☀️** button in the top bar, beside the language switcher, switches
between the two themes.

- **Light** is the default.
- Your choice is **remembered on this browser** — it survives signing out and
  coming back.
- It is per browser, not per account. Switching to dark on your laptop does not
  change it on your phone.

**The page reloads when you switch.** That is expected and nothing is lost:
the address bar holds the screen you were on, so you come back to exactly the
same place. Unsaved text in a form is the one thing that does not survive, so
switch before you start typing, not during.

Scrollbars, dropdowns and date pickers follow the theme too, since the browser
is told which mode the page is in.

## Elsewhere in the top bar

| Control | Where | What it does |
|---|---|---|
| **🔔 Notifications** | top bar | the notification bell — see below |
| **AI** | top bar | the assistant: ask a question, or build a scenario with it ([Chapter 28](28-ai-assistant.md)). Grey means the AI is off right now |
| **🌙 / ☀️ theme** | top bar | light or dark — see above |
| **Language switcher** | top bar | the languages you picked in 🌍 — **your choice is remembered**, and Hebrew and Arabic flip the layout right-to-left ([Chapter 22](22-languages.md)) |
| **❓ Help** | **in the avatar menu**, with Settings and Logout | opens this guide in a dialog |
| **Your avatar** | top bar | opens the account menu |
| **Version number** | far end, small grey text | useful when reporting a problem |

### The avatar menu

Your name, email and four items:

| Item | Opens |
|---|---|
| **⚙️ Settings** | this chapter's screen |
| **❓ Help** | the guide, in a dialog over whatever you were doing |
| **Privacy policy** | the policy, in a dialog |
| **Logout** | signs you out |

Help used to sit in the top bar as its own **❓** button. It moved into this
menu — same guide, one click further in.

### The Help dialog

It shows the guide itself, with a **searchable index of topics** down the side,
grouped into Getting started · Everyday use · Reference · Troubleshooting. The
support contacts — WhatsApp and email — are at the bottom of that list.

**↗ Open in a new tab** gives you the chapter as a full page, which is the one
to use when you want it beside the app rather than over it.

A link of the form `grossman.bot/guide/<chapter>` opens this dialog on that
chapter when you are signed in, and goes straight to the guide site when you
are not.

## Notifications

![The notifications panel](img/screen-notifications.svg)

| # | What it is |
|---|---|
| **1** | How many are unread |
| **2** | An unread one is tinted, and a click marks it read |
| **3** | The level · whether it was emailed · unread · who raised it |
| **4** | ℹ️ info · ✅ success · ⚠️ warning · 🔴 error · 📢 system |
| **5** | **Clear all** — it asks first, and cannot be undone |

**The last chip on a row says who raised it**, and it is the quickest way to
read the list: `canary` is the daily health check
([Chapter 03](03-phones.md#the-daily-health-check)), `billing` is money, and a
call writes its own.

**📤 Sent / 📭 Not sent is about email, not WhatsApp.** It tells you whether
that notification also went to your inbox, which depends on the toggles in
⚙️ Advanced — so a row marked *Not sent* is one only you, here, have seen.

The bell collects things worth knowing about, and **every scenario that
finishes writes one** — whether it succeeded or not.

| Outcome | Shown as |
|---|---|
| finished cleanly | ✅ success |
| finished, but some replies didn't match | ⚠️ warning |
| failed | ❌ error |
| cancelled | ℹ️ info |
| expired, or timed out | ⚠️ warning |

Each one names the bot (agent), how long the call took, how many messages were sent
and received, and how many didn't match. When something went wrong it also
names the **last step reached**, which is usually the first thing you want.

Clicking through takes you to that call ([Chapter 11](11-reading-a-call.md)).

A scenario that finishes cleanly but with mismatches is deliberately a
**warning, not a success** — it ran to the end, but not the way it was written.

### 📢 System — the level that ignores your settings

Four of the five levels are about how a call went. **System** is not: it is for
the platform telling you something about your money or your hardware, and it
behaves differently in three ways.

| | |
|---|---|
| **It is always emailed** | even with **Errors only** on. No toggle filters it |
| **It sorts to the top** | an unread System notification is first in the bell, whatever its time |
| **It is marked** | the row is tinted purple and labelled 📢 System, and the bell itself turns 📢 with a purple badge |

Two things raise it:

| Source | When |
|---|---|
| **rentals** | Shabbat or Yom Tov starts or ends, and a rental is stopped ([Chapter 20](20-rented-phones.md#system-notifications)) |
| **canary** | a phone fails the daily health check, or passes it again ([Chapter 03](03-phones.md#the-daily-health-check)) |

The canary ones are in English whatever your language, because they come from
the monitor rather than from the site.

**A stopped rental has nothing to click through to** — the phone isn't yours
by then.

## The account menu

Your initial at the end of the top bar opens it.

![The account menu](img/screen-user-menu.svg)

| # | What it is |
|---|---|
| **1** | Your initial, at the end of the top bar |
| **2** | Who you are signed in as — name and email |
| **3** | **Settings** — the same dialog as ⚙️, eight tabs |
| **4** | **Logout** — signs you out on this device |

Between them sit **Privacy Policy** and **Help**. There is nothing else in the
menu: it is four items, and the one you will use is Settings.

**With more than one application**, an **Applications** section is added at the
top of this menu, listing each one with what you may do in it. Picking one
reloads the page into that application ([Chapter 27](27-team.md)).

## Privacy policy

Linked in the footer of every page.

---

**Next:** [Tips for a reliable setup](15-tips.md)
