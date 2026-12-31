---
id: 19-api-reference
title: API reference — every endpoint
label: API reference
keywords:
  - API reference
  - endpoints
  - openapi
  - REST
  - GET POST
  - auth
  - paging
  - resume
  - integration
related:
  - 18-api-explorer
  - 28-ai-assistant
actions:
  - id: try-endpoint-live
    description: Open the API console to try an endpoint
    screen: screen-api
    target: api-send
    type: navigate-highlight
---
# 19. API reference

**How to get there:** **Top bar → API** to try any of these live
([Chapter 18](18-api-explorer.md)), or read the document at
`https://api.grossman.bot/openapi.json`.

Spec version **2.0.0.62**. Every summary, description and field note below comes
from that document.

## Before anything else

**Authentication.** Send `Authorization: Bearer <token>`, your Supabase access
token. The document marks every operation that needs it (`SupabaseJWT`). The API
Explorer fills it in from your login, which is why there's no field for it
there. Open without a token: `/`, `/health`, the `i18n` texts, and the regex
assistant's `test` and `health`.

**Always your own data.** `api.grossman.bot` works on what belongs to the
signed-in user. Many operations list an `x-application-id` header; the product's
own screens use it to work inside another
[application](27-team.md). On `api.grossman.bot` it is ignored.

**The groups:** phones, phone-contacts, contacts, bot-profile, messages,
notifications, scenarios, schedules, templates, executions, rest-policy,
regex-ai, ai and i18n.

**422 means your input.** FastAPI returns a `detail` array naming the field, its
location and what was wrong. Some endpoints also use 422 deliberately to report
validation *issues* — publishing a scenario or a template does this.

**Some endpoints are internal.** They serve the product's own screens and are
not in the published document: signing in and account settings (`auth`), plans
and billing, rentals and their SMS, members and invitations, scenario calls, and
the AI assistant's chat. The ones useful for diagnosis are listed here, marked
*internal*.

---

## Auth

All under `/api/auth/`, and all *internal*: they are not on `api.grossman.bot`.

**The browser does not use these.** It signs in through supabase-js directly.
These exist for service clients, for scripts and for Postman, and they return
**the same Supabase access token** the browser holds — so a token obtained here
authenticates identically everywhere else in the API.

That is the single most important thing about this router, and it is stated at
the top of the file: it **does not mint its own JWT**.

| Endpoint | Does |
|---|---|
| `POST /google` | exchange a Google **ID token** for a Supabase session |
| `POST /login` | email and password |
| `POST /signup` | register; sends the verification email |
| `POST /forgot-password` | send reset instructions |
| `GET /settings` | your profile |
| `PUT /settings` | update name, mobile, language, trusted domain, email preferences |
| `POST /avatar` | upload an avatar image |
| `GET /me` | what the bearer token resolves to |
| `GET /health` | liveness; no auth |

### Login

```json
{ "email": "you@example.com", "password": "…" }     // password: min 6 chars
```

Returns `access_token`, `refresh_token`, `expires_in` and a small `user`
object. **Send it as `Authorization: Bearer <access_token>`.**

An account whose email is not verified is refused with **403**, distinct from
the **401** for wrong credentials.

### Google

Takes the Google **OIDC ID token** — the `id_token`, not an OAuth access token;
Supabase verifies its signature. `nonce` is required only if the ID token was
requested with one.

On first sign-in the user row is created and the Google profile picture is
copied into storage. A picture that fails to download is not fatal: the
original Google URL is kept, so a storage outage never blocks a login.

### Signup

```json
{ "email": "…", "password": "…", "name": "Dana", "lang": "he" }
```

Returns a message, not a token — the address has to be confirmed first. An
address that already exists comes back as 400.

### Forgot password

**Always returns the same message**, whether or not the address exists. That is
deliberate: the endpoint cannot be used to find out who has an account.

### Settings

`PUT /settings` accepts exactly three fields — `full_name`, `mobile`, `lang` —
and only those. Two are **deliberately missing**:

- **`package_type`** is a billing field. Accepting it would let any caller
  upgrade their own plan with a PUT.
- **`avatar`** is writable only through `POST /auth/avatar`, so the stored URL
  is always one this backend uploaded, never an arbitrary URL from a client.

Sending them anyway does nothing — the update is built from the model, not from
the raw body.

`GET /settings` returns both `name` and `full_name` with the same value; the
second is kept for the existing UI.

The Settings screen sends six fields:

```json
{ "full_name": "Dana", "mobile": "0541234567", "lang": "he",
  "trusted_domain": "example.com", "notify_email": true,
  "notify_errors_only": true }
```

