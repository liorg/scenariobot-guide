#!/usr/bin/env python3
"""Give every FastAPI route an explicit, stable operation_id.

    python3 scripts/add_operation_ids.py              # report only
    python3 scripts/add_operation_ids.py --write      # edit the files
    python3 scripts/add_operation_ids.py --check      # exit 1 if anything is missing

Why explicit: FastAPI derives an operationId from the function name plus the
path and method ("list_contacts_contacts_get"), which changes whenever a route
moves and is useless as a stable identifier. Clients, the MCP layer and
guide/index.json all key off these names, so they are written down here rather
than inferred.

Naming: <entity>_<verb>, snake_case — contact_list, contact_retrieve,
contact_create, contact_update, contact_delete, phone_pause, schedule_run.
Collections are *_list, single reads *_retrieve, and a verb that is not CRUD
keeps its own name (phone_provision, scenario_publish, optout_stop).

The map below is the source of truth. A route that is not in it is reported as
unnamed; add it here rather than writing operation_id by hand in the router, so
one file answers "what is this API called".

Keys are "<file>:<METHOD>:<full path>" — the path including the router prefix.
Rerunning is safe: a decorator that already has the right operation_id is left
alone, and a wrong one is corrected.
"""
from __future__ import annotations

import argparse
import ast
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
METHODS = {"get", "post", "put", "patch", "delete", "head", "options"}
# config.py wraps a route decorator to register it in one APP_MODE only:
#     @internal_route(router.get("/agents/health", ...))
# The route call is then the wrapper's argument, not the decorator itself.
MODE_WRAPPERS = {"internal_route", "client_route"}

# Not importable (the space in the name makes it a dead file), so it is not part
# of the API surface. Delete it rather than maintaining two copies of contacts.
SKIP_FILES = {"routers/contacts old.py"}

# Registered in one APP_MODE only, so they are missing from the other's
# /openapi.json by design. --emit records it; the guide's index can then say
# "internal" rather than treating a missing operation as a mistake.
MODE_ONLY: dict[str, str] = {
    "phone_agent_health_retrieve": "internal",
    "phone_docker_status_update": "internal",
    "phone_seed_template_test": "internal",
    "phone_check_contact_create": "internal",
    "application_last_edits": "internal",
    "application_list": "internal",
    "application_retrieve": "internal",
    "application_update": "internal",
    "invitation_accept": "internal",
    "invitation_lookup": "internal",
    "invitation_register": "internal",
    "member_invite": "internal",
    "member_invite_cancel": "internal",
    "member_list": "internal",
    "member_update": "internal",
    "ai_assistant_ask": "internal",
    "ai_assistant_wizard": "internal",
}

