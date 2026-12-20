"""Screen diagrams, part 2. Colours are src/theme.js; labels are src/i18n/en.js."""
import pathlib, html, json

OUT = pathlib.Path(__file__).resolve().parent   # guide/img
OUT.mkdir(parents=True, exist_ok=True)
INDEX = {}

STYLE = """
  <style>
    .bg{fill:#F7F9FC}.panel{fill:#FFFFFF;stroke:#E4EAF4;stroke-width:1.5}
    .sub{fill:#F1F5F9;stroke:#E4EAF4;stroke-width:1}.line{stroke:#E4EAF4}
    .t{font-family:'Segoe UI',Tahoma,sans-serif;fill:#1A2332}
    .t-mut{font-family:'Segoe UI',Tahoma,sans-serif;fill:#8896A7}
    .t-dis{font-family:'Segoe UI',Tahoma,sans-serif;fill:#BCC5D3}
    .b{font-weight:700}.mono{font-family:Consolas,'JetBrains Mono',monospace}
    .cal{fill:#7048E8}
    .cal-t{font-family:'Segoe UI',Tahoma,sans-serif;fill:#FFF;font-weight:700;font-size:11px}
    .dash{stroke:#7048E8;stroke-width:1.2;stroke-dasharray:3 3;fill:none}
    @media (prefers-color-scheme:dark){
      .bg{fill:#0F1420}.panel{fill:#171D2B;stroke:#2A3347}.sub{fill:#1F2738;stroke:#2A3347}
      .line{stroke:#2A3347}.t{fill:#E6EAF2}.t-mut{fill:#7D8899}.t-dis{fill:#4F5A6B}
      .cal{fill:#9775FA}.dash{stroke:#9775FA}
    }
  </style>
"""
C = dict(pri="#3B5BDB", priL="#EEF2FF", ok="#2F9E44", okL="#EBFBEE",
         warn="#E67700", warnL="#FFF9DB", bad="#C92A2A", badL="#FFF5F5",
         wa="#075E54", waBtn="#128C7E", waBg="#ECE5DD", waOut="#DCF8C6")

class Dia:
    def __init__(self, name, w, h, title, chapter, url):
        self.name, self.w, self.h, self.title = name, w, h, title
        self.chapter, self.url = chapter, url
        self.el, self.notes, self.n = [], [], 0
    # ── primitives ───────────────────────────────────────────────────────
    def rect(self, id_, x, y, w, h, cls="panel", rx=8, style=None):
        st = f' style="{style}"' if style else ""
        self.el.append(f'  <rect id="{id_}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"{st}/>')
    def text(self, id_, x, y, s, size=12, cls="t", anchor="start", style=None):
        st = f' style="{style}"' if style else ""
        self.el.append(f'  <text id="{id_}" x="{x}" y="{y}" font-size="{size}" class="{cls}" '
                       f'text-anchor="{anchor}"{st}>{html.escape(s)}</text>')
    def line(self, x1, y1, x2, y2):
        self.el.append(f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="line"/>')
    def raw(self, s): self.el.append("  " + s)
    def chip(self, id_, x, y, w, label, fg, bg, size=9):
        self.rect(id_, x, y, w, 18, cls="", rx=9, style=f"fill:{bg}")
        self.text(id_ + "-text", x + w/2, y + 13, label, size, "t b", "middle", f"fill:{fg}")
    def btn(self, id_, x, y, w, label, kind="ghost", h=28):
        fill = {"primary": C["pri"], "danger": C["badL"], "ghost": None, "off": "#E4EAF4"}[kind]
        if kind == "ghost":
            self.rect(id_, x, y, w, h, cls="panel", rx=8)
            self.text(id_ + "-label", x + w/2, y + h/2 + 4, label, 11, "t b", "middle")
        else:
            stroke = f";stroke:{C['bad']}33" if kind == "danger" else ""
            self.rect(id_, x, y, w, h, cls="", rx=8, style=f"fill:{fill}{stroke}")
            fg = {"primary": "#FFFFFF", "danger": C["bad"], "off": "#8896A7"}[kind]
            self.text(id_ + "-label", x + w/2, y + h/2 + 4, label, 11, "t b", "middle", f"fill:{fg}")
    def tabs(self, prefix, x, y, items, active=0, w=None):
        cx = x
        for i, lbl in enumerate(items):
            tw = w or max(74, 9 + 7.2 * len(lbl))
            on = i == active
            self.rect(f"{prefix}-{i}", cx, y, tw, 30, cls="" if on else "sub", rx=8,
                      style=f"fill:{C['priL']};stroke:{C['pri']}" if on else None)
            self.text(f"{prefix}-{i}-label", cx + tw/2, y + 19, lbl, 10,
                      "t b" if on else "t-mut", "middle", f"fill:{C['pri']}" if on else None)
            cx += tw + 6
        return cx
    def head(self, prefix, x, y, w, cols, h=30):
        self.rect(f"{prefix}-head", x, y, w, h, cls="sub", rx=0)
        for key, cx, lbl in cols:
            self.text(f"{prefix}-th-{key}", cx, y + h/2 + 4, lbl.upper(), 9, "t-mut b")
    # ── annotation ───────────────────────────────────────────────────────
    def note(self, target_id, desc, x, y, leader=None):
        self.n += 1
        self.el.append(f'  <g id="callout-{self.n}">\n'
                       f'    <circle cx="{x}" cy="{y}" r="11" class="cal"/>\n'
                       f'    <text x="{x}" y="{y+4}" class="cal-t" text-anchor="middle">{self.n}</text>\n'
                       f'  </g>')
        if leader:
            self.el.append(f'  <path class="dash" d="M {leader[0]} {leader[1]} L {leader[2]} {leader[3]}"/>')
        self.notes.append((self.n, target_id, desc))
    def save(self):
        doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
               f'width="{self.w}" height="{self.h}" role="img" aria-label="{html.escape(self.title)}">\n'
               f'  <title>{html.escape(self.title)}</title>\n{STYLE}\n'
               f'  <rect class="bg" x="0" y="0" width="{self.w}" height="{self.h}" rx="10"/>\n'
               + "\n".join(self.el) + "\n</svg>\n")
        (OUT / f"{self.name}.svg").write_text(doc, encoding="utf-8")
        INDEX[self.name] = {
            "title": self.title, "chapter": self.chapter, "url": self.url,
            "elements": {tid: desc for _, tid, desc in self.notes},
            "callouts": {str(n): tid for n, tid, _ in self.notes},
        }
        print(f"{self.name}.svg  {len(doc):>6}b  {len(self.notes)} callouts")

