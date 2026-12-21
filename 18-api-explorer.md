---
id: 18-api-explorer
title: The API Explorer console
label: API Explorer
terms: ["api", "token", "console", "endpoint"]
screen: screen-api
url: /api
two_fa: tab-hidden
keywords:
  - API
  - API explorer
  - console
  - try an endpoint
  - token
  - curl
  - copy as curl
  - request
  - response
  - API button missing
related:
  - 19-api-reference
  - 14-settings
actions:
  - id: send-api-request
    description: Show where to send a request
    screen: screen-api
    target: api-send
    type: navigate-highlight
  - id: find-api-token
    description: Show the session token
    screen: screen-api
    target: api-token
    type: navigate-highlight
  - id: read-api-response
    description: Show the response panel
    screen: screen-api
    target: api-response
    type: navigate-highlight
---
# 18. API Explorer

**How to get there:** **Top bar → API** (it sits beside Executions).

**URL:** [grossman.bot/api](https://grossman.bot/api)

> **The API is also a plan feature** — on a plan without it there is no API
> button whatever your verification status ([Chapter 25](25-plans.md)).

> **The API button only appears after two-step verification.** Until your
> mobile number is verified there is no API button in the top bar, and opening
> [/api](https://grossman.bot/api) directly sends you back to the phone list.
> Verify in [Settings → 🔐](https://grossman.bot/settings/2fa) and the button
> appears — see [Chapter 14](14-settings.md).

The console sends **real requests signed with your own login**, which is why
it is behind verification and the rest of the app is not. Everything it can do,
an unverified account could otherwise do without ever proving it owns a phone
number.

![The API console](img/screen-api.svg)

| # | What it is |
|---|---|
| **1** | Your session token — the console signs requests as you |
| **2** | Endpoints grouped by tag |
| **3** | The method, colour-coded |
| **4** | Send — this is a real request against your own data |
| **5** | The real response |

## What it is

A built-in console for the ScenarioBot API — the same idea as Swagger UI, inside
the product. It lists every endpoint the backend offers, lets you fill in the
values, and sends a **real request** signed with your own login.

It's aimed at developers and at support: when something looks wrong in the
interface, this is where you check what the server actually returns.

## The screen

**One column, not two.** The whole API is a list of collapsible groups, and an
endpoint opens **in place** inside its group rather than in a panel beside it.
Each group heading carries the area's name, its description, and **how many
endpoints are in it**, so you can see the shape of the API before opening
anything.

The groups come from the specification itself, so the list grows as the API
does. At the time of writing there are fifteen, and they map onto the chapters
you already know:

| Group | What is in it |
|---|---|
| `phones` · `phone-contacts` | the phones and what is attached to them |
| `contacts` · `bot-profile` | bots (agents), and the role and domain of each |
| `scenarios` · `templates` | what a call is made of |
| `schedules` · `executions` | what makes calls happen |
| `messages` · `notifications` | what came out of them |
| `rest-policy` · `i18n` | the settings behind the 💤 and 🌍 tabs |
| `regex-ai` · `ai` | the model-backed helpers |
| *(untagged)* | `/`, `/health`, `/whoami` |

Each entry shows its method as a coloured pill:

| Pill | Meaning |
|---|---|
| **GET** (blue) | read something |
| **POST** (green) | create or perform an action |
| **PUT** (orange) | replace something whole |
| **PATCH** (turquoise) | change part of something |
| **DELETE** (red) | remove something |

Open one and you get up to four sections: path parameters, query parameters,
request body, and the response.

**Everything is documented in place.** Each endpoint shows what it does, each
parameter shows what it's for, and the fields of a request body are listed
underneath the editor with their type, whether they're required, and their
default. A red **\*** marks a required field.

**The filter is wider than it looks.** It matches the method, the path, the
summary, the description and the group — all five. So `cron` finds the
schedule endpoints though the word is in none of their paths, and `delete`
finds every destructive endpoint at once, which is a useful thing to look at
before you start.

**Top right** — **Authorized** in green with a padlock, or **Not authorized**
in red. The token itself is not shown; beside the badge is a button that
copies it.

## Sending a request

1. Pick an endpoint on the left.
2. Fill in **path parameters** — the `{phone_id}` style values. All of them are
   required; the screen won't send until each has a value.
3. Adjust **query parameters** if you want. They're pre-filled with the server's
   own defaults, and anything left blank is simply not sent.
4. For POST and PATCH, the **body** is pre-filled with a skeleton of the right
   shape. Fill in what you need and delete what you don't.
5. **Send.**

The response shows the **status code**, whether it succeeded, **how long it
took in milliseconds**, the **response headers**, and the body —
pretty-printed when it's JSON, raw otherwise.

The timing is measured in your browser, so it is the round trip as you
experienced it, not the server's own processing time.

## Reading the result

| What you see | Meaning |
|---|---|
| **200** | worked |
| **422** | your input didn't validate — the body says which field |
| **401 / 403** | not signed in, or not allowed |
| **404** | no such record |
| **500** | the server failed — worth reporting |
| **status 0** | the request never reached the server at all |

**Status 0 is the odd one.** It isn't an HTTP code; it means the browser
couldn't make the call — usually a network problem or a CORS restriction. The
panel adds a hint when this happens.

## The curl command

**It is shown on the screen, not only copied.** Every open endpoint displays
the exact `curl` for what you have filled in, and a button copies it.

⚠️ **It contains your login token in full, in both places.** It has to, or it
wouldn't work — but that means two different accidents:

- a curl **pasted** into a ticket, an email or a group chat hands over your
  session
- a **screenshot** of this screen does the same, and is easier to do without
  noticing

Strip the `Authorization` line before sharing either. The same applies to the
**copy token** button at the top: what it puts on your clipboard is the bearer
token itself, with nothing around it to make it look dangerous.

## Careful

**These are real requests against real data.** There's no sandbox and no
dry-run. `DELETE /api/phones/{phone_id}` on this screen deletes the phone, with
no confirmation dialog.

Read-only exploring is safe: stick to **GET**, and to `/health` and `/whoami`
when you just want to check the connection.

## Useful first calls

| Endpoint | Tells you |
|---|---|
| `GET /health` | the backend is up |
| `GET /whoami` | your token is valid and which account it belongs to |
| `GET /api/phones/` | every phone on your account, with its real stored state |
| `GET /api/contacts?phone_id=…` | whether a bot (agent) really is linked |

That third one is the quickest way to settle "the interface says disconnected
but the phone looks fine" — it shows what the database actually holds.

---

**Next:** [API reference](19-api-reference.md) — what each endpoint does