OPERATION_IDS: dict[str, str] = {
    # ── service ──────────────────────────────────────────────────────────
    "main.py:GET:/": "service_root",
    "main.py:GET:/health": "service_health",
    "main.py:GET:/whoami": "service_whoami",

    # ── phones ───────────────────────────────────────────────────────────
    "routers/phones.py:GET:/phones/": "phone_list",
    "routers/phones.py:POST:/phones/provision": "phone_provision",
    "routers/phones.py:GET:/phones/{phone_id}/qrcode": "phone_qrcode_retrieve",
    "routers/phones.py:POST:/phones/{phone_id}/pairing-code/refresh": "phone_pairing_code_refresh",
    "routers/phones.py:POST:/phones/{phone_id}/pause": "phone_pause",
    "routers/phones.py:POST:/phones/{phone_id}/resume": "phone_resume",
    "routers/phones.py:POST:/phones/{phone_id}/logout": "phone_logout",
    "routers/phones.py:POST:/phones/{phone_id}/send/text": "phone_send_text",
    "routers/phones.py:PATCH:/phones/{phone_id}": "phone_update",
    "routers/phones.py:DELETE:/phones/{phone_id}": "phone_delete",
    "routers/phones.py:GET:/phones/{phone_id}/deletion": "phone_deletion_retrieve",
    "routers/phones.py:POST:/phones/{phone_id}/deletion/cancel": "phone_deletion_cancel",
    "routers/phones.py:GET:/phones/{phone_id}/mail/address": "phone_mail_address_retrieve",
    "routers/phones.py:GET:/phones/{phone_id}/mail/threads": "phone_mail_thread_list",
    "routers/phones.py:GET:/phones/{phone_id}/mail/thread": "phone_mail_thread_retrieve",
    "routers/phone_admin.py:GET:/phones/can_add": "phone_can_add_retrieve",
    # internal mode only (@internal_route) — absent from the schema in client mode
    "routers/phones.py:GET:/phones/agents/health": "phone_agent_health_retrieve",
    "routers/phones.py:PATCH:/phones/{phone_id}/docker-status": "phone_docker_status_update",
    "routers/phones.py:POST:/phones/{phone_id}/templates/test": "phone_seed_template_test",
    "routers/phones.py:POST:/phones/{phone_id}/templates/check-contact": "phone_check_contact_create",
    "routers/phones_contacts.py:GET:/phones/{phone_id}/contacts/active": "phone_contact_list_active",

    # ── contacts (bots / agents) ─────────────────────────────────────────
    "routers/contacts.py:GET:/contacts": "contact_list",
    "routers/contacts.py:POST:/contacts": "contact_create",
    "routers/contacts.py:GET:/contacts/{contact_id}": "contact_retrieve",
    "routers/contacts.py:PATCH:/contacts/{contact_id}": "contact_update",
    "routers/contacts.py:DELETE:/contacts/{contact_id}": "contact_delete",
    "routers/contacts.py:GET:/contacts/check-phone": "contact_phone_check",
    "routers/contacts.py:GET:/contacts/{contact_id}/messages": "contact_message_list",
    "routers/contacts.py:GET:/calls/{call_id}/messages": "contact_call_message_list",
    "routers/contacts.py:POST:/contacts/create-from-ping": "contact_create_from_ping",
    "routers/contacts.py:GET:/contacts/outgoing-with-replies/{phone_id}": "contact_outgoing_with_replies_list",
    "routers/contacts.py:POST:/contacts/select-response": "contact_response_select",
    "routers/contacts.py:POST:/contacts/link-draft-to-parent": "contact_draft_link",
    "routers/contact_connect.py:GET:/contacts/{contact_id}/conversation": "contact_conversation_retrieve",
    "routers/contact_connect.py:POST:/contacts/{contact_id}/connect": "contact_connect",
    "routers/contact_connect.py:POST:/contacts/{contact_id}/ignore": "contact_ignore",
    "routers/contact_connect.py:POST:/contacts/{contact_id}/unignore": "contact_unignore",
    "routers/contact_calls.py:GET:/contact_calls/{contact_id}": "contact_call_list",
    "routers/contact_calls.py:GET:/contact_calls/{contact_id}/": "contact_call_list_compat",
    "routers/contact_calls.py:GET:/contact_calls/{contact_id}/{call_id}/flow": "contact_call_flow_retrieve",

    # ── scenarios ────────────────────────────────────────────────────────
    "routers/scenarios.py:GET:/phones/{phone_id}/scenarios/": "scenario_list",
    "routers/scenarios.py:GET:/phones/{phone_id}/scenarios/by-type/{event_type}": "scenario_list_by_type",
    "routers/scenarios.py:GET:/phones/{phone_id}/scenarios/{scenario_id}": "scenario_retrieve",
    "routers/scenarios.py:POST:/phones/{phone_id}/scenarios/": "scenario_create",
    "routers/scenarios.py:PUT:/phones/{phone_id}/scenarios/{scenario_id}": "scenario_update",
    "routers/scenarios.py:POST:/phones/{phone_id}/scenarios/{scenario_id}/publish": "scenario_publish",
    "routers/scenarios.py:DELETE:/phones/{phone_id}/scenarios/{scenario_id}": "scenario_delete",
    "routers/scenarios.py:GET:/scenarios/": "scenario_list_mine",
    "routers/scenarios.py:GET:/scenarios/{scenario_id}": "scenario_retrieve_mine",
    "routers/compile_check.py:POST:/scenarios/compile-check": "scenario_compile_check",
    "routers/compile_check.py:POST:/scenarios/compile": "scenario_compile",
    "routers/scenario_io.py:POST:/phones/{phone_id}/scenarios/io/export-metadata": "scenario_io_export_metadata",
    "routers/scenario_io.py:POST:/phones/{phone_id}/scenarios/io/preview": "scenario_io_import_preview",
    "routers/scenario_io.py:POST:/phones/{phone_id}/scenarios/io/commit": "scenario_io_import_commit",

    # ── schedules ────────────────────────────────────────────────────────
    "routers/schedules.py:GET:/schedules": "schedule_list",
    "routers/schedules.py:GET:/schedules/": "schedule_list_compat",
    "routers/schedules.py:GET:/schedules/paged": "schedule_list_paged",
    "routers/schedules.py:GET:/schedules/{schedule_id}": "schedule_retrieve",
    "routers/schedules.py:POST:/schedules": "schedule_create",
    "routers/schedules.py:POST:/schedules/": "schedule_create_compat",
    "routers/schedules.py:PUT:/schedules/{schedule_id}": "schedule_update",
    "routers/schedules.py:DELETE:/schedules/{schedule_id}": "schedule_delete",
    "routers/schedules.py:POST:/schedules/{schedule_id}/run": "schedule_run",
    "routers/schedules.py:GET:/schedules/{schedule_id}/calls": "schedule_call_list",
    "routers/schedules.py:GET:/schedules/calls/{call_id}/events": "schedule_call_event_list",

    # ── executions ───────────────────────────────────────────────────────
    "routers/executions.py:GET:/executions/": "execution_list",
    "routers/executions.py:POST:/executions/": "execution_create",
    "routers/executions.py:POST:/executions/{execution_id}/run": "execution_run",
    "routers/executions.py:POST:/executions/{execution_id}/stop": "execution_stop",
    "routers/executions.py:DELETE:/executions/{execution_id}": "execution_delete",
    "routers/executions.py:GET:/executions/sources": "execution_source_list",
    "routers/executions.py:GET:/executions/contacts": "execution_contact_search",
    "routers/executions.py:GET:/executions/seek/{phone_number}": "execution_contact_seek",
    "routers/executions.py:POST:/executions/scenarios": "execution_scenario_list",
    "routers/executions.py:GET:/executions/scenario-templates/{scenario_id}": "execution_scenario_template_list",

    # ── templates ────────────────────────────────────────────────────────
    "routers/template_manager.py:GET:/phones/{phone_id}/templates/": "template_list",
    "routers/template_manager.py:GET:/phones/{phone_id}/templates/published": "template_list_published",
    "routers/template_manager.py:GET:/phones/{phone_id}/templates/{template_id}": "template_retrieve",
    "routers/template_manager.py:POST:/phones/{phone_id}/templates/": "template_create",
    "routers/template_manager.py:PUT:/phones/{phone_id}/templates/{template_id}": "template_update",
    "routers/template_manager.py:DELETE:/phones/{phone_id}/templates/{template_id}": "template_delete",
    "routers/template_manager.py:POST:/phones/{phone_id}/templates/{template_id}/validate": "template_validate",
    "routers/template_manager.py:PATCH:/phones/{phone_id}/templates/{template_id}/status": "template_status_update",
    "routers/template_manager.py:POST:/phones/{phone_id}/templates/{template_id}/publish": "template_publish",
    "routers/template_manager.py:POST:/phones/{phone_id}/templates/{template_id}/unpublish": "template_unpublish",
    "routers/template_manager.py:POST:/phones/{phone_id}/templates/{template_id}/test-send": "template_test_send",
    "routers/template_manager.py:POST:/phones/{phone_id}/templates/{template_id}/approve-publish": "template_approve_publish",

    # ── calls and messages ───────────────────────────────────────────────
    "routers/calls.py:POST:/calls/start": "call_start",
    "routers/calls.py:POST:/calls/end": "call_end",
    "routers/calls.py:GET:/calls/{call_id}": "call_retrieve",
    "routers/calls.py:GET:/calls/{call_id}/messages": "call_message_poll",
    "routers/calls.py:GET:/calls/active/{phone_id}/{contact_id}": "call_active_retrieve",
    "routers/messages.py:GET:/messages/contact/{contact_id}": "message_contact_list",
    "routers/messages.py:GET:/messages/phone/{phone_id}/contact/{contact_id}": "message_phone_contact_list",
    "routers/messages.py:GET:/messages/phone/{phone_id}/contact/{contact_id}/page": "message_phone_contact_list_paged",
    "routers/messages.py:GET:/messages/phone/{phone_id}": "message_phone_list",
    "routers/messages.py:GET:/messages/phone/{phone_id}/last": "message_phone_last_list",
    "routers/messages.py:GET:/messages/media/{phone_id}/{message_id}": "message_media_retrieve",
    "routers/proxy_media.py:GET:/messages/media/{phone_id}/{message_id}": "message_media_retrieve_legacy",
    "routers/active_chats.py:GET:/active-chats/{phone_id}/contacts": "chat_contact_list",
    "routers/active_chats.py:GET:/active-chats/{phone_id}/contacts/{contact_id}/messages": "chat_contact_message_list",
    "routers/active_chats.py:GET:/active-chats/{phone_id}/contacts/{contact_id}/calls": "chat_contact_call_list",
    "routers/active_chats.py:GET:/active-chats/calls/{call_id}/messages": "chat_call_message_list",
    "routers/active_chats.py:GET:/active-chats/calls/{call_id}/leaves": "chat_call_leaf_list",

    # ── rentals and SMS ──────────────────────────────────────────────────
    "routers/RentDevice.py:GET:/rent/phones": "rent_phone_list",
    "routers/RentDevice.py:GET:/rent/options": "rent_option_list",
    "routers/RentDevice.py:POST:/rent/phones/{phone_id}": "rent_start",
    "routers/RentDevice.py:DELETE:/rent/phones/{phone_id}": "rent_end",
    "routers/RentDevice.py:GET:/rent/phones/{phone_id}/sms/threads": "rent_sms_thread_list",
    "routers/RentDevice.py:GET:/rent/phones/{phone_id}/sms/thread": "rent_sms_thread_retrieve",

    # ── plans and billing ────────────────────────────────────────────────
    "routers/plans.py:GET:/plans": "plan_list",
    "routers/plans.py:GET:/plans/public": "plan_public_list",
    "routers/plans.py:GET:/plans/me": "plan_me_retrieve",
    "routers/plans.py:GET:/plans/phone/{phone_id}": "plan_phone_quota_retrieve",
    "routers/plans.py:POST:/plans/change": "plan_change",
    "routers/billing.py:GET:/billing/summary": "billing_summary_retrieve",
    "routers/billing.py:POST:/billing/checkout": "billing_checkout_create",
    "routers/billing.py:DELETE:/billing/method": "billing_method_delete",
    "routers/billing.py:POST:/billing/cardcom/webhook": "billing_cardcom_webhook",

    # ── auth, 2FA, settings ──────────────────────────────────────────────
    "routers/auth.py:GET:/auth/me": "auth_me_retrieve",
    "routers/auth.py:GET:/auth/settings": "auth_settings_retrieve",
    "routers/auth.py:PUT:/auth/settings": "auth_settings_update",
    "routers/auth.py:POST:/auth/2fa/request": "auth_2fa_request",
    "routers/auth.py:POST:/auth/2fa/verify": "auth_2fa_verify",
    "routers/auth.py:POST:/auth/avatar": "auth_avatar_upload",
    "routers/auth.py:GET:/auth/health": "auth_health",
    "routers/auth_email.py:POST:/auth/email/signup": "auth_email_signup",
    "routers/auth_email.py:POST:/auth/email/forgot-password": "auth_email_forgot_password",
    "routers/auth_email.py:POST:/auth/email/magic-link": "auth_email_magic_link",
    "routers/two_factor.py:GET:/settings/2fa/status": "two_factor_status_retrieve",
    "routers/two_factor.py:POST:/settings/2fa/request": "two_factor_request",
    "routers/two_factor.py:POST:/settings/2fa/verify": "two_factor_verify",

    # ── notifications and opt-out ────────────────────────────────────────
    "routers/notifications.py:GET:/notifications/": "notification_list",
    "routers/notifications.py:GET:/notifications/unread-count": "notification_unread_count_retrieve",
    "routers/notifications.py:POST:/notifications/mark-read": "notification_mark_read",
    "routers/notifications.py:POST:/notifications/": "notification_create",
    "routers/notifications.py:DELETE:/notifications/": "notification_clear",
    "routers/notifications.py:DELETE:/notifications/{notification_id}": "notification_delete",
    "routers/optout.py:GET:/optout/check": "optout_check",
    "routers/optout.py:POST:/optout/stop": "optout_stop",
    "routers/optout.py:GET:/optout/{token}": "optout_retrieve",
    "routers/optout.py:POST:/optout/{token}": "optout_confirm",

    # ── i18n, AI, webhooks, A/B ──────────────────────────────────────────
    "routers/i18n.py:GET:/i18n/meta": "i18n_meta_retrieve",
    "routers/i18n.py:GET:/i18n/bundle/{lang}": "i18n_bundle_retrieve",
    "routers/i18n.py:GET:/i18n/geo": "i18n_geo_retrieve",
    "routers/i18n.py:GET:/i18n/prefs": "i18n_prefs_retrieve",
    "routers/i18n.py:PUT:/i18n/prefs": "i18n_prefs_update",
    "routers/i18n.py:POST:/i18n/cache/clear": "i18n_cache_clear",
    "routers/ai_status.py:GET:/ai/status": "ai_status_retrieve",
    "routers/regex_ai.py:POST:/ai/regex/generate": "regex_ai_generate",
    "routers/regex_ai.py:POST:/ai/regex/test": "regex_ai_test",
    "routers/regex_ai.py:GET:/ai/regex/health": "regex_ai_health",
    "routers/webhook_registrations.py:POST:/webhook-registrations/callback": "webhook_callback_receive",
    "routers/webhook_registrations.py:GET:/webhook-registrations/poll/{phone_id}/{contact_id}": "webhook_message_poll",
    "routers/wa_override_ab.py:GET:/wa-test/hook/{slot}": "wa_test_hook_verify",
    "routers/wa_override_ab.py:POST:/wa-test/hook/{slot}": "wa_test_hook_receive",
    "routers/wa_override_ab.py:GET:/wa-test/sig-status": "wa_test_sig_status",
    "routers/wa_override_ab.py:GET:/wa-test/where/{pnid}": "wa_test_where",
    "routers/wa_override_ab.py:GET:/wa-test/diag/{pnid}": "wa_test_diag",
    "routers/wa_override_ab.py:POST:/wa-test/switch/{pnid}/{slot}": "wa_test_switch",

    # ── applications ────────────────────────────────────────
    "routers/applications.py:POST:/applications/current/last-edits": "application_last_edits",
    "routers/applications.py:GET:/applications": "application_list",
    "routers/applications.py:GET:/applications/current": "application_retrieve",
    "routers/applications.py:PATCH:/applications/current": "application_update",

    # ── bot profile ────────────────────────────────────────
    "routers/bot_profile.py:GET:/bot-profile/options": "bot_profile_options",
    "routers/bot_profile.py:GET:/contacts/{contact_id}/agent-details": "contact_agent_details_retrieve",
    "routers/bot_profile.py:PUT:/contacts/{contact_id}/agent-details": "contact_agent_details_update",
    "routers/bot_profile.py:GET:/contacts/{contact_id}/profile": "contact_profile_retrieve",
    "routers/bot_profile.py:PUT:/contacts/{contact_id}/profile": "contact_profile_update",

    # ── members ────────────────────────────────────────
    "routers/members.py:POST:/invitations/accept": "invitation_accept",
    "routers/members.py:POST:/invitations/lookup": "invitation_lookup",
    "routers/members.py:POST:/invitations/register": "invitation_register",
    "routers/members.py:POST:/applications/current/invitations": "member_invite",
    "routers/members.py:DELETE:/applications/current/invitations/{invitation_id}": "member_invite_cancel",
    "routers/members.py:GET:/applications/current/members": "member_list",
    "routers/members.py:PATCH:/applications/current/members/{user_id}": "member_update",

    # ── rent meter ────────────────────────────────────────
    "routers/rent_meter.py:POST:/rent/v2/budget/add": "rent_v2_budget_add",
    "routers/rent_meter.py:GET:/rent/v2/budget": "rent_v2_budget_retrieve",
    "routers/rent_meter.py:PUT:/rent/v2/budget": "rent_v2_budget_update",
    "routers/rent_meter.py:GET:/rent/v2/phones": "rent_v2_list",
    "routers/rent_meter.py:GET:/rent/v2/phones/{phone_id}/meter": "rent_v2_meter",
    "routers/rent_meter.py:POST:/rent/v2/phones/{phone_id}": "rent_v2_start",
    "routers/rent_meter.py:DELETE:/rent/v2/phones/{phone_id}": "rent_v2_stop",

    # ── rest policy ────────────────────────────────────────
    "routers/rest_policy.py:GET:/contacts/{contact_id}/agent-settings": "contact_agent_settings_retrieve",
    "routers/rest_policy.py:PUT:/contacts/{contact_id}/agent-settings": "contact_agent_settings_update",
    "routers/rest_policy.py:GET:/rest-policy/calendar": "rest_policy_calendar",
    "routers/rest_policy.py:GET:/rest-policy/detect": "rest_policy_detect",
    "routers/rest_policy.py:GET:/rest-policy/history": "rest_policy_history_list",
    "routers/rest_policy.py:GET:/rest-policy/locations": "rest_policy_location_list",
    "routers/rest_policy.py:GET:/rest-policy/me": "rest_policy_me_retrieve",
    "routers/rest_policy.py:GET:/rest-policy/me/status": "rest_policy_me_status",
    "routers/rest_policy.py:PUT:/rest-policy/me": "rest_policy_me_update",

    # ── assistant ────────────────────────────────────────
    "routers/ai_assistant.py:POST:/ai/ask/stream": "ai_assistant_ask",
    "routers/ai_assistant.py:POST:/ai/wizard": "ai_assistant_wizard",
}