# ══════════════════════════════════════════════════ phone detail ══
d = Dia("screen-phone-detail", 820, 330, "A phone's own screen", "03-phones", "/phones/<phone>/calls")
d.btn("pd-back", 24, 20, 78, "Back")
d.rect("pd-header", 24, 60, 772, 70)
d.raw('<circle id="pd-avatar" cx="66" cy="95" r="24" style="fill:#DBEAFE"/>')
d.text("pd-avatar-letter", 66, 101, "S", 18, "t b", "middle", f"fill:{C['pri']}")
d.text("pd-name", 104, 90, "Sales", 15, "t b")
d.text("pd-number", 104, 108, "972501234567", 12, "t-mut")
d.chip("pd-rent-clock", 230, 86, 92, "0:42:10", C["pri"], C["priL"], 11)
d.raw(f'<circle id="pd-status-dot" cx="700" cy="95" r="5" style="fill:{C["ok"]}"/>')
d.text("pd-status", 714, 100, "Active", 12, "t b", "start", f"fill:{C['ok']}")
d.rect("pd-body", 24, 142, 772, 164)
d.tabs("pd-tab", 40, 152, ["📞 Calls", "👥 Bots (Agents)", "📱 SMS", "📧 Mail"], 0)
d.line(24, 194, 796, 194)
d.text("pd-content", 410, 250, "the selected tab's content", 12, "t-mut", "middle")
d.note("pd-back", "Back to the phone list", 814, 34, (803, 34, 106, 34))
d.note("pd-header", "The phone itself — name, number, live status", 814, 95, (803, 95, 800, 95))
d.note("pd-rent-clock", "Rental countdown — only on a rented phone", 276, 62)
d.note("pd-tab-0", "Calls — the WhatsApp conversations", 77, 320)
d.note("pd-tab-1", "Bots (Agents) — who this phone can talk to", 182, 320)
d.note("pd-tab-2", "SMS — rented phones only", 287, 320)
d.note("pd-tab-3", "Mail — every phone has an address", 367, 320)
d.save()

# ══════════════════════════════════════════════════ calls list ══
SECS = [("unsynced", "Unidentified — waiting to connect", [("~Dana", "972541234567", "amber")]),
        ("active", "Active", [("Avi Cohen", "Yes please", "ok"), ("Noa", "Thanks!", "ok")]),
        ("inactive", "Inactive", [("Old lead", "972500000000", "mut")]),
        ("unwanted", "Unwanted — asked to stop", [("Ron", "972509998888", "bad")])]
ROW, PAD = 52, 12
height = 56 + sum(18 + PAD*2 + ROW*len(r) + 14 for _, _, r in SECS) + 14
d = Dia("screen-calls-list", 760, height, "The conversation list", "12-chat-view", "/phones/<phone>/calls")
d.text("cl-count", 28, 36, "4 active bots (agents) · 2 unidentified · 1 inactive · 1 unwanted", 12, "t-mut b")
d.btn("cl-refresh", 652, 20, 84, "Refresh", "ghost", 26)
y = 56
for sec, title, rows in SECS:
    d.text(f"cl-{sec}-title", 28, y + 10, f"{title} · {len(rows)}", 11, "t-mut b")
    ph = PAD*2 + ROW*len(rows)
    d.rect(f"cl-{sec}", 24, y + 18, 712, ph, rx=10)
    for i, (nm, sub, tone) in enumerate(rows):
        ry = y + 18 + PAD + i*ROW
        col = {"amber": "#F59F00", "ok": C["pri"], "mut": "#868E96", "bad": C["bad"]}[tone]
        dash = ' stroke-dasharray="4 3"' if tone == "amber" else (' stroke-dasharray="1 3"' if tone == "mut" else "")
        d.raw(f'<circle id="cl-{sec}-{i}-avatar" cx="62" cy="{ry+26}" r="18" fill="{col}" '
              f'fill-opacity="0.15" stroke="{col}" stroke-width="2"{dash}/>')
        d.text(f"cl-{sec}-{i}-initial", 62, ry + 32, nm.lstrip("~")[0], 15, "t b", "middle", f"fill:{col}")
        d.text(f"cl-{sec}-{i}-name", 92, ry + 23, nm, 13, "t b")
        if tone == "mut":
            d.chip(f"cl-{sec}-{i}-badge", 168, ry + 11, 60, "Inactive", "#868E96", "#F1F3F5")
        if tone == "bad":
            d.chip(f"cl-{sec}-{i}-badge", 134, ry + 11, 76, "⛔ Unwanted", C["bad"], C["badL"])
        d.text(f"cl-{sec}-{i}-last", 92, ry + 40, sub, 11, "t-mut")
        d.text(f"cl-{sec}-{i}-time", 700, ry + 23, "14:05", 11, "t-mut", "end")
        if tone in ("amber", "mut"):
            d.btn(f"cl-{sec}-{i}-connect", 540, ry + 12, 84, "Connect", "primary", 26)
    y += 18 + ph + 14
d.note("cl-unsynced", "Not identified yet — a ~ before the name, dashed ring", 748, 100, (737, 100, 739, 100))
d.note("cl-active", "Active — the handshake finished", 748, 196, (737, 196, 739, 196))
d.note("cl-inactive", "Inactive — set aside, still listed", 748, 344, (737, 344, 739, 344))
d.note("cl-unsynced-0-connect", "Connect — links a bot (agent), or brings an inactive one back", 510, 96, (521, 96, 536, 96))
d.note("cl-unwanted-0-badge", "Unwanted — this number asked to stop. No Connect, no sending, ever", 748, 440, (737, 440, 739, 440))
d.save()

# ══════════════════════════════════════════════════ contacts ══
d = Dia("screen-contacts", 760, 300, "The bots (agents) tab", "04-contacts", "/phones/<phone>/contacts")
d.text("ct-title", 28, 36, "12 Bots (Agents)", 14, "t b")
d.rect("ct-search", 420, 20, 180, 28, cls="sub", rx=8)
d.text("ct-search-ph", 436, 39, "Search…", 11, "t-mut")
d.btn("ct-add", 600, 20, 134, "+ Add Bot (Agent)", "primary")
d.rect("ct-list", 24, 60, 712, 216, rx=10)
cols = [("name", 56, "Name"), ("number", 250, "Number"), ("status", 420, "Status"), ("lang", 540, "Lang")]
d.head("ct", 24, 60, 712, cols)
for i, (nm, num, st, tone, lang) in enumerate([
        ("Avi Cohen", "972541234567", "active", C["ok"], "he"),
        ("Dana", "972501112222", "new", "#F59F00", "en"),
        ("Old lead", "972500000000", "inactive", "#868E96", "he")]):
    ry = 90 + i * 56
    d.line(24, ry, 736, ry)
    d.raw(f'<circle id="ct-{i}-avatar" cx="40" cy="{ry+28}" r="14" fill="{C["pri"]}" fill-opacity="0.15"/>')
    d.text(f"ct-{i}-initial", 40, ry + 33, nm[0], 11, "t b", "middle", f"fill:{C['pri']}")
    d.text(f"ct-{i}-name", 62, ry + 33, nm, 12, "t b")
    d.text(f"ct-{i}-number", 250, ry + 33, num, 11, "t mono")
    d.chip(f"ct-{i}-status", 420, ry + 19, 62, st, tone, {"#2F9E44":"#EBFBEE","#F59F00":"#FFF9DB","#868E96":"#F1F3F5"}[tone])
    d.text(f"ct-{i}-lang", 546, ry + 33, lang, 11, "t-mut mono")
    d.text(f"ct-{i}-edit", 690, ry + 33, "Edit", 11, "t b", "start", f"fill:{C['pri']}")
d.note("ct-add", "Add Bot (Agent) — starts the PING handshake", 748, 34, (737, 34, 738, 34))
d.note("ct-search", "Search by name or number", 410, 34, (399, 34, 416, 34))
d.note("ct-0-status", "The bot (agent) state — active, new, draft, inactive", 486, 118)
d.note("ct-0-lang", "Language used for the PING and the bot's messages", 586, 118)
d.note("ct-0-edit", "Edit — name, email, language", 748, 118, (737, 118, 718, 118))
d.save()

