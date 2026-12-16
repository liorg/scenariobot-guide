#!/usr/bin/env python3
"""Builds guide/index.json from the chapters' YAML frontmatter.

Run it after editing any chapter's frontmatter or headings:
    python3 guide/_build_index.py

Screen element ids live in guide/img/index.json, written by
guide/img/_generate_screens.py. Together with records.json (the retrieval
corpus), operations.json (the backend's operation ids) and openapi.public.json
(what api.grossman.bot actually exposes), these are the whole machine-readable
surface of the guide.
"""
import json, pathlib, re, sys

try:
    import yaml
except ImportError:
    sys.exit("pip install pyyaml")

GUIDE = pathlib.Path(__file__).resolve().parent
screens = json.loads((GUIDE / "img/index.json").read_text())["screens"]

ACTION_TYPES = {"highlight", "navigate-highlight"}
NO_CLARIFY = {"15-tips", "16-troubleshooting", "17-glossary"}   # cross-cutting: not something a user "means"

chapters, actions, problems = {}, {}, []

# The API's operation ids, written by the backend's
# scripts/add_operation_ids.py --emit. An action may name one in `api:`; it is
# checked here, so an endpoint that is renamed or removed breaks this build
# instead of leaving a dead reference in index.json.
OPS_FILE = GUIDE / "operations.json"
OPS = {}
if OPS_FILE.exists():
    _ops = json.loads(OPS_FILE.read_text("utf-8"))["operations"]
    OPS = _ops if isinstance(_ops, dict) else {o["operationId"]: o for o in _ops}
else:
    problems.append("operations.json is missing — api: on actions cannot be checked")
# The public spec served at api.grossman.bot/openapi.json. An action whose
# operation is not in it cannot be performed by the MCP agent — it stays a thing
# to point at on screen. Refresh with:
#   curl -s https://api.grossman.bot/openapi.json > openapi.public.json
PUBLIC_FILE = GUIDE / "openapi.public.json"
PUBLIC = None
if PUBLIC_FILE.exists():
    _spec = json.loads(PUBLIC_FILE.read_text("utf-8"))
    PUBLIC = {o["operationId"] for v in _spec["paths"].values() for o in v.values()
              if isinstance(o, dict) and "operationId" in o}
screen_only = []
for md in sorted(GUIDE.glob("[0-9]*.md")):
    text = md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        problems.append(f"{md.name}: no frontmatter")
        continue
    fm = yaml.safe_load(text.split("---\n", 2)[1])
    sc = fm.get("screen")
    sc = sc if isinstance(sc, list) else ([sc] if sc else [])
    for s in sc:
        if s not in screens:
            problems.append(f"{md.name}: unknown screen {s}")
        elif screens[s]["chapter"] != fm["id"]:
            problems.append(f"{md.name}: {s} is filed under {screens[s]['chapter']}")
    if fm["id"] != md.stem:
        problems.append(f"{md.name}: id is {fm['id']}")

    if not fm.get("label"):
        problems.append(f"{md.name}: no label (the short name shown on a button, English — translated via i18n/guide_chapters.json)")
    chapters[fm["id"]] = {
        "title": fm["title"],
        "label": fm.get("label"),
        "file": md.name,
        "html": md.stem + ".html",
        "url": fm.get("url"),
        "screens": sc,
        "two_fa": fm.get("two_fa"),
        "keywords": fm.get("keywords", []),
        "related": fm.get("related", []),
        "sections": re.findall(r"^## (.+)$", text, re.M),
        "actions": [a["id"] for a in fm.get("actions", [])],
    }

    for a in fm.get("actions", []):
        sc, tgt = a["screen"], a["target"]
        if a["type"] not in ACTION_TYPES:
            problems.append(f"{md.name}/{a['id']}: type {a['type']} is not one of {sorted(ACTION_TYPES)}")
        if sc not in screens:
            problems.append(f"{md.name}/{a['id']}: unknown screen {sc}")
        elif tgt not in screens[sc]["elements"]:
            problems.append(f"{md.name}/{a['id']}: {sc} has no element {tgt}")
        op = a.get("api")
        if op and OPS and op not in OPS:
            problems.append(f"{md.name}/{a['id']}: api -> {op} is not an operation id")
        if a["id"] in actions:
            problems.append(f"{md.name}/{a['id']}: action id already used in {actions[a['id']]['chapter']}")
        actions[a["id"]] = {
            "description": a["description"],
            "chapter": fm["id"],
            "screen": sc,
            "target": tgt,
            "type": a["type"],
            "url": screens[sc]["url"] if sc in screens else None,
            "element": screens[sc]["elements"][tgt] if sc in screens and tgt in screens[sc]["elements"] else None,
            # operationId only: /openapi.json owns the method, the path and the
            # schema. Copying them here would be a second source to drift.
            **({"api": {"operationId": op}} if op and op in OPS else {}),
            **({"mcp": op in PUBLIC} if op and PUBLIC is not None else {}),
        }
        if op and PUBLIC is not None and op not in PUBLIC:
            screen_only.append(f"{a['id']} -> {op}")

for cid, c in chapters.items():
    for r in c["related"]:
        if r not in chapters:
            problems.append(f"{cid}: related -> {r} does not exist")