# ── reading the routes ──────────────────────────────────────────────────────
def routers_of(tree, rel):
    """{var name: prefix} for APIRouter(...) assignments in this module."""
    out = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            f = node.value.func
            if (getattr(f, "id", None) or getattr(f, "attr", None)) != "APIRouter":
                continue
            kw = {k.arg: k.value for k in node.value.keywords}
            pre = kw["prefix"].value if isinstance(kw.get("prefix"), ast.Constant) else ""
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out[t.id] = pre
    return out


def route_call(dec):
    """The router.<method>(...) call in a decorator, unwrapping a mode wrapper.

    Returns (call, mode) — mode is "internal", "client" or "" for an ordinary
    route. A wrapper with anything else inside is ignored rather than guessed at.
    """
    if not isinstance(dec, ast.Call):
        return None, ""
    f = dec.func
    if isinstance(f, ast.Name) and f.id in MODE_WRAPPERS:
        if not dec.args or not isinstance(dec.args[0], ast.Call):
            return None, ""
        inner = dec.args[0]
        g = inner.func
        if isinstance(g, ast.Attribute) and g.attr in METHODS:
            return inner, f.id.replace("_route", "")
        return None, ""
    if isinstance(f, ast.Attribute) and f.attr in METHODS:
        return dec, ""
    return None, ""