# ══════════════════════════════════════════════════ scenarios ══
d = Dia("screen-scenarios", 790, 336, "The scenarios tab", "05-scenarios", "/phones/scenarios")
d.tabs("sc-tab", 24, 16, ["My phones", "Scenarios", "Templates"], 1)
d.text("sc-title", 28, 76, "2 scenarios", 14, "t b")
d.btn("sc-filter", 430, 58, 190, "📱 All phones  \u25be", "ghost", 30)
d.btn("sc-new", 630, 58, 106, "+ New", "primary", 30)
for i, (nm, desc, st, col, bg, ph) in enumerate([
        ("welcome_flow", "greets a new lead", "active", C["ok"], C["okL"], "Sales · 972501234567"),
        ("survey", "three questions", "draft", "#868E96", "#F1F3F5", "Support · 972502222222")]):
    ry = 108 + i * 104
    d.rect(f"sc-{i}", 24, ry, 712, 92, rx=12)
    d.text(f"sc-{i}-name", 44, ry + 24, nm, 14, "t b")
    d.text(f"sc-{i}-desc", 44, ry + 42, desc, 11, "t-mut")
    d.chip(f"sc-{i}-phone", 44, ry + 54, 184, f"📱 {ph}", C["pri"], C["priL"], 9)
    d.chip(f"sc-{i}-contact", 236, ry + 54, 180, "🤖 bot · 972541234567", C["pri"], C["priL"], 9)
    d.chip(f"sc-{i}-status", 430, ry + 32, 58, st, col, bg)
    d.btn(f"sc-{i}-design", 500, ry + 28, 88, "🧩 Design", "ghost", 26)
    d.btn(f"sc-{i}-playback", 596, ry + 28, 92, "▶ Playback", "ghost", 26)
    d.text(f"sc-{i}-delete", 712, ry + 46, "🗑", 13, "t-mut", "middle")
d.note("sc-tab-1", "Scenarios sits next to My phones — not inside a phone", 282, 31, (271, 31, 262, 31))
d.note("sc-filter", "Every phone, or just one — the filter is in the address", 410, 73, (421, 73, 427, 73))
d.note("sc-new", "New scenario — on \u201cAll phones\u201d you pick the phone first", 760, 73, (749, 73, 740, 73))
d.note("sc-0-phone", "Which phone it belongs to — shown only on \u201cAll phones\u201d", 134, 318)
d.note("sc-0-contact", "The bot (agent) this scenario talks to", 326, 318)
d.note("sc-0-status", "draft or active — only an active one runs", 459, 318)
d.note("sc-0-design", "Design — opens the canvas", 544, 318)
d.note("sc-0-playback", "Playback — replay it without sending", 642, 318)
d.save()

# ══════════════════════════════════════════════════ templates ══
d = Dia("screen-templates", 780, 300, "The templates tab", "08-templates", "/phones/templates/<phone>")
d.tabs("tpl-filter", 24, 20, ["All", "Pending", "Approved", "Rejected"], 2)
d.btn("tpl-new", 640, 18, 114, "+ New template", "primary")
d.rect("tpl-list", 24, 62, 730, 214, rx=10)
cols = [("name", 44, "Name"), ("lang", 250, "Lang"), ("category", 320, "Category"),
        ("status", 450, "Status"), ("published", 560, "Published")]
d.head("tpl", 24, 62, 730, cols)
for i, (nm, lang, cat, st, col, bg, pub) in enumerate([
        ("check_contact", "en_US", "UTILITY", "approved", C["ok"], C["okL"], True),
        ("welcome", "he", "UTILITY", "pending", C["warn"], C["warnL"], False),
        ("promo_sept", "he", "MARKETING", "rejected", C["bad"], C["badL"], False)]):
    ry = 92 + i * 56
    d.line(24, ry, 754, ry)
    d.text(f"tpl-{i}-name", 44, ry + 33, nm, 12, "t b mono")
    d.text(f"tpl-{i}-lang", 250, ry + 33, lang, 11, "t-mut mono")
    d.text(f"tpl-{i}-category", 320, ry + 33, cat, 10, "t-mut")
    d.chip(f"tpl-{i}-status", 450, ry + 19, 70, st, col, bg)
    d.text(f"tpl-{i}-published", 578, ry + 33, "yes" if pub else "no", 11,
           "t b" if pub else "t-mut", "start", f"fill:{C['ok']}" if pub else None)
    d.text(f"tpl-{i}-actions", 712, ry + 33, "Edit · Delete", 10, "t-mut", "middle")
d.note("tpl-filter-2", "Filter by status — the counts come from the server", 128, 300 - 10)
d.note("tpl-new", "New template — saves as a draft, nothing is sent yet", 768, 32, (757, 32, 756, 32))
d.note("tpl-0-status", "approved is the provider's answer, not yours", 485, 290)
d.note("tpl-0-published", "Published — only a published template can be used in a scenario", 594, 290)
d.note("tpl-1-actions", "Editing a published template is blocked — unpublish first", 712, 290)
d.save()

# ══════════════════════════════════════════════════ schedules ══
d = Dia("screen-schedules", 820, 286, "The schedules screen", "09-schedules", "/scheduling")
d.text("sh-title", 28, 36, "⏰ Scheduling", 15, "t b")
d.text("sh-count", 150, 36, "6 schedules", 12, "t-mut")
d.rect("sh-phone-filter", 480, 18, 150, 28, cls="sub", rx=8)
d.text("sh-phone-filter-label", 496, 37, "All phones ▾", 11, "t-mut")
d.btn("sh-new", 646, 18, 110, "+ New schedule", "primary")
d.rect("sh-table", 24, 60, 772, 212, rx=10)
cols = [("name", 44, "Name"), ("scenario", 190, "Scenario"), ("type", 330, "Type"),
        ("phone", 410, "Phone"), ("next", 540, "Next run"), ("status", 670, "Status")]
d.head("sh", 24, 60, 772, cols)
for i, (nm, sc, tp, nxt, st, col, bg) in enumerate([
        ("daily_ping", "welcome_flow", "cron", "today 18:00", "active", C["ok"], C["okL"]),
        ("one_off", "survey", "once", "14/11 09:30", "paused", "#868E96", "#F1F3F5"),
        ("manual_run", "welcome_flow", "manual", "—", "active", C["ok"], C["okL"])]):
    ry = 90 + i * 54
    d.line(24, ry, 796, ry)
    d.text(f"sh-{i}-name", 44, ry + 32, nm, 12, "t b mono")
    d.text(f"sh-{i}-scenario", 190, ry + 32, sc, 11, "t")
    d.chip(f"sh-{i}-type", 330, ry + 18, 56, tp, C["pri"], C["priL"])
    d.text(f"sh-{i}-phone", 410, ry + 32, "972501234567", 10, "t-mut mono")
    d.text(f"sh-{i}-next", 540, ry + 32, nxt, 11, "t")
    d.chip(f"sh-{i}-status", 670, ry + 18, 58, st, col, bg)
    d.text(f"sh-{i}-run", 764, ry + 32, "▶", 13, "t", "middle", f"fill:{C['ok']}")
