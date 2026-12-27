---
id: 02-signing-in
title: Signing in and creating an account
label: Signing in
terms: ["login", "log in", "sign in", "sign up", "account", "register", "password", "magic link", "last used"]
screen: screen-login
url: /
keywords:
  - sign in
  - log in
  - login
  - password
  - forgot password
  - reset password
  - create account
  - sign up
  - sign out
  - privacy policy
  - last used
  - invited
  - choose application after sign in
related:
  - 14-settings
  - 03-phones
actions:
  - id: sign-in
    description: Show where to sign in
    screen: screen-login
    target: lg-email
    type: navigate-highlight
  - id: sign-in-submit
    description: Show the Sign in button
    screen: screen-login
    target: lg-submit
    type: navigate-highlight
  - id: sign-in-with-google
    description: Show sign-in with Google or GitHub
    screen: screen-login
    target: lg-google
    type: navigate-highlight
---
# 02. Signing in

**How to get there:** open the site. If you're not signed in you land here
automatically.

**URL:** [grossman.bot/](https://grossman.bot/)

![Signing in](img/screen-login.svg)

| # | What it is |
|---|---|
| **1** | Email and password, or a provider below |
| **2** | Sign in |
| **3** | Google and GitHub sign-in — same account either way |
| **4** | First sign-in creates the account |
| **5** | **Last used** — how you signed in last time on this browser |

## First screen

Signed out, you see the landing page with a **Log in** button. Pressing it opens
the sign-in form.

## Signing in

**The form has three tabs** — **Log in**, **Sign up** and **Reset password** —
and they share the same email box, so switching tabs doesn't make you retype
it.

On the Log in tab there are three ways in:

- **Email and password.**
- **A magic link** — leave the password box empty and you get a sign-in link by
  email, valid for 60 minutes. **The button tells you which you're about to
  do**: it reads *Send magic link* while the password box is empty and changes
  to *Log in* as soon as you type into it.
- **Google or GitHub** — the two buttons below the divider.

**A Last used badge** marks the button this browser signed in with last time,
so you don't have to remember which of the three you used. It is stored in this
browser only and holds **the method alone** — `google`, `github` or `email`,
with no address and no name — so a shared computer gives nothing away. It
moves only after a sign-in that worked: a wrong password or a cancelled Google
screen leaves it where it was. A magic link opened in a different browser does
not update it, because the badge belongs to the browser that gets the
session.

**Passwords are at least six characters**, checked before anything is sent.

**The email arrives in your interface language.** Magic links, confirmations
and reset links are all sent in the language the site is showing you, which on
a signed-out browser is the one guessed from your location
([Chapter 22](22-languages.md)). Switch the language before you ask for the
link if you want it in another one.

### Signing in with GitHub

Press **GitHub** and approve the access request. GitHub asks for your profile
and your email address; the email is needed because an account here is
identified by it, and GitHub does not share it otherwise if you have hidden it
on your profile.

If your GitHub profile has no display name, you appear under your GitHub
username until you set a name in Settings.

**The method you first signed up with is the one to keep using.** Signing in
with GitHub and with email are different routes into the same account only when
they carry the same address.

## New accounts

The **Sign up** tab asks for the password twice, and tells you if the two
don't match before it sends anything.

A new account confirms by email before first use. Signing up doesn't take you
into the app — it leaves you on a *check your email* screen. Until the
confirmation link is clicked, the password won't work, and trying it gives
*Please verify your email before logging in — check your inbox*. That message
is the signal that the account exists and the link is still sitting unopened.

Signing up with an address that already has an account says so plainly rather
than creating a second one.

## Forgotten password

**Reset password** is the third tab. Enter the address and you get an email
with a link; the link opens a screen where you set a new one and are then
signed in.

A wrong password on the Log in tab says *Invalid login credentials* without
saying which of the two was wrong — that is deliberate, and it means a typo in
the address looks the same as a wrong password.

## Signing out

**Logout** is at the far end of the top bar, next to your avatar.

## A brand-new account is held back until you verify

The first thing on a new account is an orange banner across the top:

> 🔓 **Two-step verification required**
> To add phones and create schedules, add your mobile number and verify it via
> WhatsApp.   **[ Verify now ]**

It is not advice. **+ Add Phone is greyed out** while the banner is up, and a
schedule saved without verification never fires
([Chapter 09](09-schedules.md#creating-one)). **Verify now** goes straight to
[Settings → 🔐](https://grossman.bot/settings/2fa) — one field, one code over
WhatsApp, and the banner is gone ([Chapter 14](14-settings.md)).

Until then the screen is honest about being empty: **0 Total Phones · 0 Active
· 0 Disconnected**, and the only tile is **+ Add Phone**, marked *Beta
version*, offering **✉ Email** and **💬 WhatsApp**.

## After signing in

You land on `/phones`. From there every screen has its own address — see
[the map](README.md#every-screen-has-an-address). If you open a saved link
while signed out, you are asked to sign in and then taken to it.

**If you were invited into someone else's application**, you belong to more than
one, so after signing in you are asked which one to work in — your own or the
one you were invited to. With a single application this question never comes
up. The choice, and how to change it later from **Applications** in the profile
menu, is in [Chapter 27](27-team.md#choosing-which-application-you-are-in).

## Privacy policy

Linked in the footer of every page, and reachable at `/privacy` without signing
in.

---

**Next:** [Connecting a phone](03-phones.md)
