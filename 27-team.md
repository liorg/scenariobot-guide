---
id: 27-team
title: Working as a team
label: Team
terms: ["application", "workspace", "member", "invitation", "permission", "owner", "read only", "read and write"]
screen:
  - screen-app-picker
  - screen-members
url: /phones/members
keywords:
  - team
  - teams
  - work together
  - colleague
  - invite
  - invite a user
  - invitation
  - invitation expired
  - join
  - member
  - members
  - users
  - permission
  - permissions
  - role
  - owner
  - read only
  - read and write
  - cannot edit
  - button is greyed out
  - why can I not
  - "403"
  - application
  - applications
  - workspace
  - switch application
  - choose application
  - two applications
  - remove a user
  - deactivate
  - who changed this
  - edited by
related:
  - 02-signing-in
  - 14-settings
  - 25-plans
  - 03-phones
actions:
  - id: open-members
    description: Show the users of this application
    screen: screen-members
    target: mb-tab-3
    type: navigate-highlight
    api: member_list
  - id: invite-user
    description: Show where to invite someone
    screen: screen-members
    target: mb-invite
    type: navigate-highlight
    api: member_invite
  - id: change-member-role
    description: Show where to change what a user may do
    screen: screen-members
    target: mb-1-role
    type: navigate-highlight
    api: member_update
  - id: deactivate-member
    description: Show where to stop someone's access
    screen: screen-members
    target: mb-1-off
    type: navigate-highlight
    api: member_update
  - id: choose-application
    description: Show where to choose which application to work in
    screen: screen-app-picker
    target: ap-app-1
    type: navigate-highlight
    api: application_list
---
# 27. Working as a team

**How to get there:** **Phones → Users**, and the **Applications** section of
your profile menu.

