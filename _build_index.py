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
        problems.append(f"{md.name}: no label (the short name shown on a button, English — translated via i18n/guide.json)")
    terms = fm.get("terms") or []
    if not isinstance(terms, list) or not all(isinstance(x, str) and x.strip() for x in terms):
        problems.append(f"{md.name}: terms must be a list of words")
        terms = []
    if any(re.search(r"[^\x00-\x7F]", x) for x in terms):
        problems.append(f"{md.name}: terms are English only — a question in another language is matched on its translation")
    if fm["id"] in NO_CLARIFY and terms:
        problems.append(f"{md.name}: has terms but is in NO_CLARIFY")
    chapters[fm["id"]] = {
        "title": fm["title"],
        "label": fm.get("label"),
        "label_key": "guideChapter" + "".join(p[:1].upper() + p[1:] for p in re.split(r"[^A-Za-z0-9]+", fm["id"]) if p),
        "file": md.name,
        "html": md.stem + ".html",
        "url": fm.get("url"),
        "screens": sc,
        "two_fa": fm.get("two_fa"),
        "keywords": [str(k) for k in fm.get("keywords", [])],
        "terms": terms,
        "related": fm.get("related", []),
        "sections": re.findall(r"^## (.+)$", text, re.M),
        "actions": [a["id"] for a in fm.get("actions", [])],
    }

    # every callout in a diagram needs a row in the table under it
    body = text.split("---\n", 2)[2]
    for img, table in re.findall(
            r"^!\[[^\]]*\]\(img/(screen-[a-z0-9-]+)\.svg\)\s*\n+((?:\|.*\n)+)", body, re.M):
        n_call = len(screens.get(img, {}).get("callouts", {}))
        if not n_call:
            continue                      # hand-drawn screen: no callout map to check
        nums = [int(x) for x in re.findall(r"^\|\s*\*\*(\d+)\*\*\s*\|", table, re.M)]
        if nums != list(range(1, n_call + 1)):
            problems.append(
                f"{md.name}: {img}.svg has {n_call} callouts, its table has rows {nums} "
                f"(expected 1..{n_call})")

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
            "description_key": "guideAction" + "".join(p[:1].upper() + p[1:] for p in re.split(r"[^A-Za-z0-9]+", a["id"]) if p),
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

# ── clarify.json → index.json "clarify": verb → chapters that offer it ──
CLARIFY = json.loads((GUIDE / "clarify.json").read_text("utf-8"))
_sections = {}   # chapter → its sections' text, for verbs with no action
for md in sorted(GUIDE.glob("[0-9]*.md")):
    body = md.read_text(encoding="utf-8").split("---\n", 2)[2]
    _sections[md.stem] = re.split(r"^## ", body, flags=re.M)
for key, words in CLARIFY["verbs"].items():
    if any(re.search(r"[^\x00-\x7F]", w) for w in words):
        problems.append(f"clarify.json: verb {key} — English only")
verb_chapters = {}
for key in CLARIFY["verbs"]:
    verbs = key.split("|")
    chs = {a["chapter"] for aid, a in actions.items() if aid.split("-")[0] in verbs}
    pat = CLARIFY.get("text", {}).get(key)
    if pat:
        chs |= {cid for cid, secs in _sections.items()
                if cid not in CLARIFY.get("text_exclude", [])
                and sum(bool(re.search(pat, s)) for s in secs) >= CLARIFY.get("min_sections", 2)}
    for c in CLARIFY.get("include", {}).get(key, []) + CLARIFY.get("exclude", {}).get(key, []):
        if c not in chapters:
            problems.append(f"clarify.json: {key} include/exclude -> {c} is not a chapter")
    chs |= set(CLARIFY.get("include", {}).get(key, []))
    chs -= set(CLARIFY.get("exclude", {}).get(key, []))
    verb_chapters[key] = sorted(c for c in chs if c in chapters and c not in NO_CLARIFY)
    if len(verb_chapters[key]) < 2:
        problems.append(f"clarify.json: verb {key} leads to {len(verb_chapters[key])} chapter(s) — nothing to ask")
_seen = {}
for cid, c in chapters.items():
    for w in c["terms"]:
        if w in _seen:
            problems.append(f"{cid}: term {w!r} is also in {_seen[w]}")
        _seen[w] = cid
    for v, words in CLARIFY["verbs"].items():
        for w in c["terms"]:
            if w in words:
                problems.append(f"{cid}: term {w!r} is also a verb ({v})")

# ── IDF per chapter: suggestions only, never fails the build ──
# A term should point at its own chapter: a word in few chapters' text. A word in many is a weak term
# ("number" is everywhere) and may make a vague question look specific.
_words = {cid: set(re.findall(r"[a-z][a-z-]{2,}", " ".join(s.lower() for s in secs))) for cid, secs in _sections.items()}
_df = {}
for ws in _words.values():
    for w in ws:
        _df[w] = _df.get(w, 0) + 1