d.note("sh-new", "New schedule — scenario, phone, when", 808, 32, (797, 32, 756, 32))
d.note("sh-phone-filter", "Filter to one phone", 466, 32, (477, 32, 476, 32))
d.note("sh-0-type", "cron, once or manual", 358, 276)
d.note("sh-0-next", "When it fires next — the clearest sign it is really set up", 574, 276)
d.note("sh-0-run", "Run it now, without waiting", 764, 276)
d.save()

# ══════════════════════════════════════════════════ executions ══
d = Dia("screen-executions", 840, 280, "Parallel executions", "13-executions", "/executions")
d.text("ex-title", 28, 34, "Parallel Executions", 15, "t b")
d.text("ex-sub", 28, 52, "one scenario, many phones, one bot (agent)", 11, "t-mut")
d.btn("ex-refresh", 646, 22, 40, "⟳", "ghost", 26)
d.btn("ex-new", 694, 22, 116, "+ New Execution", "primary", 26)
d.rect("ex-table", 24, 70, 792, 186, rx=10)
cols = [("contact", 44, "Bot (Agent)"), ("job", 190, "Run / JOB"), ("phones", 320, "Phones"),
        ("source", 440, "Source"), ("templates", 560, "Templates"), ("status", 680, "Status")]
d.head("ex", 24, 70, 792, cols)
for i, (job, st, col, bg) in enumerate([("run_1130 JOB", "pending 3", C["pri"], C["priL"]),
                                        ("run_0900 JOB", "running", C["ok"], C["okL"])]):
    ry = 100 + i * 58
    d.line(24, ry, 816, ry)
    d.text(f"ex-{i}-contact", 44, ry + 26, "+972541234567", 11, "t b mono")
    d.text(f"ex-{i}-contact-name", 44, ry + 42, "Dana", 10, "t-mut")
    d.text(f"ex-{i}-job", 190, ry + 26, job, 11, "t b")
    d.text(f"ex-{i}-job-type", 190, ry + 42, "manual", 10, "t-mut")
    d.raw(f'<g id="ex-{i}-phones">')
    for k in range(2):
        d.chip(f"ex-{i}-phone-{k}", 320 + k*52, ry + 18, 48, "…4567", C["pri"], C["priL"], 8)
    d.raw("</g>")
    d.text(f"ex-{i}-source", 440, ry + 34, "welcome_flow", 11, "t")
    d.text(f"ex-{i}-templates", 560, ry + 26, "2", 11, "t b")
    d.text(f"ex-{i}-prefix", 560, ry + 42, "run_1130_*", 9, "t-mut mono")
    d.chip(f"ex-{i}-status", 680, ry + 22, 72, st, col, bg)
    d.btn(f"ex-{i}-run", 762, ry + 18, 44, "▶", "primary" if i else "off", 24)
d.note("ex-new", "New Execution — the four-step wizard", 828, 36, (817, 36, 812, 36))
d.note("ex-0-phones", "The target phones — first two, then +n", 346, 270)
d.note("ex-0-templates", "How many templates were copied, and their prefix", 590, 270)
d.note("ex-0-status", "pending n = the Scheduler has not picked the jobs up yet", 716, 270)
d.note("ex-0-run", "Run — disabled while anything is pending", 784, 270)
d.save()

# ══════════════════════════════════════════════════ sms ══
d = Dia("screen-sms", 760, 300, "SMS on a rented phone", "21-sms", "/phones/<phone>/sms")
d.text("sms-title", 28, 36, "24 SMS messages", 14, "t b")
d.rect("sms-search", 520, 20, 214, 28, cls="sub", rx=8)
d.text("sms-search-ph", 536, 39, "Search sender or text…", 11, "t-mut")
d.rect("sms-list", 24, 60, 710, 216, rx=10)
for i, (who, body, n) in enumerate([
        ("+972541112222", "Your code is 4921", "3"),
        ("BANK", "Transaction approved", "11"),
        ("Unknown sender", "Welcome!", "1")]):
    ry = 72 + i * 68
    if i: d.line(40, ry - 6, 718, ry - 6)
    d.raw(f'<circle id="sms-{i}-avatar" cx="66" cy="{ry+24}" r="18" fill="{C["pri"]}" fill-opacity="0.15"/>')
    d.text(f"sms-{i}-icon", 66, ry + 30, "✉", 15, "t b", "middle", f"fill:{C['pri']}")
    d.text(f"sms-{i}-sender", 98, ry + 20, who, 12, "t b mono" if who[0] == "+" else "t b")
    d.chip(f"sms-{i}-count", 230, ry + 8, 30, n, C["pri"], C["priL"])
    d.text(f"sms-{i}-preview", 98, ry + 40, body, 11, "t-mut")
    d.text(f"sms-{i}-time", 700, ry + 20, "13/11 09:12", 10, "t-mut", "end")
d.note("sms-0-sender", "One row per sender — tap to open the conversation", 748, 96, (737, 96, 714, 96))
d.note("sms-0-count", "How many messages from that sender", 272, 84)
d.note("sms-2-sender", "Messages with no readable sender land here", 748, 232, (737, 232, 714, 232))
d.note("sms-search", "Search covers the sender and the text", 506, 34, (517, 34, 516, 34))
d.save()

# ════════════════════════════════════════════════════════ plan ══
d = Dia("screen-plan", 820, 420, "Plan and billing", "25-plans", "/settings/plan")
d.rect("plan-dialog", 24, 18, 772, 384, rx=14)
d.text("plan-title", 48, 48, "Settings", 15, "t b")
d.tabs("plan-tab", 48, 66, ["👤 Personal", "💎 Plan", "💳 Billing", "🌍 Language", "🔐 Two-step"], 1)
d.line(24, 108, 796, 108)

d.text("plan-current-label", 48, 136, "CURRENT PLAN", 9, "t-mut b")
d.text("plan-current", 48, 160, "Advanced", 17, "t b")
d.chip("plan-price", 152, 144, 92, "$149 / month", C["pri"], C["priL"], 10)
d.btn("plan-change", 640, 142, 132, "Change plan", "primary")

d.text("plan-usage-label", 48, 196, "USAGE", 9, "t-mut b")
d.rect("plan-usage", 48, 206, 724, 112, cls="sub", rx=10)
for i, (name, used, limit, cooling) in enumerate([("Phones", 3, 5, 0),
                                                   ("Bots (agents)", 9, 10, 2),
                                                   ("Schedules", 14, None, 0)]):
    ry = 222 + i * 32
    d.text(f"plan-res-{i}", 68, ry + 14, name, 11, "t b")
    full = limit or 20
    frac = min(used / full, 1.0)
    d.raw(f'<rect id="plan-bar-{i}-bg" x="212" y="{ry+5}" width="320" height="12" rx="6" '
          f'style="fill:#E4EAF4"/>')
    col = C["warn"] if limit and used / limit >= 0.8 else C["pri"]
    d.raw(f'<rect id="plan-bar-{i}" x="212" y="{ry+5}" width="{int(320*frac)}" height="12" rx="6" '
          f'style="fill:{col}"/>')
    label = f"{used} of {limit}" if limit else f"{used} · unlimited"
    d.text(f"plan-count-{i}", 552, ry + 15, label, 11, "t-mut")
    if cooling:
        d.chip(f"plan-cooling", 660, ry + 2, 100, f"⏳ {cooling} freeing up", C["warn"], C["warnL"], 9)