**URL:** [`grossman.bot/phones/members`](https://grossman.bot/phones/members)

## An application is one person's world

Everything on the platform belongs to an **application** — sometimes called a
workspace. The phones, the bots, the scenarios, the schedules, the templates:
all of it sits inside one, and every application has exactly one **owner**.

**You get one when you sign up, and you own it.** You cannot be given a second
one and you cannot lose this one.

**You can also be a member of other people's applications**, with a different
permission in each. That is what this chapter is about.

**What a member creates belongs to the owner.** A scenario you write inside
somebody else's application is theirs: it counts against *their* plan, runs in
*their* timezone, and the bill goes to *them*
([Chapter 25](25-plans.md)). Nothing you make there follows you out.

## Three permissions

| | What it means |
|---|---|
| **Read only** | see everything, and chat with the bots. Change nothing |
| **Read & write** | also create, edit and delete bots, scenarios and schedules |
| **Owner** | everything, including the things below. One per application |

The dividing line is not "how much" but "which kind of thing". **Read & write
covers the work; the owner keeps the money and the hardware.**

| | Read only | Read & write | Owner |
|---|---|---|---|
| **Bots (agents)** — profile and type | view | add, edit, connect, deactivate | ✓ |
| **Scenarios** | view, export | create, edit, publish, delete, import | ✓ |
| **Schedules** | view | create, edit, run, delete | ✓ |
| **Parallel executions** | view | create, run, stop, delete | ✓ |
| **Calls and messages** | view, record, send text and an opening template | the same | ✓ |
| **Notifications** | view | mark read, delete | ✓ |
| **A bot's own rest policy** | view | change | ✓ |
| **Templates** | view | view | create, edit, publish, delete |
| **Phones** | view | view | add, connect, disconnect, edit, delete |
| **A phone's Mail and SMS** | — | — | ✓ |
| **Rentals and rental credit** | — | — | ✓ |
| **Plan** | view | view | change |
| **Billing and payment** | — | — | ✓ |
| **The account's rest policy** | view | view | change |
| **Application name** | view | view | change |
| **Users and invitations** | — | — | ✓ |
| **API console** | — | — | ✓ |
| **Personal settings** | own name only | own name only | all of them |

Two of those rows surprise people:

**Templates are owner-only, even for Read & write.** A template is submitted to
WhatsApp under the owner's business account, and a rejected one counts against
them ([Chapter 08](08-templates.md)). A member can use the published ones in a
scenario; they cannot create one.

**So are phones.** A member works *on* the phones that are there. Adding,
connecting and deleting them is the owner's, because a phone is a plan slot and
a rental is money ([Chapter 03](03-phones.md)).

### What a member may send

A member can chat with the application's bots, and that is the limit.
**Messages go only to bots that already exist here** — never to a number typed
in freely, and never to anyone who asked to be left alone
([Chapter 23](23-unwanted.md)). There is no route through a colleague's account
to the thing an account is not allowed to do.

### Notifications are shared, including deletes

The bell is the application's, not yours. **If you delete a notification it is
gone for everybody**, which is worth knowing before you tidy up
([Chapter 14](14-settings.md#notifications)).

### The screen only hides; the server refuses

Everything above is enforced on the server. What the interface does is hide
buttons you could not use anyway — a courtesy, not the lock. Going around it
with the API returns **403 `APPLICATION_ROLE`**.

**Your permission is read fresh on every request**, so a change — or a
deactivation — takes effect on the next thing you click, with no need to sign
out and in.

## Choosing which application you are in

![Choosing an application](img/screen-app-picker.svg)

| # | What it is |
|---|---|
| **1** | How many you belong to — with one, there is no question to ask |
| **2** | The account itself, not an application |
| **3** | Your own — you are always its Owner |
| **4** | Somebody else's — the badge is what you may do in it |
| **5** | Per browser tab, so two tabs can be two applications |

**With one application you never see this screen.** It appears after signing in
only when you belong to more than one, and then again from **Applications** in
your profile menu whenever you want to move.

**The choice belongs to the browser tab, not to you.** Open a second tab and
you can work in two applications side by side without them mixing. Close the
tab and the choice is gone — which is also why a colleague who sits down at
your computer and signs in gets asked afresh rather than inheriting yours.

Switching from the menu **reloads the page on purpose**. Nothing of the
previous application — no list, no half-finished poll, no answer still in
flight — is allowed to survive into the next one.

**If your access is removed while you are working in it**, the next request
fails, you are returned to your own application, and a line tells you that you
no longer have access to that one. Nothing is lost; it was never yours.

> **Two-step verification is only ever about your own application.** The gated
> things — the API console, rented phones — are the owner's anyway, so a member
> is never asked to verify a mobile in order to work in somebody else's
> application ([Chapter 14](14-settings.md#-two-step-verification)).

## Users and invitations

The **Users** tab sits beside My Phones, Scenarios and Templates — **and only
the owner can see it at all.**

![The Users tab](img/screen-members.svg)

| # | What it is |
|---|---|
| **1** | The Users tab — the owner is the only one who sees it |
| **2** | **Invite user** — the link lasts 7 days |
| **3** | A member's permission, changed here and in force at once |
| **4** | Deactivated — still listed, nothing deleted |
| **5** | **Activate** puts them back |
| **6** | An invitation nobody has accepted yet |
| **7** | Send it again, or cancel it and the link dies |

Members and invitations share one table, searched and paged by the server. The
status column tells you which stage each row is at:

| Status | Meaning |
|---|---|
| **Active** | a member, working now |
| **Inactive** | deactivated — no access, still listed |
| **Invited** | emailed, not yet accepted |
| **Link expired** | the 7 days ran out. **Send again** issues a fresh one |
| **Email not sent** | the invitation was saved but the mail failed. Try **Send again** |

### Inviting

Give an email address and a permission, and the invitation goes out in English
through email. The dialog explains each permission in a line, so you are not
choosing between numbers.

**The link lasts 7 days, works once, and only for that address.** Someone
forwarding it to a colleague achieves nothing.

What happens next depends on whether they already have an account:

- **They do** — they sign in and press **Join**.
- **They don't** — they choose a name and a password on the invitation page and
  are in immediately. **No password is ever emailed.**
- **They are signed in as somebody else** — the page says so and offers to sign
  them out, rather than quietly joining the wrong account.

There are limits, and they are about mail rather than about people: a minute
between sends, five sends per invitation, and thirty new invitations a day.

### Removing someone

**Deactivate**, not delete. Access stops immediately, nothing they made is
touched, and they stay in the list as **Inactive** so you can see they were
here. **Activate** puts them back.

That is deliberate: a scenario written by somebody who has left still has to
work, and still has to show who wrote it.

## Who changed what

With more than one person in an application, "it used to work" needs an
author. Phones, bots, scenarios, schedules, templates, the rest policy, the
application itself and the member list all record **who last changed them and
when**. Bots, scenarios and schedules show it on the screen as **Edited by**.

Deletions, messages, invitations and parallel-execution runs go to an activity
log instead, because there is no row left to carry the note.

A rest policy keeps a fuller record than that — every change, not just the last
([Chapter 26](26-rest.md#change-history)).

## Settings, when you are a member

In somebody else's application the settings dialog is almost entirely read-only
for you, and it says so at the top. **The one thing you can change is your own
name** — it is yours, not theirs, and it is what their Edited by will show.

Everything else — plan, billing, rental credit, rest policy, two-step
verification, language — belongs to your own application. Switch to it and the
dialog is yours again.

**The application's name** is the owner's to change, in their settings. It is
the name every member sees in the picker and in the top bar, so it is worth
making it the name of the business rather than the default.

## Common questions

**A button I used yesterday is greyed out.** Check which application the top
bar is showing. If it is somebody else's, you have that application's
permission, not your own.

**I am Read & write but cannot add a phone.** Phones, templates, rentals and
billing are the owner's whatever your permission is. Ask them.

**Someone deleted my notification.** Notifications belong to the application;
anybody who can mark them read can delete them, for everybody.

**I invited someone and they never got the email.** The row says **Email not
sent** if the send itself failed — press **Send again**. If it says **Invited**,
the mail went; have them check spam, and remember the link is only good for
7 days.

**Can I move a scenario to my own application?** Export it and import it there
([Chapter 05](05-scenarios.md#export-and-import)). It does not move by itself,
because it was never yours.

---

**Next:** [Settings](14-settings.md) · [Your plan and the bill](25-plans.md)