`trusted_domain` accepts a bare domain or a `*.` wildcard, and `""` clears it.
`notify_errors_only` means *only* `error`, `critical` and `fatal`
notifications are emailed.

Saving a **different** `mobile` resets two-step verification — see below.

### Two-step verification

| Endpoint | Does |
|---|---|
| `POST /settings/2fa/request` | sends a six-digit code to the stored mobile over WhatsApp |
| `POST /settings/2fa/verify` | `{ "code": "123456" }` |
| `GET /settings/2fa/status` | `verified`, `verified_at`, `mobile_set`, `ttl_sec`, `resend_sec` |

**Request has three success-ish outcomes, and the status code is the
difference:**

| Code | Meaning | What a client should do |
|---|---|---|
| **200** | `status: "sent"` | show the code entry |
| **202** | `status: "queued"` | show the code entry — it is written but not yet sent |
| **502** | could not send | offer a retry; the code is not coming |

The request **waits up to 8 seconds** for the sender to pick the row up, so 200
is the normal answer and 202 means something was briefly slow. Treating 202 as
a failure is the mistake to avoid.

The response's `sent_to` is **masked** — `+972 •••• 2491` — so it can be shown
without the client holding the full number.

Errors carry a ready-to-display sentence in `detail`:

| Code | `detail` |
|---|---|
| 400 | `Add a mobile number first` · `Wrong code (N attempts left)` |
| 409 | `Mobile is already verified` · `The mobile number changed. Request a new code` |
| 410 | `The code has expired. Request a new one` |
| 429 | `Please wait Ns…` · `Too many codes…` · `Too many attempts…` |

Limits: **7 minutes** per code, **60 s** between codes, **5 codes/hour**,
**5 attempts** per code. `verify` takes `^\d{6}$` — anything else is a 422
before the attempt counter is touched.

### `GET /phones/can_add`

The add-phone gate, as data:

```json
{ "can_add": false, "is_admin": true, "two_factor_verified": false,
  "reason": "2fa", "beta": true, "message": null,
  "contact_email": "contact@grossman.bot" }
```

`reason` is `null`, `"beta"` or `"2fa"` — switch on that one field. Beta
access is checked first, so `"beta"` is reported even when 2FA is also missing.

`POST /phones/provision` enforces both gates for a **new** phone. Reconnecting
an existing one is deliberately ungated. Starting a scenario call is gated
separately, in `spine_ensure_call`, which refuses with `TWO_FACTOR_REQUIRED` —
so a schedule can exist, look active, and never fire.

A rejection is **403** with either the beta sentence or the literal
`TWO_FACTOR_REQUIRED` in `detail` — that literal is a code to match on, not a
message to show.

**The 2FA mobile and bot phones are mutually exclusive.** Verifying a number
that is already one of your bot phones returns **409**
(`This number is one of your bot phones…`), and provisioning your verified
mobile as a bot phone returns **409** the other way
(`This number is your two-step verification mobile…`). A bot phone that
received the codes could read them itself, so both directions are closed.

### Avatar

Multipart upload. JPG, PNG, GIF or WebP, **5 MB maximum**. Returns the public
URL, which is also written to the user row.

An avatar you uploaded always wins: it is never overwritten by a Google picture
on a later sign-in.

### `GET /me`

Returns `uid`, `email` and `role` **as resolved from the token**, which makes it
the right call when you want to know what a token actually is rather than what
you think it is. `uid` here is the Supabase user id — a UUID. If you ever see
an email address in that field, the token is not a Supabase token.

---

## Phones