_all_terms = {w for c in chapters.values() for w in c["terms"]}
_all_verbs = {w for ws in CLARIFY["verbs"].values() for w in ws}
weak = sorted((w, _df.get(w, 0)) for w in _all_terms if " " not in w and _df.get(w, 0) > len(chapters) // 2)
cands = {}
for cid, c in chapters.items():
    if cid in NO_CLARIFY:
        continue
    head = set(re.findall(r"[a-z][a-z-]{3,}", (c["title"] + " " + (c["label"] or "") + " " + " ".join(c["keywords"])).lower()))
    m = sorted(w for w in head if _df.get(w, 99) <= 2 and w not in _all_terms and w not in _all_verbs)
    if m:
        cands[cid] = m
if weak:
    print("clarify: terms in more than half the chapters (normal for the core nouns — check the rest):", ", ".join(f"{w} {n}" for w, n in weak))
if cands:
    print("clarify: candidate terms (title/label/keywords, in 1-2 chapters):")
    for cid, m in cands.items():
        print(f"   {cid}: {', '.join(m)}")

for cid, c in chapters.items():
    for r in c["related"]:
        if r not in chapters:
            problems.append(f"{cid}: related -> {r} does not exist")

# ── index.json — what the assistant (rag-api) and the UI read at runtime ──
# Only lookup data: chapter → title / button label / i18n key / screens, and the
# clarify rules. Everything else has one home: the text, URLs, keywords, sections
# and actions (with api / mcp) are records in records.json; related, two_fa and the
# rest stay in the frontmatter, where this build checks them.
(GUIDE / "index.json").write_text(json.dumps({
    "chapters": {cid: {"title": c["title"], "label": c["label"], "label_key": c["label_key"],
                       "screens": c["screens"]} for cid, c in chapters.items()},
    "no_clarify": sorted(NO_CLARIFY),
    "clarify": {"terms": {cid: c["terms"] for cid, c in chapters.items() if c["terms"]},
                "verbs": CLARIFY["verbs"], "verb_chapters": verb_chapters,
                "max_options": CLARIFY.get("max_options", 4),
                "messages": sorted(CLARIFY.get("messages", {}))},
}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ── records.json — one flat record per retrievable thing ────────────────────
# index.json is the runtime lookup; this is the retrieval corpus and the action catalogue. Every record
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

# ── i18n/guide.json — what the product shows the user, as one namespace file ──
# Same shape as the UI's own namespace files ({"$namespace": ..., key: "English"}),
# so the UI's pipeline merges it into fallback.en.json and translates it like the
# rest of the interface. English only. The key is derived from the id, so it never
# changes when the text does; index.json carries the chapter one as label_key.
def i18n_key(prefix, id_):
    return prefix + "".join(p[:1].upper() + p[1:] for p in re.split(r"[^A-Za-z0-9]+", id_) if p)
strings = {"$namespace": "guide"}
for cid, c in chapters.items():
    if c.get("label"):
        strings[c["label_key"]] = c["label"]
for aid, a in actions.items():
    strings[a["description_key"]] = a["description"]
strings.update(CLARIFY.get("messages", {}))   # guideClarifyQuestion, guideNoInfo, guideNotOnPage, guideVagueOnScreen
(GUIDE / "i18n").mkdir(exist_ok=True)
(GUIDE / "i18n" / "guide.json").write_text(json.dumps(strings, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"i18n/guide.json: {len(strings) - 1} strings")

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
# ── every cross-chapter link must land on a heading that exists, once ──
def _slug(h):
    """GitHub's heading slug: lowercase, drop all but word chars, spaces and
    hyphens, then spaces to hyphens. Leading hyphens from a stripped emoji are
    part of the anchor and are kept."""
    h = re.sub(r"[`*_]", "", h.strip().lower())
    h = re.sub(r"[^\w\s-]", "", h, flags=re.UNICODE)
    return re.sub(r"\s", "-", h)       # one hyphen per space, never collapsed

heads = {}
for md in sorted(GUIDE.glob("*.md")):
    body = md.read_text(encoding="utf-8")
    hs = [_slug(h) for h in re.findall(r"^#{2,6}\s+(.*)$", body, re.M)]
    heads[md.name] = hs
    for a in sorted({h for h in hs if hs.count(h) > 1}):
        problems.append(f"{md.name}: two headings both anchor to #{a} — "
                        f"a deep link can only reach the first")

for md in sorted(GUIDE.glob("*.md")):
    body = md.read_text(encoding="utf-8")
    for tgt, anc in re.findall(r"\]\(([0-9a-zA-Z-]+\.md)#([^)]+)\)", body):
        if tgt not in heads:
            problems.append(f"{md.name}: link to {tgt}#{anc} — no such file")
        elif anc not in heads[tgt]:
            problems.append(f"{md.name}: link to {tgt}#{anc} — no such heading")
    for anc in re.findall(r"\]\(#([^)]+)\)", body):
        if anc not in heads[md.name]:
            problems.append(f"{md.name}: link to #{anc} — no such heading here")

if problems:
    print("PROBLEMS:"); [print(" ", p) for p in problems]; sys.exit(1)