d.rect("plan-balance", 48, 334, 724, 54, cls="", rx=10, style=f"fill:{C['priL']}")
d.text("plan-balance-label", 68, 356, "BALANCE DUE", 9, "t-mut b")
d.text("plan-balance-amt", 68, 378, "$298", 17, "t b", style=f"fill:{C['pri']}")
d.text("plan-balance-hint", 150, 378, "Advanced · November, plus 2 phone rentals", 11, "t-mut")
d.btn("plan-pay", 640, 348, 112, "Pay now", "primary")

d.note("plan-tab-1", "The 💎 tab — 💳 Billing is next to it", 196, 128, (196, 118, 196, 96))
d.note("plan-usage", "What you use against what the plan allows", 36, 262, (47, 262, 60, 262))
d.note("plan-cooling", "Slots freeing up — removed bots (agents) hold theirs for 24 hours", 790, 256, (779, 256, 764, 256))
d.note("plan-change", "Change plan — nothing is deleted when you go down", 790, 156, (779, 156, 776, 156))
d.note("plan-balance", "What the 💳 Billing tab owes — charges minus payments", 36, 362, (47, 362, 60, 362))
d.note("plan-pay", "Pay the whole balance, when you choose to", 790, 362, (779, 362, 756, 362))
d.save()

# ═════════════════════════════════════════════════════════ mail ══
d = Dia("screen-mail", 780, 320, "The mail tab", "24-mail", "/phones/<phone>/mail")
d.text("mail-title", 28, 36, "3 senders", 14, "t b")
d.rect("mail-search", 520, 20, 234, 28, cls="sub", rx=8)
d.text("mail-search-ph", 536, 39, "Search sender, subject or text", 11, "t-mut")
d.rect("mail-list", 24, 60, 730, 236, rx=10)
for i, (who, subj, body, n, status) in enumerate([
        ("noreply@bank.co.il", "Your verification code", "Your code is 482913. It expires in…", "4", "ok"),
        ("alerts@shop.com",    "Order confirmed",        "Thanks for your order #8812",       "9", "stale"),
        ("Unknown sender",     "",                       "Welcome aboard!",                   "1", None)]):
    ry = 72 + i * 76
    if i:
        d.line(40, ry - 8, 738, ry - 8)
    d.raw(f'<circle id="mail-{i}-avatar" cx="66" cy="{ry+26}" r="18" fill="{C["pri"]}" fill-opacity="0.15"/>')
    d.text(f"mail-{i}-icon", 66, ry + 32, "@", 15, "t b", "middle", f"fill:{C['pri']}")
    d.text(f"mail-{i}-sender", 98, ry + 18, who, 11,
           "t b mono" if "@" in who else "t b")
    d.chip(f"mail-{i}-count", 258, ry + 6, 30, n, C["pri"], C["priL"])
    if subj:
        d.text(f"mail-{i}-subject", 98, ry + 38, subj, 11, "t b")
    d.text(f"mail-{i}-preview", 98, ry + (56 if subj else 38), body, 11, "t-mut")
    if status == "ok":
        d.chip(f"mail-{i}-status", 560, ry + 6, 112, "Sent to scenario", C["ok"], C["okL"])
    elif status == "stale":
        d.chip(f"mail-{i}-status", 560, ry + 6, 112, "Too old, not sent", C["warn"], C["warnL"])
    d.text(f"mail-{i}-time", 722, ry + 18, "23/11 20:14", 10, "t-mut", "end")
d.note("mail-title", "How many senders have written to this phone", 136, 36, (125, 36, 112, 36))
d.note("mail-search", "Search covers the sender, the subject and the body", 506, 34, (517, 34, 516, 34))
d.note("mail-0-sender", "One row per sender, not per message", 20, 90, (31, 90, 92, 90))
d.note("mail-0-count", "How many mails that sender has sent", 300, 84)
d.note("mail-0-status", "Whether a scenario actually received it", 768, 86, (757, 86, 676, 86))
d.save()

# ══════════════════════════════════════════════════ api explorer ══
d = Dia("screen-api", 820, 320, "The API console", "18-api-explorer", "/api")
d.text("api-title", 28, 36, "API Explorer", 15, "t b")
d.chip("api-token", 150, 22, 120, "token active", C["ok"], C["okL"], 10)
d.btn("api-copy-token", 286, 20, 108, "Copy token", "ghost", 26)
d.rect("api-filter", 620, 20, 176, 28, cls="sub", rx=8)
d.text("api-filter-ph", 636, 39, "Filter endpoints…", 11, "t-mut")
d.rect("api-sidebar", 24, 60, 230, 236, rx=10)
d.text("api-sidebar-title", 44, 84, "TAGS", 9, "t-mut b")
for i, (tag, n) in enumerate([("phones", 9), ("contacts", 7), ("scenarios", 6), ("templates", 11)]):
    d.rect(f"api-tag-{i}", 38, 96 + i*36, 202, 28, cls="sub" if i else "", rx=7,
           style=f"fill:{C['priL']};stroke:{C['pri']}" if i == 0 else None)
    d.text(f"api-tag-{i}-label", 52, 115 + i*36, tag, 11, "t b" if i == 0 else "t-mut",
           "start", f"fill:{C['pri']}" if i == 0 else None)
    d.text(f"api-tag-{i}-count", 226, 115 + i*36, str(n), 10, "t-mut", "end")
d.rect("api-main", 266, 60, 530, 236, rx=10)
for i, (m, path, col) in enumerate([("GET", "/phones/", C["ok"]), ("POST", "/phones/provision", C["warn"])]):
    ry = 76 + i*54
    d.rect(f"api-ep-{i}", 282, ry, 498, 42, cls="sub", rx=8)
    d.chip(f"api-ep-{i}-method", 296, ry + 12, 46, m, "#FFFFFF", col, 9)
    d.text(f"api-ep-{i}-path", 352, ry + 26, path, 11, "t mono")
    d.text(f"api-ep-{i}-summary", 560, ry + 26, "List my phones" if not i else "Provision phone", 10, "t-mut")
d.rect("api-try", 282, 190, 498, 90, cls="sub", rx=8)
d.text("api-try-title", 300, 212, "Try it", 11, "t b")
d.btn("api-send", 690, 198, 76, "Send", "primary", 26)
d.rect("api-response", 300, 226, 462, 42, cls="", rx=6, style="fill:#1E1E1E")
d.text("api-response-body", 316, 252, '{ "ok": true, "items": [ … ] }', 10, "mono", "start", "fill:#86EFAC")
d.note("api-token", "Your session token — the console signs requests as you", 140, 34, (151, 34, 148, 34))
d.note("api-tag-0", "Endpoints grouped by tag", 262, 110, (251, 110, 244, 110))
d.note("api-ep-0-method", "The method, colour-coded", 310, 310)
d.note("api-send", "Send — this is a real request against your own data", 808, 212, (797, 212, 770, 212))
d.note("api-response", "The real response", 808, 250, (797, 250, 766, 250))
d.save()

# ══════════════════════════════════════════════════ playback ══
d = Dia("screen-playback", 700, 320, "Playback", "07-playback", "/phones/scenarios/<phone>/<scenario>/playback")
d.rect("pb-frame", 24, 20, 440, 280, rx=10)
d.raw('<path id="pb-header" d="M 24 30 a10 10 0 0 1 10 -10 h 420 a10 10 0 0 1 10 10 v 36 h -440 z" '
      f'fill="{C["wa"]}"/>')