def routes_in(path, rel):
    src = open(path, encoding="utf-8").read()
    tree = ast.parse(src)
    pre = routers_of(tree, rel)
    found = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for outer in node.decorator_list:
            dec, mode = route_call(outer)
            if dec is None:
                continue
            f = dec.func
            p = dec.args[0].value if dec.args and isinstance(dec.args[0], ast.Constant) else ""
            kw = {k.arg: k.value for k in dec.keywords}
            cur = kw["operation_id"].value if isinstance(kw.get("operation_id"), ast.Constant) else None
            found.append({
                "method": f.attr.upper(),
                "full": pre.get(getattr(f.value, "id", ""), "") + p,
                "func": node.name,
                "current": cur,
                "node": dec,
                "has_kw": "operation_id" in kw,
                "mode": mode,
            })
    return src, found


def source_files():
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", ".venv", "venv"}]
        for fn in sorted(files):
            if fn.endswith(".py"):
                rel = os.path.relpath(os.path.join(dirpath, fn), ROOT)
                if rel not in SKIP_FILES:
                    yield rel


# ── editing ─────────────────────────────────────────────────────────────────
def insert_kwarg(src: str, dec: ast.Call, opid: str) -> str:
    """Add operation_id=... as the last keyword of this decorator call."""
    lines = src.splitlines(keepends=True)
    starts = [0]
    for ln in lines:
        starts.append(starts[-1] + len(ln))
    end = starts[dec.end_lineno - 1] + dec.end_col_offset      # just past ')'
    close = src.rindex(")", 0, end)
    before = src[:close].rstrip()

    # A ')' alone on its own line means the call is laid out one keyword per
    # line: match it. Otherwise append inline and leave the paren where the
    # author put it, so a compact decorator stays compact.
    line_start = src.rfind("\n", 0, close) + 1
    own_line = not src[line_start:close].strip()

    if own_line:
        indent = re.match(r"\s*", src[line_start:close]).group(0) or "    "
        comma = "" if before.endswith(",") else ","
        return f'{before}{comma}\n{indent}operation_id="{opid}",\n{src[close:]}'
    sep = "" if before.endswith("(") else ", "
    return f'{before}{sep}operation_id="{opid}"{src[close:]}'


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="edit the files")
    ap.add_argument("--check", action="store_true", help="exit 1 if anything is unnamed or wrong")
    ap.add_argument("--emit", metavar="PATH",
                    help="write the operation ids as JSON, for the guide's index to validate against")
    args = ap.parse_args()

    named = missing = fixed = already = 0
    problems: list[str] = []
    seen: Counter[str] = Counter()

    for rel in source_files():
        path = os.path.join(ROOT, rel)
        try:
            src, found = routes_in(path, rel)
        except SyntaxError as e:
            problems.append(f"{rel}: cannot parse ({e})")
            continue
        if not found:
            continue

        edits = []
        for r in found:
            key = f'{rel}:{r["method"]}:{r["full"]}'
            want = OPERATION_IDS.get(key)
            if not want:
                missing += 1
                problems.append(f"UNNAMED  {key}  (def {r['func']})")
                continue
            seen[want] += 1
            named += 1
            if r["current"] == want:
                already += 1
                continue
            if r["has_kw"]:
                problems.append(f"DIFFERS  {key}: {r['current']!r} → {want!r} (edit by hand)")
                continue
            edits.append((r["node"], want))
            fixed += 1

        if edits and args.write:
            # bottom-up, so earlier offsets stay valid
            for node, want in sorted(edits, key=lambda e: e[0].end_lineno, reverse=True):
                src = insert_kwarg(src, node, want)
            ast.parse(src)                       # never write a file we broke
            open(path, "w", encoding="utf-8").write(src)

    for name, n in seen.items():
        if n > 1:
            problems.append(f"DUPLICATE operation_id {name!r} on {n} routes")

    verb = "added" if args.write else "to add"
    print(f"{named} routes named · {already} already correct · {fixed} {verb} · {missing} unnamed")
    for p in problems:
        print(" ", p)
    if args.emit:
        import json
        ops = {
            v: {"method": k.split(":")[1], "path": k.split(":", 2)[2],
                "source": k.split(":")[0],
                **({"mode": MODE_ONLY[v]} if v in MODE_ONLY else {})}
            for k, v in sorted(OPERATION_IDS.items(), key=lambda kv: kv[1])
        }
        with open(args.emit, "w", encoding="utf-8") as fh:
            json.dump({
                "note": "Generated by scripts/add_operation_ids.py --emit. Keyed by "
                        "operationId, the same id as in the OpenAPI schema at "
                        "/openapi.json, which owns the parameters and responses. "
                        "guide/_build_index.py validates every action's api: against this.",
                "mode_note": "An operation with \"mode\" is registered in that APP_MODE "
                             "only (@internal_route / @client_route), so it is absent "
                             "from the other one's schema by design.",
                "count": len(ops),
                "operations": ops,
            }, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        print(f"wrote {args.emit} ({len(ops)} operations)")

    if args.check and (missing or problems):
        return 1
    if not args.write and fixed:
        print("\nnothing written — rerun with --write")
    return 0


if __name__ == "__main__":
    sys.exit(main())