| Endpoint | Does |
|---|---|
| `GET /api/phones/` | your phones — **session credentials are never included** |
| `POST /api/phones/provision` | connect a number |
| `GET /api/phones/{id}/qrcode` | current QR, pairing code and connection status |
| `POST /api/phones/{id}/pairing-code/refresh` | ask the agent for a new pairing code |
| `POST /api/phones/{id}/pause` · `/resume` | pause and resume on the agent host |
| `POST /api/phones/{id}/logout` | log the phone out of WhatsApp |
| `POST /api/phones/{id}/send/text` | send a message by hand |
| `PATCH /api/phones/{id}` | `label`, `color`, `lang` — **nothing else can be changed** |
| `DELETE /api/phones/{id}` | start deleting the phone — see [below](#deleting-a-phone) |
| `GET /api/phones/{id}/deletion` | the latest deletion: the countdown and each step, or `null` |
| `POST /api/phones/{id}/deletion/cancel` | cancel it, before `delete_at` |
| `GET /api/phones/{id}/mail/address` | the phone's inbox address; `provisioned: false` = not created yet |
| `GET /api/phones/{id}/mail/threads?page=&search=` | its mail, one row per sender, newest first |
| `GET /api/phones/{id}/mail/thread?sender=` | the mail from one sender, newest first; `before_at` + `before_id` for older |
| `GET /api/phones/agents/health` | *internal* — health-checks every active agent host |
| `POST /api/phones/{id}/templates/test` | *internal* — dry-run the seed templates, writing nothing |
| `POST /api/phones/{id}/templates/check-contact` | *internal* — create `check_contact` if it is missing |

`GET /api/phones/` never includes session credentials. The column list is fixed
precisely so that `creds_base64` cannot leak to a browser.

The two internal template routes are the ones to reach for when a phone's
starting templates are missing: the first validates each seed template locally **and**
against the agent without writing anything, and the second creates
`check_contact` if provisioning failed to.

### Provision

```json
{
  "phone_number": "972500000000",   // required, ≥7 digits, non-digits stripped
  "nickname": "Support line",
  "tag": "Support",
  "use_pairing_code": false
}
```

It **creates a phone, or reuses the one with the same number**, places it on a
healthy agent host, seeds `check_contact`, and returns the QR or pairing code.
Re-provisioning an existing number is safe.

"Reuses" is scoped to you: the lookup matches the number **for the current
user**, with and without a leading `+`.

Host selection tries the phone's existing host first, then searches for a
healthy one, retrying three times before giving up with 503. The agent call
itself retries three times with a growing delay.

**Template seeding cannot fail provisioning.** It runs after the phone exists,
inside its own try/except; a failure is logged and the phone is still returned.
The other five templates are imported later — see
[Chapter 08](08-templates.md#the-templates-you-start-with).

### Deleting a phone

`DELETE` does not delete at once. The status becomes `deleting`, and the phone
is removed when the grace time is over (`grace_minutes`, `delete_at` in the
answer) — with its container, its worker and every linked row except the
mailbox. Export the scenarios meanwhile.

Calling it again returns the deletion that is already open. A **rented phone
answers 409**: end the rental instead. Canceling after the deletion started also
answers 409, and so do most actions on a phone that is being deleted
(`PHONE_DELETING`).

### Send text

```json
{
  "text": "hello",                            // required
  "jid": "972501234567@s.whatsapp.net",       // preferred
  "to": "972501234567"                        // legacy alias, used only when jid is empty
}
```

`to` is explicitly documented as a **legacy alias for `jid`**, consulted only
when `jid` is empty. New code should send `jid`.

---

## Bots (Agents)

> **The API still calls these `contacts`.** Every path, field and tag
> below keeps that name — `/api/contacts`, `contact_id`, `check_contact`.
> Only the screens were renamed.

### The PING handshake

The spec numbers three steps, and the fourth endpoint is **not one of them**:

```
step 1  POST /api/contacts/create-from-ping
step 2  GET  /api/contacts/outgoing-with-replies/{phone_id}
step 3  POST /api/contacts/select-response

        POST /api/contacts/link-draft-to-parent   ← called by the agent webhook
```

**`link-draft-to-parent` is not a user action.** The agent calls it when a
message arrives, to attach a draft bot (agent) to the newest pending PING on that
phone. You will not call it from the Explorer in normal use.

**First, `GET /api/contacts/check-phone?phone_id=…&number=…`**

| `status` | Means |
|---|---|
| `new` | no bot (agent) for this number |
| `blocked` | the bot (agent) already has a real LID — it's linked, leave it alone |
| `override` | a bot (agent) exists and can be reset and re-PINGed |
| `unwanted` | the number opted out — no PING can be sent |
| `checker` | the platform's own checker phone — no PING can be sent |

It also returns `ping_step` — the state of the latest open PING, either
`pending` or `waiting_reply` — plus `contact_id`, `contact_name`,
`contact_number`, `ping_sender_id` and `custom_text` (whether you may write your
own first message).

Note the wizard's three outcomes in [Chapter 04](04-contacts.md) map to these:
**blocked** is the one that means "already linked, cancel."

**Step 1 — `create-from-ping`**

```json
{
  "phone_id": "…",              // required
  "target_number": "…",         // required, 7-15 digits, non-digits stripped
  "name": "Dana",               // new contacts default to the number
  "override_contact_id": "…",   // reset this contact and PING again
  "lang": "he",                 // else the contact's, else the phone owner's
  "custom_text": "…",           // your own first message, up to 1000 characters
  "bot_owner_approved": true    // required with custom_text
}
```

`custom_text` works only for users the platform allowed it for.

Creates, reuses or overrides the bot (agent), then **sends the PING in the bot (agent)'s
language**. Any unlinked drafts that already carry a real LID are linked to this
bot (agent) at the same time.

**Step 2 — `outgoing-with-replies/{phone_id}`**

Draft bots (agents) with a valid LID that have messages **from the last 24 hours**,
with those messages attached. That 24-hour window is why an old unfinished
handshake shows an empty list: the replies aged out.

**Step 3 — `select-response`**

```json
{
  "contact_id": "…",        // required — the DRAFT that sent the reply
  "message_id": "…",        // required — the reply whose sender LID is taken
  "parent_contact_id": "…"  // the contact to activate; defaults to contact_id
}
```

This is the step that does the linking. It takes the LID from the chosen
message, sets it on the target bot (agent), **tags that bot (agent) `active`**, clears
the LID from the draft, links any remaining drafts, and completes the pending
PING.

Until this runs the bot (agent) is not active — which is exactly the "I added a
bot (agent) but nothing works" case in [Chapter 16](16-troubleshooting.md).

### The rest

| Endpoint | Does |
|---|---|
| `GET /api/contacts?phone_id=…` | the phone's bots (agents), **latest conversation first**, each with its `last_message` |
| `POST /api/contacts?phone_id=…` | create one directly |
| `GET /api/contacts/{id}` | a **fresh** copy from the database |
| `PATCH /api/contacts/{id}` | `name`, `email`, `tag`, `lid`, `lang` — only what you send |
| `DELETE /api/contacts/{id}` | deactivate it — see below |
| `GET /api/contacts/{id}/conversation?limit=&before=` | the conversation, together with the drafts connected to it |
| `POST /api/contacts/{id}/connect` | fill in the details of an unidentified one and make it active |
| `POST /api/contacts/{id}/ignore` · `/unignore` | hide it, and bring it back |
| `GET /api/contacts/{id}/messages` | raw stored rows, oldest first |
| `GET /api/calls/{call_id}/messages` | every message of one scenario call, oldest first |

**`DELETE` is a soft delete.** It sets `tag` to `inactive`. The messages, the
PING records and the connected drafts are kept, and the bot (agent) leaves the
list ([Chapter 04](04-contacts.md#deactivating-ignoring-restoring)).

**`connect` may merge.** When no other bot (agent) on the phone has that number,
it is updated in place (`mode: in_place`). When one does, that one becomes
active and this one is connected to it as a draft (`mode: merged`);
`move_messages` moves the messages too. If the two carry a different LID the
answer is **409** `lid_conflict`, and `force: true` merges anyway.

**The list also has `checker`** — the platform's checker phone, read-only and
not one of `contacts`.

`POST /api/contacts` takes `phone`, `name`, `email`, `tag` (default `new`),
`lid`, `lang`. Without `lang` the phone owner's language is used. The body has
no schema, so nothing is validated — prefer the handshake, which produces a
verified bot (agent).

### What the bot is, and its rules

| Endpoint | Does |
|---|---|
| `GET /api/bot-profile/options` | the roles (`capabilities`) and `domains` you can choose from |
| `GET` · `PUT /api/contacts/{id}/profile` | the bot's `capability_ids`, `domain_ids` and `bot_context` |
| `GET` · `PUT /api/contacts/{id}/agent-details` | `agent_description` and the list of `business_rules` |

Both `PUT`s **replace** what was there: send the whole list, and an empty list
clears it. Limits: 50 roles, 50 domains, 2,000 characters of context, 4,000 of
description and 50 rules.

### `GET /api/phones/{phone_id}/contacts/active`

Its own group. The phone's bots (agents) tagged `active`, ordered by name, returning
just `id`, `name`, `number`, `avatar`, `is_bot`. This is the picker list — the
bots (agents) that are actually usable.

---

## Messages

### `GET /api/messages/phone/{phone_id}/contact/{contact_id}/page`

**The one to use.** Keyset paging, three modes:

| Call it with | Returns |
|---|---|
| nothing | the newest page |
| `before_sent_at` + `before_id` | an older page — scrolling up |
| `after_sent_at` | only newer messages — polling |

`before_id` is the **tie-breaker** for messages sharing a timestamp; without it,
paging can repeat or skip a row. Returns `{ messages, has_more, next_cursor }`.
`limit` defaults to 30, max 100.

### `GET /api/messages/phone/{phone_id}/last`

The last message of **every** bot (agent) on the phone, in one call, keyed by
`contact_id`. This draws the conversation list without one request per bot (agent).

### The simpler reads

| Endpoint | Default / max | Order |
|---|---|---|
| `GET /api/messages/contact/{id}` | 200 / 500 | oldest first |
| `GET /api/messages/phone/{p}/contact/{c}` | 200 / 500 | oldest first |
| `GET /api/messages/phone/{phone_id}` | 500 / 1000 | **newest first** |

Note the third orders the other way round.

Two details worth knowing:

- `GET /api/messages/contact/{id}` takes a **`phone_number`** parameter, used to
  tell bot messages from user messages **when `direction` is missing** on the
  stored row. Omit it and old rows may render on the wrong side.
- `GET /api/messages/phone/{p}/contact/{c}` **falls back to the bot (agent)'s
  messages that have no `phone_id`**, so pre-migration rows still appear.

### `GET /api/messages/media/{phone_id}/{message_id}`

Streams the image, audio or file, **keeping the agent address hidden** from the
browser.

---

## Scenarios

Two groups. **`/api/scenarios`** is about you and spans every phone you own —
it is what the Scenarios tab reads ([Chapter 05](05-scenarios.md)):

| Endpoint | Does |
|---|---|
| `GET /api/scenarios/?page=&phone_id=` | every scenario on every phone of yours, newest first, paged. `phone_id` narrows it to one |
| `GET /api/scenarios/{scenario_id}` | one scenario **by id alone**, without knowing its phone |

Both answer **404** for a scenario that is not yours — never 403, so an id you
don't own is indistinguishable from one that doesn't exist.

Every write still goes through the phone, under
**`/api/phones/{phone_id}/scenarios/`**:

| Endpoint | Does |
|---|---|
| `GET /` | that one phone's scenarios, newest first, paged |
| `POST /` | create — **draft by default** |
| `GET /by-type/{event_type}` | **active** scenarios of type `trigger` or `scheduler` |
| `GET /{scenario_id}` | one scenario, **config fields expanded** |
| `PUT /{scenario_id}` | update — config is **merged**, only sent fields change |
| `DELETE /{scenario_id}` | delete — **409** while a schedule or a call still uses it |
| `POST /{scenario_id}/publish` | validate, compile, activate |

Page size comes from `bot_config` key `scenarios.paging` — it isn't a query
parameter, and it is **the same key for both groups**, so the two lists page
identically.

A row from `GET /api/scenarios/` carries one extra field the per-phone list
doesn't: `phone` — `{ id, label, number, color }` — which is what lets a list
spanning several phones say which one each scenario belongs to.

### Export and import

Also under `/api/phones/{phone_id}/scenarios/`:

| Endpoint | Does |
|---|---|
| `POST /io/export-metadata` | `{ canvas }` → the templates it uses, to put in the exported file |
| `POST /io/preview` | checks a file against this phone, **writing nothing**: a scenario with the same name, and what happens to each template |
| `POST /io/commit` | imports it as a **draft**. `mode: new`, or `override` with `target_scenario_id` |

`override` replaces the target scenario and unpublishes it.

### Publish

> Validates components, scheduler templates, trusted domains in script URLs and
> Deno code, compiles on the Worker, then sets status to active. Returns **422
> with issues** when a check fails.

That's the three-check sequence from [Chapter 05](05-scenarios.md), and note
that a failed publish comes back as a 422 carrying the issue list, not a plain
error.

### The designer fields

`ScenarioCreate` shows how the designer maps onto storage. Only `name` is
required. Everything visual lives **inside `config`**:

| Field | Stored as |
|---|---|
| `canvas` | `config.canvas` — the components |
| `arrow_data` | `config.arrow_data` — the connections |
| `interval` | delay between steps, e.g. `{ mins, secs }` |
| `estimated_time` | `config.estimated_time` |
| `use_auto_calc` | calculate the estimate automatically (default `true`) |
| `description` | `config.description` |
| `bot_contact` | `config.bot_contact` |
| `event_type` | `trigger` or `scheduler` (default `scheduler`) |
| `priority` | match priority when several scenarios match (default **15**) |
| `end_message` | `config.end_message` — sent before the 🏁; missing = `the end`, empty = nothing |

`event_type` is defined here precisely: **trigger** starts on an incoming
message, **scheduler** is started by a schedule.

---

## Schedules

| Endpoint | Does |
|---|---|
| `GET /api/schedules/paged` | **what the grid uses** — `{ schedules, total, page, page_size }` |
| `GET /api/schedules/` | legacy flat list with scenario name, last call status, running flag |
| `POST /api/schedules/` | create |
| `GET /api/schedules/{id}` | one schedule |
| `PUT /api/schedules/{id}` | update |
| `DELETE /api/schedules/{id}` | delete |
| `POST /api/schedules/{id}/run` | run now |
| `GET /api/schedules/{id}/calls` | the calls this schedule fired, paged |
| `GET /api/schedules/calls/{call_id}/events` | the Spine events of a call |

The spec labels the flat list **legacy** and points at `/paged`. Both are
registered twice — with and without the trailing slash — so `/api/schedules` and
`/api/schedules/` are the same endpoint listed twice in the Explorer.

### Create a schedule

```json
{
  "schedule_type": "cron",          // required: "once" or "cron"
  "phone_id": "…",
  "scenario_id": "…",               // must belong to phone_id
  "schedule_name": "Nightly check",
  "status": "active",               // or "paused"
  "run_at": "2026-09-20T20:30:00Z", // for "once"
  "cron_expr": "30 20 * * 0,3"      // for "cron" — Linux cron
}
```

**`contact_id` is taken from the scenario** and overwritten whenever
`scenario_id` is set — you do not choose the bot (agent) on the schedule. That's a
correction worth noting against [Chapter 09](09-schedules.md): it's three
choices, not four.

`status` accepts only `active` or `paused`. **`firing`, `completed` and `error`
are set by the Scheduler**, not by you.

On update, `next_run` is **recomputed only when the timing really changes**, so
renaming a schedule doesn't shift when it next fires.

### Run now

> Queues the schedule by setting `next_run=now` and `status=active`; the
> Scheduler fires it on its next tick. Returns **409 while the schedule is
> firing**.

This is the mechanism behind "it starts within moments rather than instantly" —
the endpoint queues, the Scheduler fires. A 409 means it's already going.

---

## Templates

All under `/api/phones/{phone_id}/templates/`.

| Endpoint | Does |
|---|---|
| `GET /` | paged, filters: `status`, `lang`, `q` (searches the name) |
| `POST /` | create |
| `GET /published` | approved **and** published, by name — feeds the scenario Input step |
| `GET /{id}` | one template with its parameter map and preview |
| `PUT /{id}` | update — **409 if published** |
| `DELETE /{id}` | delete — **409 if published** |
| `POST /{id}/validate` | returns `{ ok, issues }`, changes nothing |
| `PATCH /{id}/status` | set `pending`, `approved`, `rejected` or `pause` |
| `POST /{id}/publish` | publish an approved template that validates |
| `POST /{id}/unpublish` | mark as not published |
| `POST /{id}/approve-publish` | both at once |
| `POST /{id}/test-send` | send it to a number |

### How a template actually becomes usable

`POST /` **always inserts a draft**: `status: pending`, `is_published: false`.
It then registers the template with the Manager, which forwards it to the
phone's container. The comment in the source is explicit — *"always enters as a
draft; the Manager is what decides `status` and `provider_template_id`."*

Approval arrives **out of band**. HostAgent runs a sync pass every ~120 seconds
that reads each pending template's status from the container and, on approval,
sets `is_published: true` as well. So:

```
POST /            → pending,  unpublished
  …~2 minutes…
sync pass         → approved, published
```

Nothing you call makes that happen sooner. `POST /{id}/publish` and
`POST /{id}/approve-publish` both **require `status == "approved"` already** and
return 422 otherwise — neither one approves anything. They exist for the case
where sync has set approved but publishing was cleared afterwards.

If registration with the Manager fails, the draft stays with no
`provider_template_id`. It is **repaired automatically** by the import pass
within ~15 minutes, matched on name + lang. Creating it again is not necessary
and produces a duplicate.

### Rules that will catch you

- **A published template is locked.** `PUT` and `DELETE` both return 409.
  Unpublish first.
- **Editing content reverts approval.** Changing `content` sends an approved or
  rejected template **back to `pending`**.
- **Any status other than `approved` also unpublishes.**
- **Names are constrained**: `^[a-z0-9_]{1,120}$`. Names are lower-cased on
  write, but a name with a space or a hyphen is rejected outright.
- **Name + lang is the identity.** That pair, not the id, is what matches a
  local row to the provider's copy. Renaming a registered template breaks the
  match and the next import creates a second row.
- `category` is `UTILITY`, `MARKETING` or `AUTHENTICATION` (default `UTILITY`).
- `lang` defaults to the phone's language, then the user's.
- **`DELETE` goes through the Manager** when the template has a
  `provider_template_id`, and returns `{ ok, provider_deleted }` saying which
  path it took. A draft that never registered is deleted locally; a Manager 404
  also falls back to a local delete.

### Where a phone's templates come from

Only one template is created by the platform: **`check_contact`**, seeded when
the phone is provisioned. Everything else is **imported** from the provider's
catalog by HostAgent — five standard samples (`hello_world`,
`sample_issue_resolution`, `sample_shipping_confirmation`,
`sample_movie_ticket_confirmation`, and `sample_purchase_feedback`, which
arrives rejected).

So `GET /` on a phone provisioned a minute ago returns one row, and the same
call a quarter of an hour later returns six. Nothing was created in between.

### Content and examples

```json
{
  "name": "appointment_reminder",
  "category": "UTILITY",
  "lang": "en_US",
  "content":  { "header": …, "body": …, "footer": …, "buttons": … },
  "examples": { "header": […], "body": […], "header_media_url": "…" }
}
```

Parameters are numbered **per part** — `{{1}}`, `{{2}}` restart in the header
and in the body. `examples` supplies one example per parameter.

### Test-send

```json
{
  "to": "972500000000",                       // number or full JID
  "params": { "header": ["…"], "body": ["…"] }
}
```

It works **even before the template is published**, and **missing parameters are
filled from the template's examples** — so you can test with `params` omitted
entirely.

The template must still be `approved`; a 409 comes back otherwise. The flag
sent downstream waives the `is_published` check **and nothing else**.

`to` accepts a bare number or a full JID. A bare number is converted by length:
14 digits or more is treated as a LID (`@lid`), shorter as an ordinary number
(`@s.whatsapp.net`). Getting that wrong is the one failure worth knowing about
— **WhatsApp accepts a LID with the wrong suffix and then silently drops the
message**, with no delivery status, so the send looks fine and nothing
arrives.

---

## Executions

Duplicating one scenario onto several phones against a single bot (agent) —
[Chapter 13](13-executions.md).

| Endpoint | Does |
|---|---|
| `GET /executions/?page=` | the list, newest first, paged; each row with a `pending` count |
| `GET /executions/sources` | your phones, with how many scenarios each has |
| `GET /executions/contacts?q=&limit=` | search your active bots (agents) |
| `GET /executions/seek/{number}` | which of your phones that bot (agent) is linked on |
| `POST /executions/scenarios` | `{ phone_ids }` → those phones' scenarios |
| `GET /executions/scenario-templates/{id}` | the templates one scenario uses |
| `POST /executions/` | create — copies scenario, templates and jobs |
| `POST /executions/{id}/run` | fire every target's job, in parallel |
| `POST /executions/{id}/stop` | stop a run |
| `DELETE /executions/{id}` | delete the execution |

### Search

`q` picks the mode: **empty** returns the bots (agents) linked on the most phones
first, **digits** match by number, **text** by name. Each row carries a `phones`
count and the numbers behind it, so one call is enough to show "linked on 4
phones".

### Seek

The mapping `create` needs:

```json
{ "contact_name": "Dana",
  "phones": [ { "phone_id": "…", "contact_id": "…", "phone_number": "9725…",
                "phone_status": "active", "provider": "baileys" } ] }
```

**`contact_id` is per phone** — the same person is a different bot (agent) row on
each phone, which is why a target carries both ids.

### Create an execution

```json
{ "name": "run_20261025_1130",
  "contact_phone_number": "972541234567",
  "source_scenario_id": "…",
  "template_prefix": "run_20261025_1130",
  "targets": [ { "phone_id": "…", "contact_id": "…" } ] }
```

One call creates **three things per target**: the scenario as
`{name} {scenario}`, each template as `{prefix}_{template}`, and a **manual**
schedule as `{name} JOB`. A run against five phones using two templates is five
scenarios, ten templates and five schedules.

**Nothing runs.** `POST /{id}/run` is what fires the jobs.

| Field | Rule |
|---|---|
| `contact_phone_number` | `972` + 8–10 digits |
| `template_prefix` | starts with a letter, then `a-z`, `0-9`, `_`, max 40 |
| `targets` | the phones to copy the scenario to — `provider` is `baileys` |

### Pending

`pending` is how many jobs the Scheduler has not taken yet. While it is
non-zero, run is refused — poll the list rather than retrying.

---

## Notifications

| Endpoint | Does |
|---|---|
| `GET /api/notifications/` | newest first; `limit` (50), `offset`, `unread_only`, `level` |
| `GET /api/notifications/unread-count` | `{ count, system }` — what the bell shows; `system` = the important ones |
| `POST /api/notifications/` | create an unread notification |
| `POST /api/notifications/mark-read` | mark ids read — **empty list marks everything** |
| `DELETE /api/notifications/?read_only=` | delete all of yours, or only the read ones |
| `DELETE /api/notifications/{id}` | delete one — returns `{ ok: true }` even for an unknown id |

`NotificationCreate` requires `user_id`, `title` and `message`, and takes
`phone_id`, `log_level` (`info`, `success`, `warning`, `error`, `system` —
default `info`; `system` is always emailed), `is_send`, `source` and a free-form `extra` object.

**`source` is how notifications are told apart.** Every finished scenario
writes one with `source: "call_summary"`, and its `extra` carries `call_id`,
`scenario_id`, `contact_id`, `status`, `duration_seconds`, `sender_count`,
`expected_count`, `mismatch_count` and `last_step_id` — enough to link straight
to the call without another request. See [Chapter 14](14-settings.md#notifications).

The empty-`ids` behaviour on `mark-read` is the "mark all as read" button.

---

## Rest policy

Shabbat, holidays and weekends, for a hand-off to a human agent — the screen
side is [Chapter 26](26-rest.md).

| Endpoint | Does |
|---|---|
| `GET /api/rest-policy/me` | your default policy; new bots copy it |
| `PUT /api/rest-policy/me` | save it; `apply_to_bots` overwrites every existing bot |
| `GET /api/rest-policy/me/status` | are you in rest now, when it ends, when the next window starts |
| `GET /api/rest-policy/detect` | zone from the caller's IP plus `tz`, with a suggested mode and the nearest location |
| `GET /api/rest-policy/locations` | the cities that have a loaded calendar, with each one's candle-lighting minutes |
| `GET /api/rest-policy/calendar` | windows for one `location_key`, `days` ahead |
| `GET /api/rest-policy/history?contact_id=` | the changes of your default, or of one bot |
| `GET /api/contacts/{id}/agent-settings` | one bot's type, its own policy, the effective one, and its status |
| `PUT /api/contacts/{id}/agent-settings` | set the type; `reset_rest_policy` drops the bot's own copy |

**`detect` suggests, it does not save.** It is what fills the tab on a first
visit; nothing is stored until the `PUT`.

**`me/status` answers for the user, `agent-settings` for one bot.** They differ
whenever that bot has its own policy. A `reason` of `CALENDAR_EMPTY` or
`NO_LOCATION` means the mode is set but there is nothing to act on.

---

## Regex AI

Used by the designer's pattern mode — **how to use it from the screen is
[Chapter 06](06-components.md#pattern-mode-writes-the-pattern-for-you)**;
this section is only the HTTP surface behind it.

| Endpoint | Does |
|---|---|
| `GET /api/ai/status` | is the AI on: `active`, and `features` — `regex` and `assistant` |
| `POST /api/ai/regex/generate` | a description → a regular expression |
| `POST /api/ai/regex/test` | try a regex against sample messages; no AI involved |
| `GET /api/ai/regex/health` | whether the AI service answers |

```json
{ "request": "an answer starting with yes or confirm", "samples": ["yes", "no"] }
```

Returns the `regex`, the `conditions` it was built from, which `params` it
expects, whether it came from `cached`, and `ms`.

Limits: the description is capped at **500 characters** and **20 samples**.

**Read the status code before the message.** `400` means your input, `422`
means the model could not produce something usable — rewording usually fixes
it — and `502`/`503` mean the AI service itself is unreachable, which no
rewording will help. A `503` with `AI_INACTIVE` or `AI_FEATURE_OFF` means the AI
was switched off; `GET /api/ai/status` says the same.

**The assistant's chat is not in the public API.** `POST /api/ai/ask/stream` and
`POST /api/ai/wizard` are *internal* and serve the assistant on the screen
([Chapter 28](28-ai-assistant.md)).

---

## Languages

| Endpoint | Does |
|---|---|
| `GET /api/i18n/meta` | the languages there are — no token needed |
| `GET /api/i18n/bundle/{lang}` | all the texts of the interface in one language — no token needed |
| `GET /api/i18n/geo` | the country of the caller, for a first language — no token needed |
| `GET` · `PUT /api/i18n/prefs` | your interface language, your languages (up to four) and countries |
| `POST /api/i18n/cache/clear` | reload the texts on the server |

---

## System

| Endpoint | Tells you |
|---|---|
| `GET /` | the service answers |
| `GET /health` | the backend is up — **no token needed** |
| `GET /whoami` | your token is valid, and whose it is |

These three are **not** under `/api`.

---

## Quick diagnostics

| Question | Call |
|---|---|
| Is the backend up? | `GET /health` |
| Is my login valid? | `GET /whoami` |
| Is the phone really connected? | `GET /api/phones/{id}/qrcode` |
| Is this bot (agent) really linked? | `GET /api/phones/{id}/contacts/active` |
| Why won't this scenario publish? | `POST /…/scenarios/{id}/publish` — read the 422 issues |
| Why won't this template publish? | `POST /…/templates/{id}/validate` |
| Did the schedule fire? | `GET /api/schedules/{id}/calls` |
| Is my token what I think it is? | `GET /api/auth/me` |
| Is the AI switched on? | `GET /api/ai/status` |
| Is the regex assistant down? | `GET /api/ai/regex/health` — `ok:false` means it is |
| Why are a phone's starting templates missing? | `POST /api/phones/{id}/templates/test` *(internal)* |
| What happened inside that call? | `GET /api/schedules/calls/{call_id}/events` |

---

**Back to:** [chapter index](README.md)