d.text("pb-title", 44, 50, "welcome_flow · playback", 12, "t b", "start", "fill:#FFFFFF")
d.rect("pb-body", 24, 66, 440, 184, cls="", rx=0, style=f"fill:{C['waBg']}")
for i, (side, txt) in enumerate([("out", "Hi! Are you interested?"), ("in", "Yes"), ("out", "Great — when?")]):
    ry = 80 + i*56
    if side == "out":
        d.rect(f"pb-msg-{i}", 220, ry, 224, 40, cls="", rx=8, style=f"fill:{C['waOut']}")
        d.text(f"pb-msg-{i}-text", 236, ry + 24, txt, 10, "t", "start", "fill:#1A2332")
        d.chip(f"pb-msg-{i}-step", 150, ry + 10, 56, "step " + str(i+1), C["pri"], C["priL"], 8)
    else:
        d.rect(f"pb-msg-{i}", 44, ry, 180, 40, cls="", rx=8, style="fill:#FFFFFF")
        d.text(f"pb-msg-{i}-text", 60, ry + 24, txt, 10, "t", "start", "fill:#1A2332")
        d.chip(f"pb-msg-{i}-expect", 238, ry + 10, 70, "expected", C["ok"], C["okL"], 8)
d.rect("pb-controls", 24, 250, 440, 50, cls="", rx=0, style="fill:#F0F2F5")
d.btn("pb-play", 44, 262, 70, "▶ Play", "primary", 26)
d.btn("pb-step", 124, 262, 70, "Step", "ghost", 26)
d.btn("pb-reset", 204, 262, 70, "Reset", "ghost", 26)
d.text("pb-speed", 420, 281, "1×", 11, "t-mut", "end")
d.note("pb-body", "The conversation as it would happen — nothing is sent", 512, 100, (501, 100, 468, 100))
d.note("pb-msg-0-step", "Which step produced this message", 512, 148, (501, 148, 210, 148))
d.note("pb-msg-1-expect", "What the scenario was waiting for", 512, 196, (501, 196, 312, 196))
d.note("pb-play", "Play, or walk it one step at a time", 512, 275, (501, 275, 280, 275))
d.save()

# ══════════════════════════════════════════════════ call history ══
d = Dia("screen-call-history", 780, 300, "A finished call", "11-reading-a-call", "/phones/<phone>/contacts/<contact>/calls/<call>")
d.btn("ch-back", 24, 20, 72, "Back", "ghost", 26)
d.chip("ch-outcome", 110, 20, 90, "completed", C["ok"], C["okL"], 10)
d.text("ch-when", 220, 38, "13/11 09:12 · 2m 14s", 11, "t-mut")
d.rect("ch-summary", 24, 60, 730, 56, rx=10)
for i, (lbl, val) in enumerate([("Sent", "5"), ("Received", "4"), ("Unmatched", "1"), ("Last step", "step 4")]):
    d.text(f"ch-stat-{i}-label", 48 + i*182, 82, lbl.upper(), 9, "t-mut b")
    d.text(f"ch-stat-{i}-value", 48 + i*182, 102, val, 13, "t b")
d.rect("ch-timeline", 24, 128, 730, 148, rx=10)
for i, (t, kind, txt) in enumerate([
        ("09:12:01", "sent", "Hi! Are you interested?"),
        ("09:12:40", "recv", "Yes"),
        ("09:13:02", "miss", "maybe later  — no branch matched")]):
    ry = 146 + i*42
    col = {"sent": C["pri"], "recv": C["ok"], "miss": C["warn"]}[kind]
    d.raw(f'<circle id="ch-ev-{i}-dot" cx="50" cy="{ry+10}" r="5" fill="{col}"/>')
    d.line(50, ry + 15, 50, ry + 36) if i < 2 else None
    d.text(f"ch-ev-{i}-time", 66, ry + 14, t, 10, "t-mut mono")
    d.text(f"ch-ev-{i}-text", 150, ry + 14, txt, 11, "t b" if kind != "miss" else "t")
    if kind == "miss":
        d.chip("ch-ev-2-flag", 600, ry + 2, 74, "unmatched", C["warn"], C["warnL"], 9)
d.note("ch-outcome", "How the call ended", 212, 34, (201, 34, 204, 34))
d.note("ch-stat-2-value", "Replies that matched no branch — the number to watch", 430, 290)
d.note("ch-stat-3-value", "The last step reached — where it stopped", 612, 290)
d.note("ch-ev-2-flag", "The reply that did not match, and what was expected", 768, 190, (757, 190, 680, 190))
d.save()

# ══════════════════════════════════════════════════ login ══
d = Dia("screen-login", 620, 300, "Signing in", "02-signing-in", "/")
d.rect("lg-card", 150, 24, 320, 252, rx=14)
d.raw(f'<circle id="lg-logo" cx="310" cy="66" r="20" fill="{C["pri"]}"/>')
d.text("lg-logo-mark", 310, 72, "G", 17, "t b", "middle", "fill:#FFFFFF")
d.text("lg-title", 310, 106, "Sign in", 15, "t b", "middle")
d.rect("lg-email", 178, 122, 264, 30, cls="sub", rx=8)
d.text("lg-email-ph", 194, 142, "you@example.com", 11, "t-mut")
d.rect("lg-password", 178, 158, 264, 30, cls="sub", rx=8)
d.text("lg-password-ph", 194, 178, "••••••••", 11, "t-mut")
d.btn("lg-submit", 178, 196, 264, "Sign in", "primary")
d.line(178, 238, 442, 238)
d.btn("lg-google", 178, 246, 128, "Google", "ghost", 26)
d.btn("lg-github", 314, 246, 128, "GitHub", "ghost", 26)
d.note("lg-email", "Email and password, or a provider below", 138, 137, (149, 137, 174, 137))
d.note("lg-submit", "Sign in", 482, 210, (471, 210, 446, 210))
d.note("lg-google", "Google and GitHub sign-in — same account either way", 242, 290)
d.note("lg-github", "First sign-in creates the account", 378, 290)
d.save()

# ── write the index ───────────────────────────────────────────────────────
# ══════════════════════════════════════════════════ language menu ══
d = Dia("screen-lang-menu", 560, 300, "The language menu", "22-languages", "/")
d.rect("lang-topbar", 20, 18, 520, 46)
d.text("lang-brand", 40, 46, "ScenarioBot", 13, "t b")
d.btn("lang-btn", 398, 26, 122, "🇮🇱  עברית  ▾", "ghost", 30)
d.rect("lang-list", 340, 76, 180, 150, rx=10)
for i, (flag, name, cur) in enumerate([("🇮🇱", "עברית", True), ("🇺🇸", "English", False), ("🇷🇺", "Русский", False)]):
    ry = 84 + i * 34
    if cur:
        d.rect("lang-row-0-sel", 346, ry, 168, 30, cls="", rx=8, style=f"fill:{C['priL']}")
    d.text(f"lang-row-{i}-flag", 362, ry + 20, flag, 13)
    d.text(f"lang-row-{i}-name", 386, ry + 20, name, 12,
           "t b" if cur else "t", style=f"fill:{C['pri']}" if cur else None)
    if cur:
        d.text("lang-row-0-check", 500, ry + 20, "✓", 12, "t b", "end", f"fill:{C['pri']}")
