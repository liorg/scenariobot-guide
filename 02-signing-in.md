---
id: 02-signing-in
title: Signing in and creating an account
label: Signing in
terms: ["login", "log in", "sign in", "sign up", "account", "register", "password"]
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

## First screen

Signed out, you see the landing page with a **Log in** button. Pressing it opens
the sign-in form.

## Signing in

Three ways, all on the same screen:

- **Email and password.**
- **A magic link** — leave the password box empty and you get a sign-in link by
  email, valid for 60 minutes.
- **Google or GitHub** — the two buttons below the divider.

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

A new account confirms by email before first use. Check the inbox for the
confirmation link — until it's clicked, the password won't work.

## Forgotten password

**Reset password** is on the login screen. You'll get an email with a link; the
link opens a screen where you set a new one and are then signed in.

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

## Privacy policy

Linked in the footer of every page, and reachable at `/privacy` without signing
in.

---

**Next:** [Connecting a phone](03-phones.md)