(GUIDE / "index.json").write_text(json.dumps({
    "guide": "ScenarioBot user guide",
    "site": "https://liorg.github.io/scenariobot-guide",
    "language": "en",
    "language_note": (
        "This guide is written in English only. The product interface is not — it is "
        "translated into every enabled language and each user picks their own, so a "
        "reader may be looking at a screen in Hebrew, Arabic, Russian, German or "
        "Polish while reading this. Answer in the reader's language; quote UI labels "
        "as they appear here and expect the reader to see the translated wording. "
        "Chapter 22-languages covers how the interface language is chosen, and why "
        "the platform's own messages to a number follow that number's dial code "
        "rather than the reader's language."
    ),
    "note": ("One entry per chapter. Element-level ids are in img/index.json. \"label\" is the short "
             "name shown on a button (e.g. a clarifying question: Scenario · Bot (agent) · Schedule); "
             "translations are in i18n/guide_chapters.json under the chapter id."),
    "no_clarify": sorted(NO_CLARIFY),
    "api_note": (
        "An action with an \"api\" block names the backend operation behind it, by "
        "operationId — look the id up in openapi.public.json, a copy of the schema "
        "served at api.grossman.bot/openapi.json, for its method, path, parameters "
        "and responses. Actions without one are screen-only: a thing to point at, "
        "with no call of its own. operations.json lists every operation id in the "
        "backend, and is what this build validates against. \"mcp\": false marks an "
        "action whose operation is in operations.json but not in the public schema — "
        "the agent cannot perform it, only point at it."
    ),
    "action_types": {
        "highlight": "The screen's URL contains ids that cannot be typed — "
                     "the user has to already be on it. Point at the element.",
        "navigate-highlight": "Open the screen's url, then point at the element.",
    },
    "chapters": chapters,
    "actions": actions,
}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ── records.json — one flat record per retrievable thing ────────────────────
# index.json is for lookup by id; this is the retrieval corpus. Every record
# carries the same keys, so an embedder or an MCP tool can treat them alike.
def slug(h):
    return re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-")

records = []
for cid, c in chapters.items():
    records.append({
        "id": cid, "kind": "chapter", "text": c["title"],
        "chapter": cid, "url": c["url"],
        "keywords": c["keywords"], "html": c["html"],
    })
    seen = {}
    for h in c["sections"]:
        s = slug(h) or "section"
        seen[s] = seen.get(s, 0) + 1
        sid = s if seen[s] == 1 else f"{s}-{seen[s]}"
        records.append({
            "id": f"{cid}#{sid}", "kind": "section", "text": h,
            "chapter": cid, "url": c["url"], "html": f"{c['html']}#{sid}",
        })
for aid, a in actions.items():
    records.append({
        "id": aid, "kind": "action", "text": a["description"],
        "chapter": a["chapter"], "screen": a["screen"], "target": a["target"],
        "type": a["type"], "url": a["url"],
        **({"element": a["element"]} if a.get("element") else {}),
        **({"api": a["api"]} if a.get("api") else {}),
        **({"mcp": a["mcp"]} if "mcp" in a else {}),
    })

(GUIDE / "records.json").write_text(json.dumps({
    "note": ("One flat record per retrievable thing: a chapter, a section of a "
             "chapter, or an action. kind says which. An action's api block names "
             "the backend operation behind it; operations.json has them all."),
    "count": len(records),
    "records": records,
}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ── i18n/ — what the product shows the user, as translation sources ────────
# English only; the product's translation pipeline fills the other languages.
# Key = chapter id / action id, so it never changes when the text does. Existing
# translations are kept while their English source is unchanged, and dropped
# (to be translated again) when it changes.
def write_i18n(namespace, source):
    path = GUIDE / "i18n" / f"{namespace}.json"
    old = json.loads(path.read_text("utf-8")) if path.exists() else {}
    out = {"$namespace": namespace}
    for key, en in source.items():
        prev = old.get(key) or {}
        out[key] = {**prev, "en": en} if prev.get("en") == en else {"en": en}
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return len(source)
n_ch = write_i18n("guide_chapters", {cid: c["label"] for cid, c in chapters.items() if c.get("label")})
n_ac = write_i18n("guide_actions", {aid: a["description"] for aid, a in actions.items()})
print(f"i18n: guide_chapters {n_ch} · guide_actions {n_ac}")

by_kind = {}
for r in records:
    by_kind[r["kind"]] = by_kind.get(r["kind"], 0) + 1
print("records.json: " + " · ".join(f"{n} {k}" for k, n in sorted(by_kind.items())))

wired = sum(1 for a in actions.values() if "api" in a)
print(f"index.json: {len(chapters)} chapters, {len(actions)} actions ({wired} wired to the API), "
      f"{sum(len(c['keywords']) for c in chapters.values())} keywords, "
      f"{sum(len(c['sections']) for c in chapters.values())} sections")
if PUBLIC is None:
    print("openapi.public.json is missing — mcp: is not set on actions")
elif screen_only:
    print(f"screen-only (not in the public API): {len(screen_only)} actions, "
          f"{len({x.split(' -> ')[1] for x in screen_only})} operations")
    for x in sorted(screen_only): print("  ", x)
if problems:
    print("PROBLEMS:"); [print(" ", p) for p in problems]; sys.exit(1)