d.line(346, 188, 514, 188)
d.text("lang-manage", 362, 210, "⚙ Manage languages", 11, "t b", "start", f"fill:{C['pri']}")
d.note("lang-btn", "The flag in the top bar — the language you are reading now", 540, 41, (529, 41, 524, 41))
d.note("lang-row-0-check", "The tick marks the current language", 318, 100, (329, 100, 338, 100))
d.note("lang-list", "Your languages only — the ones chosen in Settings", 318, 152, (329, 152, 338, 152))
d.note("lang-manage", "Opens Settings → 🌍, where the list is chosen", 318, 210, (329, 210, 344, 210))
d.save()

# ══════════════════════════════════════════════ settings · locale ══
d = Dia("screen-settings-locale", 820, 440, "Language and country settings", "22-languages", "/settings/locale")
d.rect("loc-dialog", 24, 18, 772, 404, rx=14)
d.text("loc-title", 48, 48, "Settings", 15, "t b")
d.tabs("loc-tabs", 48, 66, ["👤 Personal", "🌍 Language & countries", "🔐 Two-step", "⚙ Advanced"], 1)
d.line(24, 108, 796, 108)
d.text("loc-langs-label", 48, 136, "MY LANGUAGES · 3 OF 4", 9, "t-mut b")
d.text("loc-langs-hint", 48, 154, "Up to 4 languages. Only these appear in the language menu.", 10, "t-mut")
for i, (flag, name, state) in enumerate([("🇺🇸", "English", "ui"), ("🇮🇱", "עברית", "on"), ("🇷🇺", "Русский", "on"),
                                          ("🇸🇦", "العربية", "off"), ("🇩🇪", "Deutsch", "off"), ("🇵🇱", "Polski", "full")]):
    cx, cy = 48 + (i % 3) * 172, 166 + (i // 3) * 40
    on = state in ("ui", "on")
    style = (f"fill:{C['priL']};stroke:{C['pri']}" if on else
             "fill:#F1F5F9;stroke:#E4EAF4;opacity:0.5" if state == "full" else None)
    d.rect(f"loc-lang-{i}", cx, cy, 160, 32, cls="panel" if state == "off" else "", rx=10, style=style)
    d.text(f"loc-lang-{i}-flag", cx + 14, cy + 21, flag, 13)
    d.text(f"loc-lang-{i}-name", cx + 38, cy + 21, name, 12, "t b" if on else "t-mut",
           style=f"fill:{C['pri']}" if on else None)
    if state in ("ui", "on"):
        d.text(f"loc-lang-{i}-mark", cx + 144, cy + 21, "★" if state == "ui" else "✓", 12,
               "t b", "end", f"fill:{C['pri']}")
d.text("loc-countries-label", 48, 268, "COUNTRIES", 9, "t-mut b")
d.rect("loc-country-table", 48, 278, 724, 126, rx=10)
d.head("loc-country", 48, 278, 724, [("c", 112, "Country"), ("d", 330, "Code"),
                                     ("l", 450, "Languages"), ("def", 640, "Default")])
for i, (flag, name, dial, langs, dflt) in enumerate([
        ("🇺🇸", "United States", "+1", "English", False),
        ("🇮🇱", "Israel", "+972", "Hebrew · Arabic · Russian", True),
        ("🇩🇪", "Germany", "+49", "German", False)]):
    ry = 308 + i * 32
    d.raw(f'<rect id="loc-row-{i}-tick" x="62" y="{ry+4}" width="14" height="14" rx="4" '
          f'style="fill:{C["pri"]}"/>')
    d.text(f"loc-row-{i}-tick-mark", 69, ry + 15, "✓", 9, "t b", "middle", style="fill:#FFFFFF")
    d.text(f"loc-row-{i}-flag", 90, ry + 16, flag, 12)
    d.text(f"loc-row-{i}-name", 112, ry + 16, name, 11, "t b")
    d.text(f"loc-row-{i}-dial", 330, ry + 16, dial, 11, "t mono")
    d.text(f"loc-row-{i}-langs", 450, ry + 16, langs, 10, "t-mut")
    d.raw(f'<circle id="loc-default-{i}" cx="648" cy="{ry+11}" r="7" '
          f'style="fill:{C["pri"] if dflt else "#FFFFFF"};stroke:{C["pri"] if dflt else "#BCC5D3"};stroke-width:1.5"/>')
    if i < 2:
        d.line(48, ry + 26, 772, ry + 26)
d.note("loc-tabs-1", "The 🌍 tab", 196, 128, (196, 118, 196, 96))
d.note("loc-lang-2", "Click a language to add it — or again to remove it", 790, 182, (779, 182, 556, 182))
d.note("loc-lang-0", "★ is the interface language — it cannot be removed", 36, 182, (47, 182, 60, 182))
d.note("loc-country-table", "The countries offered in every phone field", 36, 330, (47, 330, 60, 330))
d.note("loc-default-1", "The country pre-selected in an empty phone field", 790, 340, (779, 340, 660, 340))
d.save()

# ══════════════════════════════════════════════ unsubscribe page ══
d = Dia("screen-unwanted", 560, 420, "The unsubscribe page", "23-unwanted", "/unwanted/<token>")
d.rect("unw-card", 40, 24, 480, 372, rx=18)
d.text("unw-brand", 280, 58, "△ ○ □   grossman.bot", 11, "t-mut b", "middle")
d.text("unw-title", 280, 90, "Stop messages from grossman.bot", 14, "t b", "middle")
d.rect("unw-body", 68, 106, 424, 92, cls="sub", rx=10)
d.text("unw-body-en", 88, 132, "The number", 11, "t")
d.text("unw-number", 160, 132, "+972•••••567", 11, "t b mono")
d.text("unw-body-en2", 88, 150, "will no longer receive messages from any", 11, "t")
d.text("unw-body-en3", 88, 168, "grossman.bot customer.", 11, "t")
d.line(68, 182, 492, 182)
d.text("unw-body-he", 472, 196, "לא יקבל עוד הודעות מאף לקוח", 11, "t", "end")
d.btn("unw-btn", 180, 222, 200, "Unsubscribe", "primary", 36)
d.text("unw-hint", 280, 278, "Nothing happens until this is pressed", 10, "t-mut", "middle")
d.rect("unw-ref", 180, 296, 200, 30, cls="", rx=8, style=f"fill:{C['okL']}")
d.text("unw-ref-text", 280, 316, "UNW-000123", 12, "t b mono", "middle", f"fill:{C['ok']}")
d.text("unw-support", 280, 356, "Support · contact@grossman.bot", 10, "t-mut", "middle")
d.note("unw-number", "The number, partly masked", 540, 132, (529, 132, 496, 132))
d.note("unw-body", "One block per language — English plus the number's mother tongue", 20, 152, (31, 152, 64, 152))
d.note("unw-btn", "Opening the page does nothing — only this blocks the number", 20, 240, (31, 240, 176, 240))
d.note("unw-ref", "The reference to quote to support — the only way back", 540, 311, (529, 311, 384, 311))
d.save()

# ══════════════════════════════════════════════════════ rest ══
d = Dia("screen-rest", 820, 520, "The rest policy tab", "26-rest", "/settings/rest")
d.rect("rest-dialog", 24, 18, 772, 484, rx=14)
d.text("rest-dialog-title", 48, 48, "Settings", 15, "t b")
d.tabs("rest-tab", 48, 66, ["\U0001F464 Personal", "\U0001F48E Plan", "\U0001F4B3 Billing",
                            "\U0001F30D Language", "\U0001F56F Rest", "\U0001F510 Two-step"], 4)
d.line(24, 108, 796, 108)

d.text("rest-title", 48, 138, "Rest policy", 17, "t b")
d.text("rest-subtitle", 48, 158, "When the bot must not talk to a human agent.", 11, "t-mut")

d.rect("rest-human-notice", 48, 172, 724, 34, cls="", rx=10,
       style=f"fill:{C['warnL']};stroke:{C['warn']}66")
d.text("rest-human-notice-text", 68, 194,
       "\U0001F9D1\u200D\U0001F4BC  Only a human agent. A call that transfers to one is ended during rest.",
       11, "t b", style=f"fill:{C['warn']}")

# ── zone ──
d.rect("rest-zone", 48, 218, 724, 56, cls="", rx=10, style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("rest-zone-label", 68, 243, "\U0001F4CD Zone", 12, "t b")
d.text("rest-zone-value", 142, 243, "Jerusalem, IL", 12, "t")
d.chip("rest-zone-israel", 236, 231, 54, "Israel", C["pri"], C["priL"], 9)
d.btn("rest-detect", 648, 229, 104, "Detect again", "ghost", 26)
d.text("rest-zone-near", 68, 263, "Nearest calendar location: 3 km", 10, "t-mut")

# ── mode ──
d.text("rest-mode-label", 48, 300, "REST MODE", 9, "t-mut b")
d.chip("rest-mode-0", 48, 308, 82, "\u2014 No rest", "#8896A7", "#F1F5F9", 10)
d.chip("rest-mode-1", 138, 308, 142, "\U0001F56F Shabbat & holidays", C["pri"], C["priL"], 10)
d.chip("rest-mode-2", 288, 308, 92, "\U0001F4A4 Weekend", "#8896A7", "#F1F5F9", 10)

# ── location (shabbat mode) ──
d.text("rest-location-label", 48, 350, "LOCATION FOR SHABBAT TIMES", 9, "t-mut b")
d.rect("rest-location", 48, 358, 360, 30, cls="sub", rx=8)
d.text("rest-location-value", 62, 378, "Jerusalem \u00B7 candles 40 min before sunset", 11, "t")
d.text("rest-location-caret", 392, 378, "\u25BE", 10, "t-mut")

# ── the next window ──
d.rect("rest-next", 48, 402, 724, 52, cls="", rx=10, style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("rest-next-event", 68, 424, "\U0001F56F Shabbat", 12, "t b")
d.text("rest-next-start-l", 200, 424, "Starts", 10, "t-mut")
d.text("rest-next-start", 240, 424, "Fri 19/12, 16:12", 12, "t")
d.text("rest-next-end-l", 380, 424, "Ends", 10, "t-mut")
d.text("rest-next-end", 414, 424, "Sat 20/12, 17:22", 12, "t")
d.text("rest-next-loaded", 752, 424, "Loaded until 20/12/2036", 10, "t-mut", "end")

# ── apply to bots ──
d.rect("rest-apply", 48, 470, 14, 14, cls="sub", rx=4)
d.text("rest-apply-label", 70, 482, "Also apply to all my existing bots", 11, "t")
d.text("rest-apply-hint", 300, 482, "New bots always get this setting when they are created.", 10, "t-mut")

d.note("rest-tab-4", "The \U0001F56F Rest tab", 300, 128, (300, 118, 300, 96))
d.note("rest-human-notice", "Rest applies to a human agent only \u2014 AI agents and plain bots keep working", 36, 189, (47, 189, 60, 189))
d.note("rest-zone", "Where you are, from your connection and your browser \u2014 you can change it", 36, 240, (47, 240, 60, 240))
d.note("rest-detect", "Detect again, after you move or travel", 790, 242, (779, 242, 756, 242))
d.note("rest-mode-1", "No rest, Shabbat & holidays, or a weekly weekend", 36, 316, (47, 316, 60, 316))
d.note("rest-location", "Which city's candle lighting and havdalah times to use", 36, 373, (47, 373, 60, 373))
d.note("rest-next", "The next window, from the loaded calendar", 36, 428, (47, 428, 60, 428))
d.note("rest-apply", "Existing bots keep their own copy unless you tick this", 36, 477, (47, 477, 60, 477))
d.save()

MANUAL = {
 "screen-phone-card": ("A phone card in the phone list", "03-phones", "/phones", {
   "phone-card": "The card itself — click it to open the phone",
   "phone-name": "Nickname and number",
   "rent-battery-fill": "Rental battery — drains as the rental runs",
   "signal-bars": "Reception: green active, grey busy, outline disconnected",
   "status-badge": "The phone's status",
   "btn-disconnect": "Disconnect — asks first",
   "btn-manage": "Manage — opens the phone"}),
 "screen-designer": ("The scenario designer", "05-scenarios", "/phones/scenarios/<phone>/<scenario>/design", {
   "designer-ribbon": "Save, Publish, Import, Export, Settings, Help",
   "panel-expect": "EXPECT step types — wait for a reply",
   "panel-canvas": "The conversation, top to bottom",
   "panel-send": "SEND step types — send something",
   "errors-panel": "What would block publishing",
   "status-bar": "Event type, interval, steps, draft/active, saved"}),
 "screen-chat-view": ("The chat view", "12-chat-view", "/phones/<phone>/calls/<contact>", {
   "chat-header": "The bot (agent) and how many messages are loaded",
   "chat-window-banner": "Whether the 24-hour window is open",
   "msg-in-1": "Incoming messages, on the left",
   "msg-out-1": "Outgoing messages, on the right",
   "chat-template-btn": "Send a template — works when the window is closed",
   "chat-send-btn": "Send free text — needs the window open"}),
 "screen-settings": ("The settings dialog", "14-settings", "/settings", {
   "settings-dialog": "Settings, over the screen you were on",
   "settings-tab-personal": "Personal details",
   "settings-tab-two-step": "Two-step verification",
   "settings-tab-advanced": "Trusted domains and email notifications",
   "settings-tab-two-step-alert": "Orange dot — this tab needs attention",
   "settings-avatar": "Click to upload a picture",
   "settings-save": "One Save for all three tabs"}),
 "screen-rent-list": ("The rented phones list", "20-rented-phones", "/rent", {
   "rent-row-1-number": "The number, with a Mine or Available chip",
   "rent-row-1-whatsapp": "WhatsApp, Business, or not installed",
   "rent-row-1-verified": "Whether the link to the handset is live",
   "rent-row-1-dot": "Green = handset online, red = unplugged",
   "rent-row-1-left": "Your rental's countdown",
   "rent-row-1-btn": "Rent on an available row, End on yours"}),
}
for name, (title, chapter, url, els) in MANUAL.items():
    INDEX[name] = {"title": title, "chapter": chapter, "url": url, "elements": els, "callouts": {}}

(OUT / "index.json").write_text(json.dumps(
    {"generated_from": "src/screens + src/components (ui repo)",
     "note": "Element ids match the id attributes in the matching .svg file.",
     "screens": dict(sorted(INDEX.items()))}, ensure_ascii=False, indent=2), encoding="utf-8")
print("index.json:", len(INDEX), "screens",
      sum(len(v["elements"]) for v in INDEX.values()), "elements")
