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
         sys="#6741D9", sysL="#F3F0FF",
         wa="#075E54", waBtn="#128C7E", waBg="#ECE5DD", waOut="#DCF8C6")

class Dia:
    def __init__(self, name, w, h, title, chapter, url):
        self.name, self.w, self.h, self.title = name, w, h, title
        self.chapter, self.url = chapter, url
        self.el, self.notes, self.n = [], [], 0
        self.keys = []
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
    def ai(self, id_, x, y, s=28, on=True):
        """The AI mark: square, circle, triangle and AI inside (src/components/assistant/ThinkingShapes.jsx)."""
        c = ("#0EA5C6", "#4F7DF3", "#A855F7") if on else ("#94A3B8",) * 3
        k = s / 48
        self.raw(f'<g id="{id_}" transform="translate({x} {y}) scale({k:.4f})" fill="none" stroke-linejoin="round">'
                 f'<rect x="1.5" y="1.5" width="45" height="45" rx="10" stroke="{c[0]}" stroke-width="2.6"/>'
                 f'<circle cx="24" cy="24" r="19.4" stroke="{c[1]}" stroke-width="2.2"/>'
                 f'<path d="M24 7.2 38.2 33H9.8Z" stroke="{c[2]}" stroke-width="2.2"/>'
                 f'<text x="24" y="30" text-anchor="middle" font-size="12.5" class="t b">AI</text></g>')
    def ai_plus(self, id_, x, y, s=34):
        """The same mark in a plus: a new scenario with AI (AiPlusMark in the same file)."""
        k = s / 48
        self.raw(f'<g id="{id_}" transform="translate({x} {y}) scale({k:.4f})" fill="none" stroke-linejoin="round">'
                 '<path d="M12 1.5H36a2.5 2.5 0 0 1 2.5 2.5V9.5H44a2.5 2.5 0 0 1 2.5 2.5V36a2.5 2.5 0 0 1-2.5 2.5H38.5V44a2.5 2.5 0 0 1-2.5 2.5H12A2.5 2.5 0 0 1 9.5 44V38.5H4A2.5 2.5 0 0 1 1.5 36V12A2.5 2.5 0 0 1 4 9.5H9.5V4A2.5 2.5 0 0 1 12 1.5Z" stroke="#0EA5C6" stroke-width="2.4"/>'
                 '<circle cx="24" cy="24" r="17.4" stroke="#4F7DF3" stroke-width="2"/>'
                 '<path d="M24 9 36.6 32H11.4Z" stroke="#A855F7" stroke-width="2"/>'
                 '<text x="24" y="29.5" text-anchor="middle" font-size="11.5" class="t b">AI</text></g>')
    # ── annotation ───────────────────────────────────────────────────────
    def key(self, target_id, desc):
        """Register an element actions may target, without drawing a callout."""
        self.keys.append((target_id, desc))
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
            "elements": {**{tid: desc for _, tid, desc in self.notes},
                         **dict(self.keys)},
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
d.tabs("pd-tab", 40, 152, ["Calls", "Bots (Agents)", "SMS", "Mail"], 0)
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
d = Dia("screen-contacts", 1020, 390, "The bots (agents) tab", "04-contacts", "/phones/<phone>/contacts")
d.text("ct-title", 28, 36, "8 Bots (Agents)", 14, "t b")
d.rect("ct-search", 700, 20, 170, 28, cls="sub", rx=8)
d.text("ct-search-ph", 716, 39, "Search\u2026", 11, "t-mut")
d.btn("ct-add", 882, 20, 112, "+ Add", "primary")
d.rect("ct-list", 24, 60, 972, 236, rx=10)
d.head("ct", 24, 60, 972, [("bot", 56, "Bot (agent)"), ("wa", 250, "WhatsApp"), ("num", 370, "Number"),
                           ("lid", 500, "LID"), ("mail", 634, "Email"), ("st", 706, "Status"),
                           ("last", 800, "Last message")])
for i2, (nm, wa, num, lid, st, tone, last) in enumerate([
        ("Lirui", "Lirui", "972544786619", "239444460339309", "ACTIVE", C["ok"], "No chats"),
        ("Tet3", "Itzik T", "972546268326", "242111618265290", "ACTIVE", C["ok"], "No chats"),
        ("Test Business", "\u2014", "972504477197", "\u2014", "NEW", "#F59F00", "No chats")]):
    ry = 90 + i2 * 68
    d.line(24, ry, 996, ry)
    d.raw(f'<circle id="ct-{i2}-avatar" cx="40" cy="{ry+34}" r="13" fill="{C["pri"]}" fill-opacity="0.15"/>')
    d.text(f"ct-{i2}-initial", 40, ry + 39, nm[0], 10, "t b", "middle", f"fill:{C['pri']}")
    d.text(f"ct-{i2}-name", 60, ry + 39, nm, 11.5, "t b")
    d.text(f"ct-{i2}-wa", 250, ry + 39, wa, 10.5, "t-mut")
    d.text(f"ct-{i2}-number", 370, ry + 39, num, 10.5, "t mono")
    d.rect(f"ct-{i2}-lid", 496, ry + 24, 128, 22, cls="sub", rx=6)
    d.text(f"ct-{i2}-lid-v", 504, ry + 39, lid, 9, "t-mut mono")
    d.text(f"ct-{i2}-mail", 634, ry + 39, "\u2014", 10.5, "t-mut")
    d.chip(f"ct-{i2}-status", 702, ry + 25, 58, st, tone,
           {"#2F9E44": "#EBFBEE", "#F59F00": "#FFF9DB"}[tone], 9)
    d.text(f"ct-{i2}-last", 800, ry + 39, last, 10, "t-mut")
    d.text(f"ct-{i2}-call", 916, ry + 40, "\U0001F4DE", 11, "t-mut")
    d.text(f"ct-{i2}-edit", 944, ry + 40, "\u270F\uFE0F", 11, "t-mut")
    d.text(f"ct-{i2}-del", 972, ry + 40, "\U0001F5D1", 11, "t-mut")
d.note("ct-add", "Add Bot (Agent) \u2014 starts the PING handshake", 1008, 34, (997, 34, 992, 34))
d.note("ct-search", "Search by name or number", 690, 34, (679, 34, 696, 34))
d.note("ct-0-status", "The bot (agent) state \u2014 active, new, draft, inactive", 700, 348, (700, 338, 724, 124))
d.note("ct-0-lid", "The WhatsApp identity, filled in by the handshake", 320, 348, (320, 338, 540, 124))
d.note("ct-0-edit", "Edit \u2014 name, language, rest, domain & role, agent", 960, 348, (960, 338, 946, 130))
d.save()

# ══════════════════════════════════════════════════ scenarios ══
d = Dia("screen-scenarios", 830, 336, "The scenarios tab", "05-scenarios", "/phones/scenarios")
d.tabs("sc-tab", 24, 16, ["My phones", "Scenarios", "Templates"], 1)
d.text("sc-title", 28, 76, "2 scenarios", 14, "t b")
d.btn("sc-filter", 396, 58, 180, "📱 All phones  \u25be", "ghost", 30)
d.btn("sc-new", 586, 58, 90, "+ New", "primary", 30)
d.ai_plus("sc-ai-new", 684, 56, 34)
for i, (nm, desc, st, col, bg, ph) in enumerate([
        ("welcome_flow", "greets a new lead", "active", C["ok"], C["okL"], "Sales · 972501234567"),
        ("survey", "three questions", "draft", "#868E96", "#F1F3F5", "Support · 972502222222")]):
    ry = 108 + i * 104
    d.rect(f"sc-{i}", 24, ry, 752, 92, rx=12)
    d.text(f"sc-{i}-name", 44, ry + 24, nm, 14, "t b")
    d.text(f"sc-{i}-desc", 44, ry + 42, desc, 11, "t-mut")
    d.chip(f"sc-{i}-phone", 44, ry + 54, 184, f"📱 {ph}", C["pri"], C["priL"], 9)
    d.chip(f"sc-{i}-contact", 236, ry + 54, 180, "🤖 bot · 972541234567", C["pri"], C["priL"], 9)
    d.chip(f"sc-{i}-status", 430, ry + 32, 58, st, col, bg)
    d.btn(f"sc-{i}-design", 500, ry + 28, 88, "🧩 Design", "ghost", 26)
    d.btn(f"sc-{i}-playback", 596, ry + 28, 92, "▶ Playback", "ghost", 26)
    d.ai(f"sc-{i}-ai", 698, ry + 27, 28)
    d.text(f"sc-{i}-delete", 750, ry + 46, "🗑", 13, "t-mut", "middle")
d.note("sc-tab-1", "Scenarios sits next to My phones — not inside a phone", 282, 31, (271, 31, 262, 31))
d.note("sc-filter", "Every phone, or just one — the filter is in the address", 376, 73, (387, 73, 393, 73))
d.note("sc-new", "New scenario — on \u201cAll phones\u201d you pick the phone first", 631, 36, (631, 47, 631, 56))
d.note("sc-0-phone", "Which phone it belongs to — shown only on \u201cAll phones\u201d", 134, 318)
d.note("sc-0-contact", "The bot (agent) this scenario talks to", 326, 318)
d.note("sc-0-status", "draft or active — only an active one runs", 459, 318)
d.note("sc-0-design", "Design — opens the canvas", 544, 318)
d.note("sc-0-playback", "Playback — replay it without sending", 642, 318)
d.note("sc-0-ai", "AI — opens the designer and continues the scenario", 712, 318)
d.note("sc-ai-new", "AI plus — a new scenario, built with the assistant", 800, 73, (789, 73, 721, 73))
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
d = Dia("screen-plan", 900, 420, "The plan tab", "25-plans", "/settings/plan")
d.rect("plan-dialog", 20, 16, 860, 388, rx=14)
d.text("plan-dialog-title", 44, 46, "User settings", 15, "t b")
d.text("plan-dialog-close", 858, 46, "\u00D7", 15, "t-mut", "end")
d.line(20, 66, 880, 66)
_side = [("\U0001F464", "Personal details"), ("\U0001F48E", "Plan"), ("\U0001F4B3", "Billing"),
         ("\U0001F4F1", "Rental credit"),
         ("\U0001F30D", "Language & countries"), ("\U0001F4A4", "Rest"),
         ("\U0001F510", "Two-step verification"), ("\u2699\uFE0F", "Advanced settings")]
for i, (ic, lab) in enumerate(_side):
    y = 80 + i * 34
    on = lab == "Plan"
    d.rect(f"plan-tab-side-{i}", 32, y, 170, 28, cls="", rx=8,
           style=f"fill:{C['priL']};stroke:{C['pri']}55" if on else "fill:none;stroke:none")
    d.text(f"plan-tab-side-{i}-label", 46, y + 19, f"{ic}  {lab}", 11,
           "t b" if on else "t", style=f"fill:{C['pri']}" if on else "")
d.rect("plan-tab-2-dot", 188, 160, 7, 7, cls="", rx=3.5, style=f"fill:{C['warn']};stroke:none")
d.line(212, 66, 212, 340)

d.rect("plan-current", 236, 92, 620, 76, cls="", rx=12,
       style=f"fill:{C['priL']};stroke:{C['pri']}55")
d.text("plan-current-label", 258, 116, "CURRENT PLAN", 9, "t-mut b")
d.text("plan-current-icon", 258, 144, "\U0001F48E", 14)
d.text("plan-current-name", 282, 145, "Advanced", 17, "t b")
d.text("plan-current-price", 282, 162, "$49 / month", 10.5, "t b", style=f"fill:{C['pri']}")
d.btn("plan-change", 724, 116, 110, "Change plan", "primary", 30)

d.rect("plan-usage", 236, 184, 620, 84, cls="", rx=12,
       style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
_use = [("Phones", "1 of 5", 0.2, 0), ("Bots (agents) per phone", "7 of 10", 0.7, 1),
        ("Schedules", "6 \u00B7 unlimited", None, 2)]
for lab, val, pct, i in _use:
    cx = 258 + i * 198
    d.text(f"plan-usage-{i}-label", cx, 212, lab, 10.5, "t b")
    d.text(f"plan-usage-{i}-value", cx + 170, 212, val, 10, "t-mut", "end")
    if pct is not None:
        d.rect(f"plan-usage-{i}-track", cx, 220, 170, 6, cls="sub", rx=3)
        d.rect(f"plan-usage-{i}-fill", cx, 220, int(170 * pct), 6, cls="", rx=3,
               style=f"fill:{C['pri']}")
d.text("plan-cooling", 258, 250, "\u23F3 2 freeing up", 9.5, "t",
       style=f"fill:{C['warn']}")

d.text("plan-note", 236, 292,
       "The plan's monthly price is added to your balance every month.", 10, "t-mut")

d.line(20, 340, 880, 340)
d.btn("plan-cancel", 652, 354, 76, "Cancel", "ghost", 30)
d.btn("plan-save", 738, 354, 108, "Save changes", "primary", 30)

d.note("plan-tab-1", "The \U0001F48E tab \u2014 \U0001F4B3 Billing is next to it", 36, 56, (36, 66, 36, 128))
d.note("plan-usage", "What you use against what the plan allows", 894, 212, (883, 212, 860, 212))
d.note("plan-cooling", "Slots freeing up \u2014 removed bots hold theirs for a while", 894, 250,
       (883, 250, 340, 250))
d.note("plan-change", "Change plan \u2014 opens the plans, with every tier side by side", 450, 56,
       (450, 66, 740, 112))
d.note("plan-note", "Nothing is charged here \u2014 it joins the month's balance", 894, 292,
       (883, 292, 660, 292))
d.save()

d = Dia("screen-billing", 900, 510, "The billing tab", "25-plans", "/settings/billing")
d.rect("bill-dialog", 20, 16, 860, 478, rx=14)
d.text("bill-dialog-title", 44, 46, "User settings", 15, "t b")
d.text("bill-dialog-close", 858, 46, "\u00D7", 15, "t-mut", "end")
d.line(20, 66, 880, 66)
_side = [("\U0001F464", "Personal details"), ("\U0001F48E", "Plan"), ("\U0001F4B3", "Billing"),
         ("\U0001F4F1", "Rental credit"),
         ("\U0001F30D", "Language & countries"), ("\U0001F4A4", "Rest"),
         ("\U0001F510", "Two-step verification"), ("\u2699\uFE0F", "Advanced settings")]
for i, (ic, lab) in enumerate(_side):
    y = 80 + i * 34
    on = lab == "Billing"
    d.rect(f"bill-tab-side-{i}", 32, y, 170, 28, cls="", rx=8,
           style=f"fill:{C['priL']};stroke:{C['pri']}55" if on else "fill:none;stroke:none")
    d.text(f"bill-tab-side-{i}-label", 46, y + 19, f"{ic}  {lab}", 11,
           "t b" if on else "t", style=f"fill:{C['pri']}" if on else "")
d.rect("bill-tab-2-dot", 188, 160, 7, 7, cls="", rx=3.5, style=f"fill:{C['warn']};stroke:none")
d.key("bill-no-rent", "Rentals are paid up front, not billed here")
d.line(212, 66, 212, 420)

d.rect("plan-balance", 236, 90, 620, 72, cls="", rx=12,
       style=f"fill:{C['badL']};stroke:{C['bad']}44")
d.text("bill-balance-label", 258, 114, "BALANCE DUE", 9, "t-mut b")
d.text("bill-balance-value", 258, 146, "$98.00", 22, "t b", style=f"fill:{C['bad']}")
d.btn("plan-pay", 716, 112, 118, "\U0001F4B3 Pay now", "ghost", 30)

d.rect("bill-notice", 236, 174, 620, 36, cls="", rx=10,
       style=f"fill:{C['warnL']};stroke:{C['warn']}66")
d.text("bill-notice-text", 256, 197,
       "\U0001F9EA Pilot \u2014 card payment is not live yet. Your balance is kept until it is.",
       10, "t b", style=f"fill:{C['warn']}")

d.text("bill-method-label", 236, 236, "PAYMENT METHOD", 9, "t-mut b")
d.rect("bill-method", 236, 244, 620, 40, cls="", rx=10,
       style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("bill-method-text", 258, 268,
       "\U0001F4B3  No card saved. Your card is saved with the provider when you pay.", 10.5, "t-mut")

d.text("bill-months-label", 236, 310, "BY MONTH", 9, "t-mut b")
d.rect("bill-months", 236, 318, 620, 90, rx=10)
d.head("bill", 236, 318, 620, [("m", 258, "Month"), ("p", 460, "Plan"),
                               ("t", 620, "Total"), ("s", 740, "Status")])
for i, (mon, pl, tot) in enumerate([("December 2026", "$49.00", "$49.00"),
                                    ("November 2026", "$49.00", "$49.00")]):
    ry = 348 + i * 30
    d.text(f"bill-{i}-month", 258, ry + 20, "\u25C2 " + mon, 10.5, "t b")
    d.text(f"bill-{i}-plan", 460, ry + 20, pl, 10, "t")
    d.text(f"bill-{i}-total", 620, ry + 20, tot, 10, "t b")
    d.chip(f"bill-{i}-status", 740, ry + 7, 48, "Due", C["bad"], C["badL"], 9)
    if i == 0:
        d.line(236, ry + 30, 856, ry + 30)
d.text("bill-no-rent", 236, 418, "\U0001F4F1  Phone rentals are not on this bill \u2014 "
       "they are paid up front from your rental credit.", 9.5, "t-mut")

d.line(20, 430, 880, 430)
d.btn("bill-cancel", 652, 442, 76, "Cancel", "ghost", 30)
d.btn("bill-save", 738, 442, 108, "Save changes", "primary", 30)

d.note("bill-tab-2", "The \U0001F4B3 tab \u2014 its dot means there is a balance", 36, 56,
       (36, 66, 36, 162))
d.note("plan-balance", "Your plan, minus payments, across every month", 894, 126,
       (883, 126, 860, 126))
d.note("plan-pay", "Pay the whole balance, when you choose to", 450, 56, (450, 66, 730, 108))
d.note("bill-method", "No card is stored here \u2014 the provider keeps it", 894, 264,
       (883, 264, 860, 264))
d.note("bill-0-month", "A month opens to show every line in it", 894, 368,
       (883, 368, 860, 368))
d.note("bill-1-status", "Paid \u00B7 Partly paid \u00B7 Due", 894, 398, (883, 398, 794, 398))
d.save()

# ═══════════════════════════════════════════════ rental credit ══
d = Dia("screen-rent-budget", 900, 510, "The rental credit tab", "20-rented-phones",
        "/settings/rent-budget")
d.rect("rb-dialog", 20, 16, 860, 478, rx=14)
d.text("rb-dialog-title", 44, 46, "User settings", 15, "t b")
d.text("rb-dialog-close", 858, 46, "\u00D7", 15, "t-mut", "end")
d.line(20, 66, 880, 66)
for i, (ic, lab) in enumerate(_side):
    y = 80 + i * 34
    on = lab == "Rental credit"
    d.rect(f"rb-tab-side-{i}", 32, y, 170, 28, cls="", rx=8,
           style=f"fill:{C['priL']};stroke:{C['pri']}55" if on else "fill:none;stroke:none")
    d.text(f"rb-tab-side-{i}-label", 46, y + 19, f"{ic}  {lab}", 11,
           "t b" if on else "t", style=f"fill:{C['pri']}" if on else "")
d.rect("rent-budget", 188, 194, 7, 7, cls="", rx=3.5,
       style=f"fill:{C['warn']};stroke:none")
d.line(212, 66, 212, 420)

# -- the pilot, said once at the top --
d.rect("rb-pilot", 236, 86, 620, 46, cls="", rx=10,
       style=f"fill:{C['warnL']};stroke:{C['warn']}66")
d.text("rb-pilot-title", 256, 106, "\U0001F9EA Pilot \u2014 card payment is not live yet", 10.5,
       "t b", style=f"fill:{C['warn']}")
d.text("rb-pilot-body", 256, 122,
       "Top-ups are added free of charge. CardCom opens right after the pilot.", 9.5, "t-mut")

# -- what is left --
d.text("rb-left-label", 236, 158, "RENTAL CREDIT LEFT", 9, "t-mut b")
d.rect("rent-budget-left", 236, 166, 620, 84, cls="", rx=12,
       style=f"fill:{C['priL']};stroke:{C['pri']}44")
d.text("rb-left-value", 258, 204, "$224.42", 24, "t b", style=f"fill:{C['pri']}")
d.text("rb-left-mins", 366, 203, "\u2248 2,693 minutes \u00B7 44 h at $5.00 an hour", 10.5, "t")
d.chip("rb-state", 760, 182, 76, "ok", C["ok"], "#FFFFFF", 9)
d.rect("rb-bar-bg", 258, 222, 578, 8, cls="", rx=4, style="fill:#E4EAF4;stroke:none")
d.rect("rb-bar", 258, 222, 404, 8, cls="", rx=4, style=f"fill:{C['pri']};stroke:none")

# -- adding to it --
d.text("rb-add-label", 236, 276, "TOP UP", 9, "t-mut b")
for i, amt in enumerate(["+$5", "+$10", "+$20", "+$50"]):
    d.btn(f"rent-budget-expand-{i}", 236 + i * 84, 286, 74, amt, "ghost", 32)
d.rect("rb-amount", 578, 286, 128, 32, cls="sub", rx=9)
d.text("rb-amount-val", 598, 307, "or an amount", 10.5, "t-mut")
d.btn("rent-budget-expand", 716, 286, 140, "\U0001F4B3 Top up", "primary", 32)

# -- the one thing that waits --
d.rect("rb-auto", 236, 338, 620, 52, cls="sub", rx=10)
d.text("rb-auto-title", 258, 360, "\U0001F512  Auto top-up", 11, "t b")
d.chip("rb-auto-tag", 760, 348, 84, "after the pilot", "#8896A7", "#F1F5F9", 8.5)
d.text("rb-auto-body", 258, 378,
       "Charge the saved card when the credit runs low.", 9.5, "t-mut")

d.line(20, 430, 880, 430)
d.btn("rb-cancel", 652, 442, 76, "Cancel", "ghost", 30)
d.btn("rb-save", 738, 442, 108, "Save changes", "primary", 30)

d.note("rent-budget", "The \U0001F4F1 tab \u2014 its dot means the credit is low or gone", 36, 56,
       (36, 66, 36, 196))
d.note("rent-budget-left", "What is left, and how many minutes that buys today", 894, 196,
       (883, 196, 860, 196))
d.note("rb-bar", "How much of what you topped up is still there", 894, 226,
       (883, 226, 840, 226))
d.note("rent-budget-expand", "Add to it \u2014 a set amount or your own", 894, 302,
       (883, 302, 860, 302))
d.note("rb-auto", "Topping up by itself \u2014 after the pilot", 894, 364,
       (883, 364, 860, 364))
d.note("rb-pilot", "While the pilot runs, a top-up costs nothing", 894, 108,
       (883, 108, 860, 108))
d.key("rb-state", "ok \u00B7 low \u00B7 out \u00B7 auto")
d.key("rb-amount", "Type any amount up to the maximum")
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
d = Dia("screen-designer", 1000, 620, "The scenario designer", "05-scenarios",
        "/phones/scenarios/<phone>/<scenario>/design")
d.rect("designer-ribbon", 20, 16, 960, 48, rx=10)
d.text("dr-back", 36, 45, "\u2303 Back", 11, "t b")
_grp = [("HISTORY", ["Undo", "Redo"]), ("FILE", ["Export", "Import"]),
        ("VIEW", ["Navigate", "Components"]), ("AI", ["AI"]), ("SCENARIO", ["Save", "Publish", "Settings", "Help"])]
_x = 104
for gname, items in _grp:
    _x0 = _x
    for it in items:
        if it == "AI":
            d.ai("rb-ai", _x + 1, 21, 28); _x += 40; continue
        on = it == "Save"
        d.chip(f"dr-{it.lower()}", _x, 26, 56, it, C["pri"] if on else "#8896A7",
               C["priL"] if on else "#F1F5F9", 9.5)
        _x += 62
    if gname != "AI": d.text(f"dr-grp-{gname.lower()}", (_x0 + _x - 62) / 2 + 28, 58, gname, 7.5, "t-mut b", "middle")
    d.line(_x - 2, 24, _x - 2, 56); _x += 10
d.text("dr-unsaved", 962, 45, "\u25CF Unsaved", 9.5, "t-mut", "end")

# ── EXPECT panel ──
d.rect("panel-expect", 20, 74, 196, 446, rx=10)
d.text("pe-title", 36, 98, "EXPECT \u2014 WHAT THE BOT SENDS", 8.5, "t b", style=f"fill:{C['pri']}")
_expect = [("TEXT", "Text Message", "#3B5BDB"), ("MENU", "Selection Menu", "#0CA678"),
           ("BUTTONS", "Action Buttons", "#E67700"), ("CARD_EXPECT", "Card Expect", "#C2255C"),
           ("SMS_EXPECT", "Expected SMS", "#0B7285"), ("MAIL_EXPECT", "Receive mail", "#1971C2"),
           ("AGENT_TRANSFER", "Agent transfer", "#7048E8")]
for i2, (code, name, col) in enumerate(_expect):
    y = 110 + i2 * 56
    d.rect(f"pe-{i2}", 32, y, 172, 46, cls="sub", rx=8)
    d.text(f"pe-{i2}-code", 46, y + 20, code, 9, "t b", style=f"fill:{col}")
    d.text(f"pe-{i2}-name", 46, y + 35, name, 9.5, "t-mut")

# ── canvas ──
d.rect("panel-canvas", 226, 74, 548, 446, cls="sub", rx=10)
d.chip("dc-start", 452, 100, 96, "\u25CF Start", "#2B8A3E", "#EBFBEE", 11)
d.text("dc-arrow", 500, 148, "\u2193", 14, "t-mut", "middle")
d.text("dc-empty", 500, 300, "Select a component from above", 12, "t-mut", "middle")
d.text("dc-empty2", 500, 318, "or drag and drop here", 10, "t-mut", "middle")

# ── SEND panel ──
d.rect("panel-send", 784, 74, 196, 446, rx=10)
d.text("ps-title", 964, 98, "SEND \u2014 WHAT WE SEND", 8.5, "t b", "end", style=f"fill:{C['warn']}")
_send = [("BUTTON_SELECT", "Button Select", "#FF6B9D"), ("MENU_SELECT", "Menu Select", "#0CA678"),
         ("INPUT", "Input Field", "#9B59B6"), ("CARD_SENDER", "Card Sender", "#C2255C"),
         ("SMS_INPUT", "Send SMS value", "#0B7285"), ("MAIL_INPUT", "Send mail code", "#5F3DC4"),
         ("AGENT_SEND_BACK", "Reply to agent", "#7048E8")]
for i2, (code, name, col) in enumerate(_send):
    y = 110 + i2 * 56
    d.rect(f"ps-{i2}", 796, y, 172, 46, cls="sub", rx=8)
    d.text(f"ps-{i2}-code", 810, y + 20, code, 9, "t b", style=f"fill:{col}")
    d.text(f"ps-{i2}-name", 810, y + 35, name, 9.5, "t-mut")

# ── terminal / validation ──
d.rect("errors-panel", 20, 530, 960, 52, cls="sub", rx=10)
d.text("ep-title", 36, 549, "TERMINAL", 8.5, "t-mut b")
d.chip("ep-valid", 866, 540, 102, "\u2713 components valid", "#2B8A3E", "#EBFBEE", 9)
d.text("ep-cmd", 36, 566, "$ scenario --validate --check-deno --compile", 9.5, "t-mut")
d.text("ep-ok", 330, 566, "\u2713 no problems found", 9.5, "t b", style="fill:#2B8A3E")

# ── status bar ──
d.chip("status-bar", 20, 592, 76, "\u26A1 trigger", C["pri"], C["priL"], 9)
d.chip("sb-interval", 104, 592, 46, "3m", "#8896A7", "#F1F5F9", 9)
d.chip("sb-draft", 892, 592, 42, "draft", "#8896A7", "#F1F5F9", 9)
d.text("sb-unsaved", 980, 602, "\u25CF Unsaved", 9, "t-mut", "end")

d.key("rb-ai", "AI \u2014 opens the assistant beside the canvas")
d.note("designer-ribbon", "Grouped tools \u2014 History, File, View, AI, Scenario", 500, 8, (500, 14, 500, 22))
d.note("panel-expect", "EXPECT \u2014 what the bot sends, then waits on", 250, 133, (239, 133, 212, 133))
d.note("pe-6", "Agent transfer, the newest EXPECT step", 250, 478, (239, 478, 212, 478))
d.note("panel-send", "SEND \u2014 what the reply side supplies", 750, 133, (761, 133, 788, 133))
d.note("ps-6", "Reply to agent goes with it", 750, 478, (761, 478, 788, 478))
d.note("panel-canvas", "The conversation, top to bottom", 500, 392, (500, 382, 500, 332))
d.note("errors-panel", "What would block publishing", 790, 556, (801, 556, 860, 556))
d.note("status-bar", "Event type, interval, draft or active, saved or not", 300, 602, (289, 602, 158, 602))
d.save()

d = Dia("screen-api", 900, 560, "The API console", "18-api-explorer", "/api")
d.rect("api-page", 20, 16, 860, 528, rx=12)
d.text("api-title", 44, 52, "ScenarioBot API", 17, "t b")
d.chip("api-version", 188, 40, 56, "2.0.0.58", "#8896A7", "#F1F5F9", 9)
d.chip("api-oas", 250, 40, 60, "OAS 3.1.0", "#2B8A3E", "#EBFBEE", 9)
d.text("api-schema-link", 44, 72, "https://api.grossman.bot/openapi.json", 10, "t-mut")

d.rect("api-bar", 44, 86, 812, 54, cls="sub", rx=10)
d.text("api-servers-label", 62, 106, "Servers", 9, "t-mut b")
d.rect("api-server", 62, 112, 150, 24, cls="", rx=6, style="fill:#fff;stroke:#E4EAF4")
d.text("api-server-v", 74, 128, "https://api.grossman.bot", 8.5, "t")
d.rect("api-filter", 224, 112, 398, 24, cls="", rx=6, style="fill:#fff;stroke:#E4EAF4")
d.text("api-filter-v", 236, 128, "Filter by path or description", 9, "t-mut")
d.btn("api-token", 634, 110, 112, "Token active \U0001F512", "ghost", 28)

d.text("api-tag-0", 60, 174, "phones", 14, "t b")
d.text("api-tag-0-n", 840, 174, "15  \u2303", 10, "t-mut", "end")
d.line(44, 186, 856, 186)

_eps = [("GET", "/api/phones/", "List my phones", "#3B5BDB", "#EDF2FF"),
        ("POST", "/api/phones/provision", "Provision phone", "#2B8A3E", "#EBFBEE")]
for i2, (meth, path, summ, fg, bg) in enumerate(_eps):
    y = 198 + i2 * 42
    d.rect(f"api-ep-{i2}", 44, y, 812, 34, cls="sub", rx=8)
    d.chip(f"api-ep-{i2}-method", 56, y + 8, 50, meth, fg, bg, 9)
    d.text(f"api-ep-{i2}-path", 118, y + 22, path, 10.5, "t b")
    d.text(f"api-ep-{i2}-summary", 260, y + 22, summ, 10, "t-mut")

d.rect("api-ep-2", 44, 282, 812, 230, cls="", rx=8, style=f"fill:none;stroke:{C['pri']}")
d.chip("api-ep-2-method", 56, 292, 50, "GET", "#3B5BDB", "#EDF2FF", 9)
d.text("api-ep-2-path", 118, 306, "/api/phones/{phone_id}/qrcode", 10.5, "t b")
d.text("api-ep-2-summary", 300, 306, "Get QR code", 10, "t-mut")
d.line(44, 320, 856, 320)
d.text("api-ep-2-desc", 60, 338,
       "Returns the current QR code, pairing code and connection status from the agent host.", 9.5, "t-mut")
d.text("api-params", 60, 364, "Parameters", 11, "t b")
d.btn("api-send", 742, 352, 100, "Try it out", "ghost", 26)
d.line(44, 374, 856, 374)
d.text("api-param-name", 60, 392, "phone_id", 10, "t b")
d.text("api-param-req", 118, 392, "* required", 8.5, "t", style="fill:#C92A2A")
d.text("api-param-type", 60, 405, "string (path)", 8.5, "t-mut")
d.rect("api-param-in", 300, 382, 240, 24, cls="sub", rx=6)
d.text("api-param-ph", 312, 398, "phone_id", 9, "t-mut")
d.text("api-responses", 60, 432, "Responses", 11, "t b")
d.line(44, 442, 856, 442)
d.text("api-code-200", 60, 462, "200", 10, "t b")
d.text("api-code-200-d", 118, 462, "Successful Response", 10, "t-mut")
d.rect("api-response", 118, 470, 540, 34, cls="sub", rx=6)
d.text("api-response-v", 132, 491,
       '{ "status": "string", "qr_code": "string", "pairing_code": "string" }', 9, "t-mut")

d.note("api-token", "Your session token \u2014 the console signs requests as you", 870, 124, (859, 124, 750, 124))
d.note("api-tag-0", "Endpoints grouped by tag, with how many", 36, 174, (47, 174, 56, 174))
d.note("api-ep-0-method", "The method, colour-coded", 36, 213, (47, 213, 54, 213))
d.note("api-send", "Try it out \u2014 a real request against your own data", 870, 365, (859, 365, 846, 365))
d.note("api-response", "The real response", 36, 487, (47, 487, 114, 487))
d.save()

# ══════════════════════════════════════════════════ playback ══
d = Dia("screen-playback", 660, 520, "Starting a playback recording", "07-playback", "/phones/scenarios/<phone>/<scenario>/playback")
d.rect("pb-dialog", 20, 16, 620, 488, rx=14)
d.text("pb-title", 48, 54, "\u23F1 Set Recording Duration", 15, "t b")
d.text("pb-subtitle", 48, 76, "NEW TEST TRANSFER AGENT \u00B7 TEST AGENT", 10, "t-mut")

d.text("pb-duration-label", 48, 120, "Duration:", 11, "t b")
d.rect("pb-duration", 120, 102, 150, 30, cls="sub", rx=8)
d.text("pb-duration-minus", 136, 122, "\u2212", 14, "t-mut")
d.text("pb-duration-value", 195, 124, "05", 17, "t b", "middle")
d.text("pb-duration-plus", 250, 122, "+", 14, "t-mut")
d.text("pb-duration-unit", 282, 122, "minutes", 11, "t-mut")
for i, lab in enumerate(["2\u2032", "5\u2032", "10\u2032", "15\u2032", "30\u2032"]):
    on = lab == "5\u2032"
    d.rect(f"pb-preset-{i}", 48 + i * 54, 146, 44, 24, cls="" if on else "sub", rx=12,
           style=f"fill:{C['priL']};stroke:{C['pri']}" if on else None)
    d.text(f"pb-preset-{i}-label", 70 + i * 54, 162, lab, 10, "t b" if on else "t-mut",
           "middle", f"fill:{C['pri']}" if on else None)
d.line(48, 190, 612, 190)

d.text("pb-opening-label", 48, 216, "\U0001F4E4 Opening message", 12, "t b")
d.text("pb-opening-hint", 48, 234, "Sent automatically when the call opens, as in the Cloud API",
       9.5, "t-mut")
d.rect("pb-opening", 48, 246, 564, 32, cls="sub", rx=8)
d.text("pb-opening-value", 64, 267, "check_contact (en_US) \u00B7 0 params", 11, "t")
d.text("pb-opening-caret", 594, 267, "\u25BE", 9, "t-mut")
d.rect("pb-freetext", 48, 290, 564, 36, cls="sub", rx=8)
d.text("pb-freetext-value", 64, 313, "Are you a bot?", 11, "t")

d.rect("pb-expires", 48, 340, 564, 32, cls="", rx=8,
       style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("pb-expires-label", 64, 361, "\u23F0 Expires at:", 10.5, "t-mut")
d.text("pb-expires-value", 146, 361, "05:32 PM", 10.5, "t b")

d.btn("pb-cancel", 404, 400, 86, "Cancel", "ghost", 32)
d.btn("pb-start", 502, 400, 110, "\u25B6 Start Recording", "primary", 32)

d.key("pb-freetext", "The free-text opening message, for an open window")
d.note("pb-duration", "How long the call stays open \u2014 a budget for the whole conversation",
       300, 86, (290, 94, 200, 100))
d.note("pb-opening", "A template, or free text if the window is already open",
       28, 262, (39, 262, 44, 262))
d.note("pb-expires", "The duration as a clock time, before you commit", 28, 356,
       (39, 356, 44, 356))
d.note("pb-start", "Start recording \u2014 this opens a real call", 300, 440, (311, 440, 498, 420))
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
d.chip("lg-last", 244, 231, 58, "Last used", C["pri"], "#FFFFFF;stroke:" + C["pri"], 8.5)
d.note("lg-email", "Email and password, or a provider below", 138, 137, (149, 137, 174, 137))
d.note("lg-submit", "Sign in", 482, 210, (471, 210, 446, 210))
d.note("lg-google", "Google and GitHub sign-in — same account either way", 242, 290)
d.note("lg-github", "First sign-in creates the account", 378, 290)
d.note("lg-last", "Last used \u2014 how you signed in last time on this browser", 508, 240, (497, 240, 306, 240))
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
d = Dia("screen-settings-locale", 1000, 560, "Language and country settings", "22-languages", "/settings/locale")
d.rect("loc-dialog", 20, 16, 900, 528, rx=14)
d.text("loc-title", 44, 46, "User settings", 15, "t b")
d.text("loc-close", 898, 46, "\u00D7", 15, "t-mut", "end")
d.line(20, 66, 920, 66)
_lside = [("\U0001F464", "Personal details"), ("\U0001F48E", "Plan"), ("\U0001F4B3", "Billing"),
          ("\U0001F4F1", "Rental credit"),
          ("\U0001F30D", "Language & countries"), ("\U0001F4A4", "Rest"),
          ("\U0001F510", "Two-step verification"), ("\u2699\uFE0F", "Advanced settings")]
for i, (ic, lab) in enumerate(_lside):
    y = 82 + i * 34
    on = i == 3
    d.rect(f"loc-side-{i}", 32, y, 176, 28, cls="", rx=8,
           style=f"fill:{C['priL']};stroke:{C['pri']}55" if on else "fill:none;stroke:none")
    d.text(f"loc-side-{i}-label", 46, y + 19, f"{ic}  {lab}", 11, "t b" if on else "t",
           style=f"fill:{C['pri']}" if on else "")
d.rect("loc-side-2-dot", 194, 160, 7, 7, cls="", rx=3.5, style=f"fill:{C['warn']};stroke:none")
d.line(216, 66, 216, 492)

d.text("loc-langs-label", 244, 100, "MY LANGUAGES \u00B7 3 OF 4", 9, "t-mut b")
for i, (flag, name, state) in enumerate([("\U0001F1FA\U0001F1F8", "English", "ui"),
                                         ("\U0001F1EE\U0001F1F1", "\u05E2\u05D1\u05E8\u05D9\u05EA", "on"),
                                         ("\U0001F1F7\U0001F1FA", "\u0420\u0443\u0441\u0441\u043A\u0438\u0439", "off"),
                                         ("\U0001F1F8\U0001F1E6", "\u0627\u0644\u0639\u0631\u0628\u064A\u0629", "off"),
                                         ("\U0001F1E9\U0001F1EA", "Deutsch", "off"),
                                         ("\U0001F1F5\U0001F1F1", "Polski", "on")]):
    cx, cy = 244 + (i % 3) * 224, 112 + (i // 3) * 42
    on = state in ("ui", "on")
    style = f"fill:{C['priL']};stroke:{C['pri']}" if on else None
    d.rect(f"loc-lang-{i}", cx, cy, 210, 34, cls="" if on else "panel", rx=10, style=style)
    d.text(f"loc-lang-{i}-flag", cx + 16, cy + 22, flag, 13)
    d.text(f"loc-lang-{i}-name", cx + 42, cy + 22, name, 12, "t b" if on else "t",
           style=f"fill:{C['pri']}" if on else None)
    if on:
        d.text(f"loc-lang-{i}-mark", cx + 192, cy + 22, "\u2605" if state == "ui" else "\u2713", 12,
               "t b", "end", f"fill:{C['pri']}")
d.text("loc-langs-hint", 244, 212, "Up to 4 languages. Only these appear in the language menu.", 9.5, "t-mut")

d.text("loc-countries-label", 244, 240, "COUNTRIES", 9, "t-mut b")
d.rect("loc-country-table", 244, 250, 658, 222, rx=10)
d.head("loc-country", 244, 250, 658, [("c", 302, "Country"), ("d", 530, "Code"),
                                      ("l", 620, "Mother tongue"), ("def", 846, "Default")])
for i, (flag, name, dial, tongue, dflt, tick) in enumerate([
        ("\U0001F1FA\U0001F1F8", "United States", "+1", "English", True, True),
        ("\U0001F1EE\U0001F1F1", "Israel", "+972", "\u05E2\u05D1\u05E8\u05D9\u05EA", False, True),
        ("\U0001F1E9\U0001F1EA", "Germany", "+49", "Deutsch", False, True),
        ("\U0001F1EB\U0001F1F7", "France", "+33", "", False, False),
        ("\U0001F1EC\U0001F1E7", "United Kingdom", "+44", "English", False, True),
        ("\U0001F1F5\U0001F1F1", "Poland", "+48", "Polski", False, False)]):
    ry = 280 + i * 32
    if tick:
        d.raw(f'<rect id="loc-row-{i}-tick" x="262" y="{ry+4}" width="14" height="14" rx="4" '
              f'style="fill:{C["pri"]}"/>')
        d.text(f"loc-row-{i}-tick-mark", 269, ry + 15, "\u2713", 9, "t b", "middle", style="fill:#FFFFFF")
    else:
        d.raw(f'<rect id="loc-row-{i}-tick" x="262" y="{ry+4}" width="14" height="14" rx="4" '
              f'style="fill:#FFFFFF;stroke:#BCC5D3;stroke-width:1.5"/>')
    d.text(f"loc-row-{i}-flag", 282, ry + 16, flag, 12)
    d.text(f"loc-row-{i}-name", 302, ry + 16, name, 11, "t b" if tick else "t-mut")
    d.text(f"loc-row-{i}-dial", 530, ry + 16, dial, 11, "t mono" if tick else "t-mut mono")
    d.text(f"loc-row-{i}-tongue", 620, ry + 16, tongue, 10, "t-mut")
    d.raw(f'<circle id="loc-default-{i}" cx="854" cy="{ry+11}" r="7" '
          f'style="fill:{C["pri"] if dflt else "#FFFFFF"};stroke:{C["pri"] if dflt else "#BCC5D3"};stroke-width:1.5"/>')
    if i < 5:
        d.line(244, ry + 26, 902, ry + 26)
d.text("loc-countries-hint", 244, 488, "Only the selected countries appear in phone fields.", 9.5, "t-mut")

d.line(20, 492, 920, 492)
d.btn("loc-cancel", 712, 506, 76, "Cancel", "ghost", 30)
d.btn("loc-save", 798, 506, 108, "Save changes", "primary", 30)

d.note("loc-side-3", "The \U0001F30D tab, down the side of the settings dialog", 36, 54, (36, 64, 36, 196))
d.note("loc-lang-2", "Click a language to add it \u2014 or again to remove it", 952, 129, (941, 129, 908, 129))
d.note("loc-lang-0-mark", "\u2605 is the interface language \u2014 it cannot be removed", 436, 56, (436, 66, 436, 124))
d.note("loc-country-table", "The countries offered in every phone field", 234, 300, (245, 300, 256, 300))
d.note("loc-row-3-tick", "Unticked \u2014 this country is not offered", 234, 390, (245, 390, 256, 380))
d.note("loc-default-0", "The country pre-selected in an empty phone field", 952, 291, (941, 291, 866, 291))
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
d = Dia("screen-contact-edit", 760, 600, "Editing a bot (agent) — the Rest tab",
        "04-contacts", "/phones/<phone>/contacts/<contact>/edit")
d.rect("ce-dialog", 20, 16, 720, 568, rx=14)
d.rect("ce-avatar", 44, 36, 34, 34, cls="", rx=17, style=f"fill:{C['priL']};stroke:{C['pri']}55")
d.text("ce-avatar-i", 61, 58, "D", 13, "t b", "middle", style=f"fill:{C['pri']}")
d.text("ce-name", 92, 50, "Dana Levi", 14, "t b")
d.text("ce-number", 92, 66, "972501234567", 10, "t-mut")
d.text("ce-close", 716, 52, "\u00D7", 15, "t-mut", "end")
d.tabs("ce-tab", 44, 82, ["\U0001F464 General", "\U0001F4A4 Rest", "\U0001F3AF Domain & role", "\U0001F916 Agent"], 1)
d.line(20, 124, 740, 124)

d.rect("ce-rest-box", 44, 144, 672, 336, cls="", rx=10, style="fill:none;stroke:#E4EAF4;stroke-width:1.5")

d.text("ce-type-label", 62, 170, "BOT TYPE", 9, "t-mut b")
d.chip("ce-type-ai", 62, 178, 92, "\U0001F916 AI agent", "#8896A7", "#F1F5F9", 10)
d.chip("ce-type-human", 162, 178, 118, "\U0001F9D1\u200D\U0001F4BC Human agent", C["pri"], C["priL"], 10)
d.chip("ce-type-bot", 288, 178, 68, "\u2699\uFE0F Bot", "#8896A7", "#F1F5F9", 10)
d.text("ce-type-hint", 62, 214,
       "One or more. Rest policy applies when a call is transferred to a human agent.", 10, "t-mut")

d.rect("ce-rest-now-dot", 62, 228, 10, 10, cls="", rx=5, style="fill:none;stroke:#B9C3D4;stroke-width:1.5")
d.text("ce-rest-now", 80, 238, "Not in rest now", 11, "t")

d.rect("ce-follow-dot", 62, 252, 11, 11, cls="", rx=5.5, style="fill:none;stroke:#B9C3D4;stroke-width:1.5")
d.text("ce-follow", 80, 262, "Follow my default", 11, "t")
d.rect("ce-own-dot", 212, 252, 11, 11, cls="", rx=5.5, style=f"fill:{C['pri']};stroke:{C['pri']}")
d.text("ce-own", 230, 262, "Own setting for this bot", 11, "t b")

d.text("ce-mode-label", 62, 290, "REST MODE", 9, "t-mut b")
d.chip("ce-mode-0", 62, 298, 78, "\u2014 No rest", "#8896A7", "#F1F5F9", 10)
d.chip("ce-mode-1", 148, 298, 136, "\U0001F56F Shabbat & holidays", C["pri"], C["priL"], 10)
d.chip("ce-mode-2", 292, 298, 88, "\U0001F4A4 Weekend", "#8896A7", "#F1F5F9", 10)

d.text("ce-loc-label", 62, 342, "LOCATION FOR SHABBAT TIMES", 9, "t-mut b")
d.rect("ce-loc", 62, 350, 440, 28, cls="sub", rx=8)
d.text("ce-loc-v", 76, 369, "Ashdod \u00B7 candles 18 min before sunset", 10.5, "t")
d.text("ce-loc-caret", 486, 369, "\u25BE", 9, "t-mut")

d.text("ce-tz-label", 62, 398, "TIME ZONE", 9, "t-mut b")
d.rect("ce-tz", 62, 406, 440, 28, cls="sub", rx=8)
d.text("ce-tz-v", 76, 425, "Asia/Jerusalem", 10.5, "t")
d.text("ce-tz-caret", 486, 425, "\u25BE", 9, "t-mut")

d.btn("ce-save-rest", 62, 442, 168, "Save bot type & rest", "primary", 30)
d.line(20, 512, 740, 512)
d.btn("ce-save", 44, 528, 86, "\U0001F4BE Save", "primary", 30)
d.btn("ce-cancel", 140, 528, 78, "Cancel", "ghost", 30)

d.note("ce-tab-1", "Four tabs: General, Rest, Domain & role, Agent", 300, 68, (300, 78, 300, 94))
d.note("ce-type-human", "What is on the other end \u2014 one or more", 736, 189, (725, 189, 364, 189))
d.note("ce-rest-now", "This bot's rest status right now", 736, 238, (725, 238, 180, 238))
d.note("ce-own", "Follow the account, or set this bot alone", 736, 262, (725, 262, 368, 262))
d.note("ce-mode-1", "The same modes as the account tab", 736, 309, (725, 309, 388, 309))
d.note("ce-loc", "Only in Shabbat mode", 736, 364, (725, 364, 510, 364))
d.note("ce-save-rest", "This box saves itself \u2014 it does not wait for Save", 736, 457, (725, 457, 238, 457))
d.save()

# ═════════════════════════════════════════ bot dialog: agent ══
d = Dia("screen-contact-agent", 760, 560, "Editing a bot (agent) — the Agent tab",
        "04-contacts", "/phones/<phone>/contacts/<contact>/edit")
d.rect("ca-dialog", 20, 16, 720, 528, rx=14)
d.rect("ca-avatar", 44, 36, 34, 34, cls="", rx=17, style=f"fill:{C['priL']};stroke:{C['pri']}55")
d.text("ca-avatar-i", 61, 58, "S", 13, "t b", "middle", style=f"fill:{C['pri']}")
d.text("ca-name", 92, 50, "Store bot", 14, "t b")
d.text("ca-number", 92, 66, "972501234567", 10, "t-mut")
d.text("ca-close", 716, 52, "\u00D7", 15, "t-mut", "end")
d.tabs("ca-tab", 44, 82, ["\U0001F464 General", "\U0001F4A4 Rest", "\U0001F3AF Domain & role", "\U0001F916 Agent  3"], 3)
d.line(20, 124, 740, 124)
d.text("ca-desc-label", 44, 150, "Agent description", 11.5, "t b")
d.text("ca-desc-hint", 44, 166, "What the agent is, who it serves and what it can do", 10, "t-mut")
d.rect("ca-desc", 44, 176, 470, 68, cls="sub", rx=8)
d.text("ca-desc-1", 58, 198, "Customer service agent of an online store. Answers", 10.5, "t")
d.text("ca-desc-2", 58, 214, "questions about orders, deliveries and returns.", 10.5, "t")
d.text("ca-rules-label", 44, 272, "Business rules", 11.5, "t b")
d.text("ca-rules-hint", 44, 288, "What the agent must always or never do. One rule in each row.", 10, "t-mut")
for i2, rule in enumerate(["Require identity verification before disclosing personal information",
                           "Do not promise refunds without approval",
                           "Transfer to a human agent upon request"]):
    d.rect("ca-rules" if i2 == 0 else f"ca-rule-{i2}", 44, 298 + i2 * 40, 436, 32, cls="sub", rx=8)
    d.text(f"ca-rule-{i2}-v", 58, 318 + i2 * 40, rule, 10.5, "t")
    d.text(f"ca-rule-{i2}-del", 498, 319 + i2 * 40, "\U0001F5D1", 12, "t-mut", "middle")
d.btn("ca-add", 44, 420, 470, "+ Add business rule", "ghost", 32)
d.line(20, 476, 740, 476)
d.btn("ca-save", 44, 494, 86, "\U0001F4BE Save", "primary", 30)
d.btn("ca-cancel", 140, 494, 78, "Cancel", "ghost", 30)
d.note("ca-tab-3", "The Agent tab, with the number of rules", 560, 97, (549, 97, 413, 97))
d.note("ca-desc", "What the agent is \u2014 free text", 560, 210, (549, 210, 518, 210))
d.note("ca-rules", "One business rule in each row", 560, 290, (549, 292, 470, 304))
d.note("ca-rule-1-del", "Remove this rule", 560, 354, (549, 354, 510, 354))
d.note("ca-add", "Add an empty row", 560, 436, (549, 436, 518, 436))
d.note("ca-save", "Saves the whole dialog, except the Rest tab", 560, 509, (549, 509, 224, 509))
d.save()

# ════════════════════════════════════════ scenario settings ══
d = Dia("screen-scenario-settings", 700, 640, "Scenario settings — General & end of call",
        "05-scenarios", "/phones/scenarios/<phone>/<scenario>/design")
d.rect("ss-dialog", 20, 16, 660, 608, rx=14)
d.text("ss-title", 44, 50, "Scenario Settings \u2699\uFE0F", 15, "t b")
d.tabs("ss-tab", 44, 72, ["\U0001F4DD General & end of call", "\u23F1 Time Settings"], 0)
d.line(20, 114, 680, 114)

d.text("ss-name-label", 44, 142, "SCENARIO NAME", 9, "t-mut b")
d.rect("ss-name", 44, 150, 612, 32, cls="sub", rx=8)
d.text("ss-name-v", 58, 171, "Welcome flow", 11, "t")

d.text("ss-desc-label", 44, 204, "DESCRIPTION", 9, "t-mut b")
d.rect("ss-desc", 44, 212, 612, 48, cls="sub", rx=8)
d.text("ss-desc-v", 58, 233, "Brief description of the scenario\u2026", 11, "t-mut")

d.text("ss-event-label", 44, 284, "EVENT TYPE", 9, "t-mut b")
d.rect("ss-event-scheduler", 44, 292, 298, 66, cls="", rx=10,
       style=f"fill:{C['priL']};stroke:{C['pri']}")
d.text("ss-event-scheduler-i", 193, 318, "\U0001F5D3", 15, "t", "middle")
d.text("ss-event-scheduler-t", 193, 336, "Scheduler", 12, "t b", "middle", style=f"fill:{C['pri']}")
d.text("ss-event-scheduler-d", 193, 350, "started by a schedule", 9.5, "t-mut", "middle")
d.rect("ss-event-trigger", 358, 292, 298, 66, cls="sub", rx=10)
d.text("ss-event-trigger-i", 507, 318, "\u26A1", 15, "t", "middle")
d.text("ss-event-trigger-t", 507, 336, "Trigger", 12, "t b", "middle")
d.text("ss-event-trigger-d", 507, 350, "started by an incoming event / API", 9.5, "t-mut", "middle")

d.text("ss-bot-label", 44, 382, "BOT (AGENT)", 9, "t-mut b")
d.rect("ss-bot", 44, 390, 612, 30, cls="sub", rx=8)
d.text("ss-bot-v", 58, 410, "Dana Levi \u00B7 972501234567", 11, "t")
d.text("ss-bot-caret", 640, 410, "\u25BE", 9, "t-mut")

d.text("ss-end-label", 44, 452, "\U0001F3C1 END OF CALL MESSAGE", 9, "t-mut b")
d.chip("ss-end-reset", 556, 442, 60, "\u21BA the end", "#8896A7", "#F1F5F9", 9)
d.rect("ss-end", 44, 460, 612, 54, cls="sub", rx=8)
d.text("ss-end-v", 58, 482, "Thanks, we are done here.", 11, "t")
d.text("ss-end-hint", 44, 530,
       "Sent to the bot before the \U0001F3C1 end marker. Empty = no message.", 10, "t-mut")

d.line(20, 556, 680, 556)
d.btn("ss-cancel", 460, 572, 78, "Cancel", "ghost", 32)
d.btn("ss-save", 548, 572, 108, "\U0001F4BE Save", "primary", 32)

d.note("ss-tab-0", "Two tabs \u2014 the other one holds the timings", 320, 58, (320, 68, 320, 84))
d.note("ss-name", "Where a scenario is renamed", 36, 166, (47, 166, 56, 166))
d.note("ss-event-scheduler", "Started by a schedule, or by an incoming event", 36, 325, (47, 325, 56, 325))
d.note("ss-bot", "Which bot (agent) this scenario talks to", 36, 405, (47, 405, 56, 405))
d.note("ss-end", "The last message before the \U0001F3C1 marker", 36, 487, (47, 487, 56, 487))
d.note("ss-end-reset", "Puts the default back", 668, 452, (657, 452, 620, 452))
d.save()

d = Dia("screen-phone-card", 560, 290, "A phone card in the phone list", "03-phones", "/phones")
d.rect("rent-frame", 13, 9, 314, 248, cls="", rx=15,
       style="fill:none;stroke:#2F9E44;stroke-width:4;stroke-dasharray:10 10")
d.rect("phone-card", 20, 16, 300, 234, rx=12)
d.raw(f'<circle cx="60" cy="74" r="18" fill="{C["pri"]}" fill-opacity="0.15"/>')
d.text("pc-initial", 60, 79, "9", 12, "t b", "middle", f"fill:{C['pri']}")
d.text("phone-name", 90, 66, "972504476645_2", 12, "t b")
d.text("pc-number", 90, 82, "+972504476645", 11, "t")
d.text("pc-id", 90, 96, "972504476645_2", 9, "t-mut")
d.text("signal-bars", 286, 56, "\u2583\u2585\u2587", 12, "t b", "end", style="fill:#2F9E44")
d.rect("status-badge", 44, 110, 252, 3, cls="", rx=2, style=f"fill:{C['pri']}")
d.btn("btn-disconnect", 44, 126, 252, "\u23CF Remove from rental", "danger", 32)
d.btn("btn-manage", 44, 166, 252, "\u2699\uFE0F Manage", "ghost", 32)
d.btn("btn-details", 44, 206, 252, "\u2139\uFE0F Phone details", "ghost", 32)
d.rect("rent-battery", 250, 62, 42, 13, cls="sub", rx=7)
d.rect("rent-battery-fill", 250, 62, 26, 13, cls="", rx=7, style=f"fill:{C['ok']}")

d.note("phone-card", "The card itself \u2014 click it to open the phone", 352, 88, (341, 88, 322, 88))
d.note("signal-bars", "Reception: green active, grey busy, outline disconnected", 352, 56, (341, 56, 292, 54))
d.note("status-badge", "The phone's status, as a coloured bar", 352, 112, (341, 112, 300, 112))
d.note("btn-disconnect", "On a rental: Remove from rental. On your own phone: Disconnect, or Reconnect", 352, 142, (341, 142, 300, 142))
d.note("btn-manage", "Manage \u2014 opens the phone", 352, 182, (341, 182, 300, 182))
d.note("btn-details", "Phone details \u2014 mail address, SMS number, delete", 352, 222, (341, 222, 300, 222))
d.note("rent-battery-fill", "Rental battery, beside the bars \u2014 drains as the rental runs", 352, 24, (341, 24, 274, 60))
d.note("rent-frame", "Green-and-white striped frame \u2014 the phone is rented", 352, 262, (341, 262, 322, 258))
d.save()

d = Dia("screen-settings", 880, 520, "The settings dialog", "14-settings", "/settings")
d.rect("settings-dialog", 20, 16, 840, 488, rx=14)
d.text("settings-title", 44, 46, "User settings", 15, "t b")
d.text("settings-close", 838, 46, "\u00D7", 15, "t-mut", "end")
d.line(20, 66, 860, 66)
_tabs = [("settings-tab-personal", "\U0001F464", "Personal details"),
         ("settings-tab-plan", "\U0001F48E", "Plan"),
         ("settings-tab-billing", "\U0001F4B3", "Billing"),
         ("settings-tab-rent-budget", "\U0001F4F1", "Rental credit"),
         ("settings-tab-locale", "\U0001F30D", "Language & countries"),
         ("settings-tab-rest", "\U0001F4A4", "Rest"),
         ("settings-tab-two-step", "\U0001F510", "Two-step verification"),
         ("settings-tab-advanced", "\u2699\uFE0F", "Advanced settings")]
for i2, (eid, ic, lab) in enumerate(_tabs):
    y = 82 + i2 * 34
    on = eid == "settings-tab-personal"
    d.rect(eid, 32, y, 176, 28, cls="", rx=8,
           style=f"fill:{C['priL']};stroke:{C['pri']}55" if on else "fill:none;stroke:none")
    d.text(f"{eid}-label", 46, y + 19, f"{ic}  {lab}", 11, "t b" if on else "t",
           style=f"fill:{C['pri']}" if on else "")
d.rect("settings-tab-alert", 194, 160, 7, 7, cls="", rx=3.5,
       style=f"fill:{C['warn']};stroke:none")
d.line(216, 66, 216, 452)

d.raw(f'<circle id="settings-avatar" cx="534" cy="116" r="28" fill="{C["pri"]}" fill-opacity="0.15"/>')
d.text("settings-avatar-i", 534, 123, "S", 18, "t b", "middle", f"fill:{C['pri']}")
d.text("settings-avatar-hint", 534, 160, "Click to change photo", 9.5, "t-mut", "middle")

d.text("settings-name-label", 244, 186, "FULL NAME", 9, "t-mut b")
d.rect("settings-name", 244, 194, 580, 30, cls="sub", rx=8)
d.text("settings-name-value", 258, 214, "SALEMAN", 11, "t")

d.text("settings-email-label", 244, 246, "EMAIL", 9, "t-mut b")
d.rect("settings-email", 244, 254, 580, 30, cls="sub", rx=8)
d.text("settings-email-value", 258, 274, "Michal@michal-solutions.com", 11, "t-mut")

d.text("settings-lang-label", 244, 306, "LANGUAGE", 9, "t-mut b")
d.rect("settings-lang", 244, 314, 580, 30, cls="sub", rx=8)
d.text("settings-lang-value", 258, 334, "\U0001F1FA\U0001F1F8 English", 11, "t")
d.text("settings-lang-caret", 806, 334, "\u25BE", 9, "t-mut")

d.text("settings-package-label", 244, 366, "PACKAGE", 9, "t-mut b")
d.rect("settings-package", 244, 374, 466, 30, cls="sub", rx=8)
d.text("settings-package-value", 258, 394, "Advanced", 11, "t-mut")
d.btn("settings-change-plan", 720, 374, 104, "Change plan", "ghost", 30)

d.line(20, 452, 860, 452)
d.btn("settings-cancel", 652, 466, 76, "Cancel", "ghost", 30)
d.btn("settings-save", 738, 466, 108, "Save changes", "primary", 30)

d.key("settings-tab-two-step", "The \U0001F510 Two-step verification tab")
d.key("settings-tab-advanced", "The \u2699\uFE0F Advanced settings tab")
d.note("settings-dialog", "Settings, over the screen you were on", 300, 8, (300, 14, 300, 24))
d.note("settings-tab-personal", "The tabs run down the side \u2014 seven of them", 124, 480, (124, 470, 124, 320))
d.note("settings-tab-alert", "Orange dot \u2014 this tab needs attention", 420, 118, (409, 118, 204, 162))
d.note("settings-avatar", "Click to change the photo", 700, 116, (689, 116, 568, 116))
d.note("settings-package", "Read-only \u2014 Change plan opens the \U0001F48E Plan tab", 170, 390, (181, 390, 238, 390))
d.note("settings-save", "One Save changes for the whole dialog", 540, 436, (551, 436, 790, 460))
d.save()

d = Dia("screen-topbar", 1020, 160, "The top bar", "14-settings", "/phones")
d.rect("tb-bar", 20, 16, 980, 52, rx=12)
d.raw(f'<circle cx="52" cy="42" r="15" fill="{C["pri"]}" fill-opacity="0.18"/>')
d.text("tb-logo-i", 52, 47, "\u25CF\u25CF", 9, "t b", "middle", f"fill:{C['pri']}")
d.chip("tb-nav-0", 78, 30, 72, "Phones", C["pri"], C["priL"], 10)
for i2, lab in enumerate(["Schedules", "Parallel Executions", "Rented phones"]):
    x = 158 + sum(len(l) * 6.4 + 26 for l in ["Schedules", "Parallel Executions"][:i2])
    d.text(f"tb-nav-{i2+1}", x, 46, lab, 10.5, "t")
d.text("tb-advanced", 646, 46, "\U0001F48E Advanced", 10, "t b", style=f"fill:{C['pri']}")
d.ai("tb-ai", 744, 27, 30)
d.raw(f'<circle cx="773" cy="29" r="4" fill="#22C55E"/>')
d.chip("tb-rest-badge", 782, 32, 34, "\U0001F4A4", "#8896A7", "#F1F5F9", 10)
d.text("tb-theme", 834, 46, "\u2600", 12, "t-mut")
d.text("tb-api", 862, 46, "</> API", 10, "t")
d.text("tb-lang", 916, 46, "\U0001F1FA\U0001F1F8 EN \u25BE", 10, "t")
d.text("tb-bell", 960, 46, "\U0001F514", 11, "t-mut")
d.raw(f'<circle id="tb-avatar" cx="984" cy="42" r="13" fill="{C["pri"]}" fill-opacity="0.18"/>')

d.note("tb-nav-0", "The four main screens", 120, 96, (120, 86, 120, 70))
d.note("tb-advanced", "Advanced \u2014 the plan badge and what it unlocks", 560, 96, (571, 96, 646, 74))
d.note("tb-ai", "The AI assistant and your rest status, side by side", 760, 112, (760, 102, 760, 74))
d.note("tb-api", "API console \u2014 hidden until two-step is done", 880, 112, (880, 102, 876, 74))
d.note("tb-avatar", "Your avatar \u2014 Settings, Privacy Policy, Help, Logout", 940, 96, (951, 96, 980, 72))
d.save()

d = Dia("screen-phone-info", 600, 470, "The phone details dialog", "03-phones", "/phones")
d.rect("pi-dialog", 20, 16, 560, 438, rx=14)
d.raw(f'<circle cx="60" cy="58" r="18" fill="{C["pri"]}" fill-opacity="0.15"/>')
d.text("pi-initial", 60, 63, "9", 12, "t b", "middle", f"fill:{C['pri']}")
d.text("pi-name", 92, 52, "972504476645_2", 13, "t b")
d.text("pi-number", 92, 70, "+972504476645", 11, "t-mut")
d.chip("pi-rented", 466, 44, 92, "Not rented", "#8896A7", "#F1F5F9", 10)

d.rect("pi-mail", 44, 100, 512, 86, cls="", rx=10, style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("pi-mail-label", 64, 126, "\U0001F4E7  Mail address", 11, "t b")
d.text("pi-mail-value", 64, 152, "972504476645@grossmanbot.download", 12, "t b mono")
d.text("pi-mail-copy", 536, 152, "Copy", 11, "t b", "end", style=f"fill:{C['pri']}")
d.text("pi-mail-hint", 64, 172,
       "Mail sent here reaches this phone's scenarios (Receive mail card).", 9.5, "t-mut")

d.rect("pi-sms", 44, 200, 512, 86, cls="", rx=10, style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("pi-sms-label", 64, 226, "\u2709\uFE0F  Number for SMS", 11, "t b")
d.text("pi-sms-value", 64, 252, "+972504476645", 12, "t-mut b mono")
d.text("pi-sms-hint", 64, 272, "SMS is available only on a rented phone.", 9.5, "t-mut")

d.btn("pi-delete", 44, 390, 136, "\U0001F5D1 Delete phone", "ghost", 32)
d.text("pi-close", 536, 411, "Close", 12, "t b", "end", style=f"fill:{C['pri']}")

d.note("pi-rented", "Rented or not \u2014 a rented one shows a live countdown and when it ends", 590, 58, (579, 58, 562, 58))
d.note("pi-mail", "The phone's own inbox address, with Copy", 36, 143, (47, 143, 56, 143))
d.note("pi-sms", "The SIM's number \u2014 live only while the phone is rented", 36, 250, (47, 250, 56, 250))
d.note("pi-delete", "Delete phone \u2014 not offered while the phone is rented", 36, 406, (47, 406, 56, 406))
d.save()

d = Dia("screen-call-grid", 1020, 400, "One bot's scenario calls", "11-reading-a-call", "/phones/<phone>/contacts/<contact>/calls")
d.btn("cg-back", 32, 24, 80, "\u2190 \u2303 Back", "ghost", 28)

d.rect("cg-header", 32, 66, 956, 62, rx=12)
d.raw(f'<circle id="cg-avatar" cx="70" cy="97" r="18" fill="{C["pri"]}" fill-opacity="0.15"/>')
d.text("cg-avatar-i", 70, 103, "T", 13, "t b", "middle", f"fill:{C['pri']}")
d.text("cg-name", 100, 93, "TEST AGENT", 14, "t b")
d.text("cg-number", 100, 112, "972546252491", 10.5, "t-mut")
d.chip("cg-status", 898, 88, 62, "ACTIVE", C["ok"], C["okL"], 9)

d.text("cg-heading", 32, 160, "\U0001F4DE Scenario calls", 13, "t b")
d.text("cg-count", 146, 160, "2 calls \u00B7 page 1/1", 10.5, "t-mut")
d.rect("cg-filter-all", 848, 146, 44, 24, cls="", rx=8, style=f"fill:{C['pri']}")
d.text("cg-filter-all-label", 870, 162, "All", 10, "t b", "middle", style="fill:#FFFFFF")
d.rect("cg-filter-done", 898, 146, 72, 24, cls="sub", rx=8)
d.text("cg-filter-done-label", 934, 162, "Completed", 9.5, "t-mut", "middle")

d.rect("cg-table", 32, 180, 956, 136, rx=10)
d.head("cg", 32, 180, 956, [("sc", 48, "Scenario"), ("st", 330, "Status"), ("sd", 450, "Started"),
                            ("du", 596, "Duration"), ("ms", 686, "Messages"),
                            ("mm", 776, "Mismatches"), ("so", 876, "Source")])
_rows = [("Completed", "12/20, 03:34 PM", "1:50", "4/3", "\u23F0 Scheduled"),
         ("Completed", "12/20, 03:27 PM", "\u2014", "0", "\u26A1 Trigger")]
for i, (st, started, dur, msg, source) in enumerate(_rows):
    ry = 222 + i * 46
    d.text(f"cg-{i}-scenario", 48, ry + 16, "NEW TEST TRANSFER AGENT", 11, "t b")
    d.chip(f"cg-{i}-status", 330, ry + 3, 78, st, C["ok"], C["okL"], 9)
    d.text(f"cg-{i}-started", 450, ry + 16, "\U0001F552 " + started, 10, "t")
    d.text(f"cg-{i}-duration", 596, ry + 16, "\u23F1 " + dur, 10, "t")
    d.text(f"cg-{i}-messages", 686, ry + 16, "\U0001F4AC " + msg, 10, "t")
    d.text(f"cg-{i}-mismatch", 776, ry + 16, "\u2014", 10, "t-mut")
    d.text(f"cg-{i}-source", 848, ry + 16, source, 10, "t-mut")
    d.rect(f"cg-{i}-flow", 920, ry + 2, 58, 26, cls="", rx=8, style=f"fill:{C['warn']}")
    d.text(f"cg-{i}-flow-label", 949, ry + 19, "\U0001F500 Flow", 10, "t b", "middle",
           style="fill:#FFFFFF")
    if i == 0:
        d.line(32, ry + 36, 988, ry + 36)

d.note("cg-header", "Whose calls these are \u2014 reached by \U0001F4DE on the bot's row", 300, 46,
       (300, 54, 300, 62))
d.note("cg-0-source", "What started it \u2014 \u23F0 a schedule or \u26A1 a trigger", 760, 372,
       (760, 362, 860, 250))
d.note("cg-0-messages", "Sent out of expected \u2014 and mismatches beside it", 500, 372,
       (500, 362, 700, 250))
d.note("cg-0-flow", "\U0001F500 Flow opens the call", 820, 90, (831, 92, 940, 220))
d.save()

d = Dia("screen-call-flow", 880, 700, "The flow chart of a finished call", "11-reading-a-call", "/phones/<phone>/contacts/<contact>/calls/<call>")
d.rect("cf-dialog", 20, 16, 840, 668, rx=14)
d.btn("cf-close", 40, 32, 74, "\u2715 Close", "ghost", 28)
d.text("cf-title", 132, 46, "NEW TEST TRANSFER AGENT", 14, "t b")
d.text("cf-snapshot", 132, 66, "Flow chart \u00B7 Snapshot \u00B7 \U0001F552 12/20, 03:34 PM", 10, "t-mut")

d.rect("cf-tab-flow", 40, 84, 102, 30, cls="", rx=8,
       style=f"fill:{C['priL']};stroke:{C['pri']}")
d.text("cf-tab-flow-label", 91, 103, "\U0001F500 Flow chart", 10, "t b", "middle",
       style=f"fill:{C['pri']}")
d.rect("cf-tab-events", 150, 84, 104, 30, cls="sub", rx=8)
d.text("cf-tab-events-label", 192, 103, "\U0001F4E1 Events", 10, "t-mut", "middle")
d.chip("cf-tab-events-count", 228, 90, 24, "21", C["pri"], C["priL"], 9)
d.line(20, 120, 860, 120)

for i, (lab, w) in enumerate([("\u23F0 Scheduled", 92), ("\U0001F3AF Priority 15", 96),
                              ("\U0001F4AC Delay 3:00", 92), ("\U0001F552 Estimated 18:00", 110)]):
    cx = 40 + sum([92, 96, 92][:i]) + i * 8
    d.rect(f"cf-chip-{i}", cx, 134, w, 24, cls="sub", rx=12)
    d.text(f"cf-chip-{i}-label", cx + w / 2, 150, lab, 9.5, "t", "middle")

d.text("cf-legend-done", 40, 182, "\u2713 Done", 10, "t b", style=f"fill:{C['ok']}")
d.text("cf-legend-failed", 104, 182, "\u2717 Failed", 10, "t b", style=f"fill:{C['bad']}")
d.text("cf-legend-notreached", 172, 182, "\u25A2 Not reached", 10, "t-mut")
d.rect("cf-legend-attempts", 262, 168, 40, 18, cls="", rx=9, style=f"fill:{C['warn']}")
d.text("cf-legend-attempts-label", 282, 181, "\U0001F501 \u00D7N", 9, "t b", "middle",
       style="fill:#FFFFFF")
d.text("cf-legend-attempts-text", 310, 182, "Attempts", 10, "t-mut")
d.text("cf-hint", 40, 204, "\U0001F4A1 Click a leaf for full details", 9.5, "t-mut")

d.raw('<line x1="440" y1="216" x2="440" y2="664" class="line"/>')
_steps = [("INPUT", "input", "46471b55", "send", 0, "05:34:42 PM", "+120:00"),
          ("TEXT", "yes", "4dcf7880", "expect", 1, "05:35:01 PM", "+120:19"),
          ("INPUT", "i want agent please", "b1206ede", "send", 0, "05:35:04 PM", "+120:22"),
          ("TEXT", "transfer", "5fd00a31", "expect", 1, "05:35:47 PM", "+121:05"),
          ("AGENT_TRANSFER", "agent_transfer", "ff56397c", "expect", 1, "05:36:25 PM", "+121:43"),
          ("AGENT_SEND_BACK", "this is your name {{AgentName}}", "30700c01", "send", 0,
           "05:36:28 PM", "+121:46")]
_ic = {"INPUT": "\u270F\uFE0F", "TEXT": "\U0001F4AC", "AGENT_TRANSFER": "\U0001F9D1\u200D\U0001F4BC",
       "AGENT_SEND_BACK": "\U0001F501"}
for i, (kind, val, sid, side, col, clock, off) in enumerate(_steps):
    cx = 40 if col == 0 else 240
    cw = 560 if col == 0 else 580
    cy = 226 + i * 72
    d.rect(f"cf-step-{i}", cx, cy, cw, 60, cls="", rx=10,
           style=f"fill:{C['okL']};stroke:{C['ok']};stroke-width:1.5")
    d.text(f"cf-step-{i}-icon", cx + 16, cy + 24, _ic[kind], 12)
    d.text(f"cf-step-{i}-kind", cx + 38, cy + 24, kind, 9.5, "t b", style=f"fill:{C['pri']}")
    d.text(f"cf-step-{i}-value", cx + 42 + 7.2 * len(kind), cy + 24, val, 11, "t b")
    d.rect(f"cf-step-{i}-id", cx + 16, cy + 34, 62, 17, cls="sub", rx=5)
    d.text(f"cf-step-{i}-id-text", cx + 47, cy + 46, sid, 8.5, "t mono", "middle")
    d.text(f"cf-step-{i}-side", cx + 86, cy + 46,
           ("\U0001F4E5 " if side == "expect" else "\U0001F4E4 ") + side, 9, "t-mut")
    d.text(f"cf-step-{i}-ok", cx + cw - 20, cy + 24, "\u2713", 12, "t b", "end",
           f"fill:{C['ok']}")
    d.text(f"cf-step-{i}-time", cx + cw - 20, cy + 46, f"\U0001F552 {clock} ({off})", 9.5,
           "t-mut", "end")

d.note("cf-snapshot", "Snapshot \u2014 the scenario as it was when this call ran", 700, 66,
       (689, 66, 404, 66))
d.note("cf-chip-0", "What the call ran under \u2014 not what happened", 700, 148,
       (689, 148, 500, 148))
d.note("cf-legend-done", "How to read a card", 700, 182, (689, 182, 356, 182))
d.note("cf-step-0", "Send steps on the left, expect steps on the right", 700, 256,
       (689, 256, 606, 256))
d.note("cf-step-4", "The step id \u2014 the same one in the export and in every event",
       130, 557, (141, 557, 250, 557))
d.note("cf-tab-events", "The raw timeline, with a count", 350, 100, (339, 100, 262, 100))
d.save()

d = Dia("screen-schedule-edit", 780, 560, "A schedule and its three tabs", "09-schedules", "/scheduling")
d.rect("se-dialog", 20, 16, 740, 528, rx=14)
d.text("se-name", 44, 50, "transfer agent", 15, "t b")
d.chip("se-status", 622, 36, 76, "\u25CF Ready", C["pri"], C["priL"], 10)
d.text("se-close", 738, 50, "\u00D7", 14, "t-mut", "end")
d.text("se-last-label", 44, 72, "Last Run:", 10, "t-mut")
d.text("se-last", 96, 72, "\u2014", 10, "t")
d.text("se-next-label", 118, 72, "\u00B7 Next Run:", 10, "t-mut")
d.text("se-next", 182, 72, "12/21/26, 07:00 AM", 10, "t b", style=f"fill:{C['pri']}")
d.text("se-cron", 44, 90, "cron: 0 9 * * *", 10, "t-mut mono")

d.rect("se-tab-schedule", 44, 106, 98, 30, cls="sub", rx=8)
d.text("se-tab-schedule-label", 93, 125, "\u23F0 Schedule", 10, "t-mut", "middle")
d.rect("se-tab-run", 150, 106, 70, 30, cls="", rx=8, style=f"fill:{C['priL']};stroke:{C['pri']}")
d.text("se-tab-run-label", 185, 125, "\u25B6 Run", 10, "t b", "middle", f"fill:{C['pri']}")
d.rect("se-tab-log", 228, 106, 104, 30, cls="sub", rx=8)
d.text("se-tab-log-label", 280, 125, "\U0001F4CB Event Log", 10, "t-mut", "middle")
d.line(20, 142, 760, 142)

d.btn("se-run-now", 44, 168, 112, "\u25B6 Run Now", "primary", 34)
d.text("se-run-hint", 172, 190, "The scheduler fires on its next pass after you click",
       10.5, "t-mut")

d.rect("se-facts", 44, 224, 616, 78, rx=10)
d.text("se-facts-next-label", 68, 252, "NEXT RUN", 9, "t-mut b")
d.text("se-facts-next", 68, 276, "12/21/26, 07:00 AM", 11, "t b", style=f"fill:{C['pri']}")
d.text("se-facts-last-label", 268, 252, "LAST RUN", 9, "t-mut b")
d.text("se-facts-last", 268, 276, "\u2014", 11, "t")
d.text("se-facts-status-label", 388, 252, "STATUS", 9, "t-mut b")
d.chip("se-facts-status", 388, 264, 76, "\u25CF Ready", C["pri"], C["priL"], 10)

d.rect("se-log-preview", 44, 326, 616, 158, cls="", rx=10,
       style="fill:none;stroke:#E4EAF4;stroke-width:1.5;stroke-dasharray:5 5")
d.text("se-log-title", 64, 352, "\u25BC TEST AGENT", 11, "t b")
d.text("se-log-scenario", 170, 352, "NEW TEST TRANSFER AGENT", 10, "t-mut")
d.chip("se-log-chip", 580, 340, 56, "Stuck", C["warn"], C["warnL"], 9)
d.text("se-log-meta", 64, 374,
       "\U0001F552 12/20/26, 03:34 PM   \U0001F3C1 12/20/26, 03:36 PM   scheduler   \u23F1 110s",
       9.5, "t-mut")
d.text("se-log-msgs", 636, 374, "0/7 messages", 9.5, "t b", "end", f"fill:{C['pri']}")
for i, (ev, sid, kind, clock) in enumerate(
        [("step_started", "pewu7o4", "(send_message)", "05:34:42 PM"),
         ("message_sent", "pewu7o4", "(send_message)", "05:34:48 PM"),
         ("reply_received", "\u2014", "", "05:35:02 PM")]):
    ey = 396 + i * 28
    d.raw(f'<circle id="se-log-ev-{i}-dot" cx="76" cy="{ey+6}" r="4" style="fill:{C["pri"]}"/>')
    d.text(f"se-log-ev-{i}", 92, ey + 10, ev, 10, "t b mono")
    d.text(f"se-log-ev-{i}-id", 220, ey + 10, sid, 10, "t mono")
    d.text(f"se-log-ev-{i}-kind", 300, ey + 10, kind, 9.5, "t-mut")
    d.text(f"se-log-ev-{i}-time", 636, ey + 10, clock, 9.5, "t-mut", "end")

d.line(20, 500, 760, 500)
d.text("se-tab-note", 44, 524, "The \u23F0 Schedule tab holds the same form you filled in \u2014 with the phone fixed.",
       10, "t-mut")

d.key("se-tab-schedule", "The \u23F0 Schedule tab \u2014 the form, with the phone fixed")
d.note("se-next", "The clearest sign a schedule is really set up", 420, 8, (420, 14, 260, 66))
d.note("se-cron", "Your type and time, turned into one line \u2014 read-only", 480, 92,
       (469, 92, 150, 92))
d.note("se-run-now", "Run it now, without waiting for the clock", 110, 155, (110, 166, 110, 168))
d.note("se-log-preview", "Every run this schedule produced, newest first", 700, 400,
       (689, 400, 666, 400))
d.note("se-log-chip", "The schedule\u2019s own word for the firing \u2014 not the call\u2019s status",
       700, 340, (689, 340, 642, 340))
d.save()

d = Dia("screen-rent-dialog", 620, 470, "Renting a phone", "20-rented-phones", "/rent")
d.rect("rd-dialog", 20, 16, 580, 438, rx=14)
d.text("rd-title", 48, 58, "Rent +972504477197", 16, "t b")
d.text("rd-sub", 48, 78, "SM-A065F \u00B7 Android 16 \u00B7 WhatsApp verified", 10, "t-mut")

# -- the price block --
d.rect("rd-price", 48, 96, 522, 86, cls="", rx=10,
       style=f"fill:{C['priL']};stroke:{C['pri']}33")
d.text("rd-price-hour", 70, 134, "$5.00", 24, "t b", style=f"fill:{C['pri']}")
d.text("rd-price-unit", 142, 134, "/ hour", 12, "t", style=f"fill:{C['pri']}")
d.text("rd-price-min", 70, 158, "= $0.0833 a minute \u00B7 every minute that starts is charged",
       10.5, "t-mut")
d.chip("rd-price-open", 404, 112, 146, "until you stop", C["pri"], "#FFFFFF", 9.5)

# -- the Shabbat bonus, when the rest policy earns it --
d.rect("rd-bonus", 48, 194, 522, 44, cls="", rx=10,
       style=f"fill:{C['okL']};stroke:{C['ok']}33")
d.text("rd-bonus-icon", 70, 222, "\U0001F56F", 13)
d.text("rd-bonus-text", 94, 221,
       "No charge on Shabbat and Yom Tov \u2014 Ashdod", 11.5, "t b",
       style=f"fill:{C['ok']}")

d.rect("rd-balance", 48, 252, 522, 36, cls="sub", rx=10)
d.text("rd-balance-text", 70, 275,
       "The amount is added to your balance (Settings \u2192 Billing).", 11, "t")

d.text("rd-terms-1", 48, 318, "The phone is handed over clean (setup templates are kept).",
       11, "t")
d.text("rd-terms-2", 48, 338, "When you stop, it returns to the pool and everything",
       11, "t")
d.text("rd-terms-3", 48, 358, "created on it is deleted.", 11, "t")

d.btn("rd-cancel", 404, 392, 76, "Cancel", "ghost", 32)
d.btn("rd-start", 490, 392, 80, "Rent", "primary", 32)

d.note("rd-price", "The hour price, and the minute it is billed in", 28, 128,
       (39, 128, 44, 128))
d.note("rd-bonus", "Shown only if your rest policy earns it", 28, 216,
       (39, 216, 44, 216))
d.note("rd-balance", "Not paid now \u2014 it joins this month's bill", 28, 272,
       (39, 272, 44, 272))
d.note("rd-start", "Rent \u2014 the meter starts at once", 530, 448,
       (530, 437, 530, 426))
d.key("rd-cancel", "Close without renting")
d.key("rd-title", "The number you are about to rent")
d.save()

d = Dia("screen-chat-view", 560, 660, "The chat view", "12-chat-view", "/phones/<phone>/calls/<contact>")
# -- WhatsApp-green header --
d.rect("chat-header", 20, 16, 520, 56, cls="", rx=0, style=f"fill:{C['wa']}")
d.text("chat-back", 40, 50, "\u2190", 16, "", style="fill:#FFFFFF")
d.raw(f'<circle cx="80" cy="44" r="19" style="fill:{C["waBtn"]}"/>')
d.text("chat-avatar-i", 80, 50, "T", 14, "t b", "middle", "fill:#FFFFFF")
d.text("chat-name", 108, 40, "TEST AGENT", 12.5, "t b", style="fill:#FFFFFF")
d.text("chat-number", 108, 57, "972546252491", 9.5, "t", style="fill:#FFFFFFBB")
d.text("chat-count", 452, 49, "13 messages", 10, "t", "end", "fill:#FFFFFFCC")
d.text("chat-refresh", 516, 50, "\u21BB", 14, "", "end", "fill:#FFFFFF")

# -- the 24-hour window banner --
d.rect("chat-window-banner", 20, 72, 520, 40, cls="", rx=0,
       style=f"fill:{C['okL']};stroke:none")
d.text("chat-window-icon", 38, 92, "\U0001F7E2", 11)
d.text("chat-window-title", 58, 92, "Conversation window is open", 10.5, "t b",
       style=f"fill:{C['ok']}")
d.text("chat-window-sub", 58, 106, "Free-form messages allowed for another 21 h", 9.5, "t",
       style=f"fill:{C['ok']}CC")

# -- the conversation --
d.rect("chat-body", 20, 112, 520, 468, cls="", rx=0, style=f"fill:{C['waBg']}")
d.rect("chat-date", 236, 126, 88, 20, cls="", rx=10, style="fill:#FFFFFFCC")
d.text("chat-date-label", 280, 140, "12/20/2026", 9, "t-mut", "middle")

_msgs = [("in", "transfer", "15:35:45", 160),
         ("in", "hello Monica how can", "15:36:23", 220),
         ("out", "this is your name Monica", "15:36:29", 280),
         ("out", "\u2705", "15:36:33", 340),
         ("out", "the end", "15:36:38", 400),
         ("out", "\U0001F3C1\U0001F3C1", "15:36:40", 460)]
for i, (side, txt, clock, y) in enumerate(_msgs):
    w = max(136, 26 + 6.6 * len(txt))
    x = 38 if side == "in" else 522 - w
    fill = "#FFFFFF" if side == "in" else C["waOut"]
    eid = f"msg-in-{i}" if side == "in" else f"msg-out-{i}"
    d.rect(eid, x, y, w, 52, cls="", rx=9,
           style=f"fill:{fill};stroke:#00000014")
    d.text(f"{eid}-who", x + 12, y + 16, "\U0001F916 bot" if side == "in" else "\U0001F464 customer",
           8.5, "t-mut")
    d.text(f"{eid}-text", x + 12, y + 34, txt, 11, "t")
    d.text(f"{eid}-time", x + w - 12, y + 46, clock, 8, "t-mut", "end")

# -- composer --
d.rect("chat-composer", 20, 580, 520, 64, cls="", rx=0, style="fill:#F0F2F5")
d.rect("chat-input", 36, 592, 364, 40, cls="", rx=20, style="fill:#FFFFFF;stroke:#00000012")
d.text("chat-input-ph", 54, 617, "Type a message\u2026", 11, "t-mut")
d.raw('<circle id="chat-template-btn" cx="432" cy="612" r="21" '
      'style="fill:#FFFFFF;stroke:#128C7E;stroke-width:1.5"/>')
d.text("chat-template-btn-i", 432, 618, "\U0001F4CB", 14, "", "middle")
d.raw(f'<circle id="chat-send-btn" cx="492" cy="612" r="21" style="fill:{C["waBtn"]}"/>')
d.text("chat-send-btn-i", 492, 618, "\u27A4", 14, "", "middle", "fill:#FFFFFF")

d.note("chat-header", "Who you are talking to, and how many messages are loaded",
       300, 8, (300, 14, 300, 22))
d.note("chat-window-banner", "Whether the 24-hour window is open \u2014 four states", 552, 92,
       (541, 92, 536, 92))
d.note("msg-in-0", "The bot (agent) \u2014 the side under test", 552, 186, (541, 186, 176, 186))
d.note("msg-out-2", "Your phone, playing the customer", 552, 306, (541, 306, 528, 306))
d.note("chat-template-btn", "A template \u2014 the only way in when the window is shut",
       300, 656, (300, 646, 428, 634))
d.note("chat-send-btn", "Free text \u2014 needs the window open", 552, 612, (541, 612, 514, 612))
d.save()

d = Dia("screen-rent-list", 1020, 600, "Choosing a phone to rent", "20-rented-phones", "/rent")
d.text("rent-title", 32, 44, "Choose your phone", 15, "t b")
d.text("rent-count", 186, 44, "(3)", 15, "t b", style=f"fill:{C['pri']}")
d.text("rent-price-line", 32, 66,
       "$5.00 / hour \u00B7 billed per minute \u00B7 until you stop \u00B7 ", 10.5, "t-mut")
d.text("rent-price-bonus", 290, 66, "No charge on Shabbat and Yom Tov", 10.5, "t b",
       style=f"fill:{C['warn']}")

# -- what is left to spend, and a way to add to it --
d.rect("rent-credit", 636, 28, 352, 50, cls="", rx=10,
       style=f"fill:{C['priL']};stroke:{C['pri']}33")
d.text("rent-credit-label", 654, 46, "RENTAL CREDIT", 8.5, "t-mut b")
d.text("rent-credit-left", 654, 68, "$224.42", 16, "t b", style=f"fill:{C['pri']}")
d.text("rent-credit-mins", 716, 68, "\u2248 44 h at $5.00 an hour", 9.5, "t-mut")
d.btn("rent-credit-topup", 896, 40, 76, "Top up", "primary", 26)

# -- the prefix filter and the four chips --
d.text("rent-prefix-label", 32, 92, "Number starts with\u2026", 9.5, "t-mut")
d.rect("rent-prefix", 32, 100, 200, 34, cls="sub", rx=9)
d.text("rent-prefix-val", 50, 122, "+972 50", 11.5, "t mono")
for i, (lab, n, on) in enumerate([("All", "3", True), ("Available", "2", False),
                                  ("Rented", "1", False), ("Mine", "1", False)]):
    x = 252 + i * 104
    d.rect(f"rent-filter-{i}", x, 100, 94, 34, cls="" if on else "sub", rx=17,
           style=f"fill:{C['pri']};stroke:none" if on else None)
    d.text(f"rent-filter-{i}-l", x + 47, 122, f"{lab}  {n}", 10.5,
           "t b" if on else "t", "middle", "fill:#FFFFFF" if on else None)

# -- the banner a finished rental leaves behind --
d.rect("rent-banner", 32, 148, 956, 36, cls="", rx=9,
       style=f"fill:{C['okL']};stroke:{C['ok']}33")
d.text("rent-banner-text", 52, 171,
       "\u2713  Rental of +972504477197 ended. Total: $0.25", 11.5, "t b",
       style=f"fill:{C['ok']}")

# -- three handsets --
_cards = [("+972504477197", "Mine", True, "WhatsApp", C["ok"]),
          ("+972508375877", "Available", False, "Business", C["pri"]),
          ("+972504471122", "Taken right now", False, "WhatsApp", C["ok"])]
for i, (num, state, mine, wa, waCol) in enumerate(_cards):
    x = 32 + i * 250
    y = 204
    frame = C["warn"] if mine else "#1F2733"
    d.rect(f"rent-card-{i}", x, y, 222, 336, cls="", rx=26,
           style=f"fill:#FFFFFF;stroke:{frame};stroke-width:{4 if mine else 3}")
    d.raw(f'<rect x="{x+78}" y="{y+10}" width="66" height="13" rx="6.5" style="fill:#1F2733"/>')
    scr = C["warnL"] if mine else (C["okL"] if state == "Available" else "#F1F5F9")
    d.rect(f"rent-card-{i}-screen", x + 12, y + 32, 198, 292, cls="", rx=16,
           style=f"fill:{scr};stroke:none")
    d.raw(f'<circle id="rent-card-{i}-dot" cx="{x+32}" cy="{y+54}" r="5" '
          f'style="fill:{C["ok"] if state != "Taken right now" else C["bad"]}"/>')
    d.chip(f"rent-card-{i}-state", x + 118, y + 44, 84, state,
           C["warn"] if mine else (C["ok"] if state == "Available" else "#8896A7"),
           "#FFFFFF", 9)
    d.text(f"rent-card-{i}-number", x + 111, y + 86, num, 12.5, "t b mono", "middle")
    d.text(f"rent-card-{i}-model", x + 111, y + 104, "SM-A065F \u00B7 Android 16", 9,
           "t-mut", "middle")

    if mine:
        d.text(f"rent-card-{i}-timer", x + 111, y + 158, "01:23:45", 20, "t b mono",
               "middle", f"fill:{C['warn']}")
        d.text(f"rent-card-{i}-amount", x + 111, y + 182, "$6.98 so far", 11.5, "t b",
               "middle")
        d.chip(f"rent-card-{i}-rest", x + 52, y + 198, 118, "\U0001F56F  not charging",
               C["warn"], "#FFFFFF", 9)
    else:
        d.text(f"rent-card-{i}-icon", x + 111, y + 170,
               "\U0001F4BC" if wa == "Business" else "\U0001F4AC", 26, "", "middle")

    d.chip(f"rent-card-{i}-verified", x + 22, y + 238, 76, "Verified", C["ok"], "#FFFFFF", 9)
    d.chip(f"rent-card-{i}-wa", x + 106, y + 238, 88, wa, waCol, "#FFFFFF", 9)

    if mine:
        d.btn(f"rent-card-{i}-btn", x + 22, y + 272, 178, "Stop rental", "danger", 34)
    elif state == "Available":
        d.btn(f"rent-card-{i}-btn", x + 22, y + 272, 178, "Rent \u00B7 $5.00", "primary", 34)
    else:
        d.rect(f"rent-card-{i}-btn", x + 22, y + 272, 178, 34, cls="sub", rx=9)
        d.text(f"rent-card-{i}-btn-l", x + 111, y + 294, "\U0001F512  Rented", 10.5,
               "t-mut", "middle")

d.text("rent-paging", 510, 588, "\u2039 Previous    page 1 of 2    Next \u203A", 10,
       "t-mut", "middle")

d.note("rent-price-line", "What it costs, and that it runs until you stop", 500, 62,
       (489, 62, 478, 62))
d.note("rent-credit", "What is left to spend, and roughly how long that buys", 616, 52,
       (627, 52, 632, 52))
d.note("rent-prefix", "Find a number by how it starts", 28, 118, (39, 118, 28, 118))
d.note("rent-filter-1", "All \u00B7 Available \u00B7 Rented \u00B7 Mine, each with a count",
       760, 117, (749, 117, 662, 117))
d.note("rent-banner", "What the last rental came to", 1004, 166, (993, 166, 988, 166))
d.note("rent-card-0-timer", "Your rental: how long, and how much so far", 28, 362,
       (39, 362, 60, 362))
d.note("rent-card-0-rest", "\U0001F56F while Shabbat or Yom Tov is in \u2014 the meter is paused",
       28, 406, (39, 406, 72, 406))
d.note("rent-card-1-btn", "Rent \u2014 the hour price is on the button", 393, 556,
       (393, 545, 393, 512))
d.note("rent-card-2-state", "Somebody else has it", 1004, 250, (993, 250, 686, 250))
d.key("rent-card-0-btn", "Stop rental \u2014 on yours")
d.key("rent-card-1-wa", "WhatsApp or Business on an available handset")
d.key("rent-card-1-verified", "Whether the handset was ever verified")
d.key("rent-card-1-dot", "Green = handset online, red = unplugged")
d.key("rent-card-1-number", "An available number")
d.key("rent-card-0-amount", "What your rental has cost so far")
d.key("rent-credit-topup", "Add to the credit")
d.save()

d = Dia("screen-notifications", 620, 470, "The notifications panel", "14-settings", "/")
d.rect("nb-panel", 20, 16, 580, 438, rx=14)
d.text("nb-title", 44, 48, "Notifications", 14, "t b")
d.text("nb-count", 150, 48, "(1)", 14, "t b", style=f"fill:{C['pri']}")
d.btn("nb-mark-all", 330, 32, 130, "Mark all as read \u2713", "ghost", 26)
d.btn("nb-clear-all", 468, 32, 110, "\U0001F5D1 Clear all", "ghost", 26)
d.line(20, 70, 600, 70)

_items = [("system", "\U0001F4E2", C["sys"], C["sysL"], "Rental ended",
           "+972504477197 went back to the pool. Total: $0.25.", "rent", True, 78),
          ("success", "\u2705", C["ok"], C["okL"], "The phone is back",
           "972546252491 answered the health check again.", "canary", False, 188),
          ("error", "\U0001F534", C["bad"], C["badL"], "Health check failed",
           "972546252491 did not answer today's check.", "canary", False, 298)]
for i, (lvl, ic, col, bg, title, msg, src, unread, y) in enumerate(_items):
    if unread:
        d.rect(f"nb-{i}-row", 21, y, 578, 104, cls="", rx=0,
               style=f"fill:{C['sysL'] if lvl == 'system' else C['priL']};stroke:none")
    d.rect(f"nb-{i}-icon", 40, y + 14, 30, 30, cls="", rx=8, style=f"fill:{bg};stroke:none")
    d.text(f"nb-{i}-icon-g", 55, y + 34, ic, 13, "", "middle")
    d.text(f"nb-{i}-title", 82, y + 30, title, 12.5, "t b" if unread else "t")
    d.text(f"nb-{i}-time", 580, y + 30, "2 h ago", 9.5, "t-mut", "end")
    d.text(f"nb-{i}-msg", 82, y + 50, msg, 11, "t-mut")
    d.chip(f"nb-{i}-level", 82, y + 62, 56, lvl, col, bg, 9)
    _mailed = unread or lvl == "system"
    d.chip(f"nb-{i}-sent", 146, y + 62, 72,
           "\U0001F4E4 Sent" if _mailed else "\U0001F4ED Not sent",
           C["ok"] if _mailed else "#8896A7", C["okL"] if _mailed else "#F1F5F9", 9)
    if unread:
        d.chip(f"nb-{i}-new", 226, y + 62, 44, "New", C["pri"], C["priL"], 9)
    d.text(f"nb-{i}-source", 280 if unread else 226, y + 75, src, 9.5, "t-mut")
    d.text(f"nb-{i}-del", 584, y + 52, "\u2715", 11, "t-mut", "end")
    if i < 2:
        d.line(20, y + 104, 600, y + 104)

d.note("nb-count", "How many are unread", 300, 8, (300, 14, 152, 40))
d.note("nb-0-row", "Unread \u2014 tinted, and a click marks it read", 612, 104,
       (601, 104, 596, 104))
d.note("nb-0-level", "The level \u00B7 whether it was emailed \u00B7 unread \u00B7 who raised it",
       612, 150, (601, 150, 430, 150))
d.note("nb-1-icon", "\u2139\uFE0F info \u00B7 \u2705 success \u00B7 \u26A0\uFE0F warning \u00B7 \U0001F534 error \u00B7 \U0001F4E2 system",
       32, 462, (32, 452, 32, 222))
d.note("nb-clear-all", "Clear all \u2014 it asks first, and cannot be undone", 520, 8,
       (520, 14, 520, 30))
d.save()

d = Dia("screen-user-menu", 460, 330, "The account menu", "14-settings", "/")
d.rect("um-panel", 20, 56, 300, 258, rx=14)
d.raw(f'<circle id="um-avatar" cx="408" cy="32" r="20" fill="{C["pri"]}" fill-opacity="0.15"/>')
d.text("um-avatar-i", 408, 39, "S", 14, "t b", "middle", f"fill:{C['pri']}")

d.raw(f'<circle cx="60" cy="96" r="18" fill="{C["pri"]}" fill-opacity="0.15"/>')
d.text("um-head-i", 60, 102, "S", 13, "t b", "middle", f"fill:{C['pri']}")
d.text("um-name", 88, 92, "SALEMAN", 12.5, "t b")
d.text("um-email", 88, 110, "Michal@michal-solutions.com", 9.5, "t-mut")
d.line(20, 130, 320, 130)

for i, (ic, lab, eid) in enumerate([("\u2699\uFE0F", "Settings", "um-settings"),
                                    ("\U0001F512", "Privacy Policy", "um-privacy"),
                                    ("\u2753", "Help", "um-help")]):
    y = 142 + i * 40
    d.rect(eid, 32, y, 276, 34, cls="sub", rx=8)
    d.text(f"{eid}-icon", 50, y + 22, ic, 12)
    d.text(f"{eid}-label", 76, y + 22, lab, 11.5, "t")
d.line(20, 266, 320, 266)
d.rect("um-logout", 32, 274, 276, 32, cls="", rx=8, style=f"fill:{C['badL']};stroke:none")
d.text("um-logout-icon", 50, 295, "\u23CF", 12)
d.text("um-logout-label", 76, 295, "Logout", 11.5, "t b", style=f"fill:{C['bad']}")

d.note("um-avatar", "Your initial, at the end of the top bar", 300, 24, (311, 26, 384, 30))
d.note("um-name", "Who you are signed in as", 452, 100, (441, 100, 324, 100))
d.note("um-settings", "The same dialog as \u2699\uFE0F \u2014 seven tabs", 452, 158,
       (441, 158, 312, 158))
d.note("um-logout", "Signs you out on this device", 452, 290, (441, 290, 312, 290))
d.save()

d = Dia("screen-template-new", 700, 640, "The new template dialog", "08-templates", "/phones/<phone>/templates")
d.rect("tn-dialog", 20, 16, 660, 608, rx=14)
d.text("tn-title", 44, 48, "New template", 15, "t b")
d.text("tn-close", 658, 48, "\u00D7", 15, "t-mut", "end")
d.line(20, 68, 680, 68)

for i, (lab, val, x, w) in enumerate([("Name", "order_update", 44, 240),
                                      ("Language", "en", 300, 140),
                                      ("Category", "UTILITY", 456, 180)]):
    d.text(f"tn-f{i}-label", x, 94, lab, 9, "t-mut b")
    d.rect(f"tn-f{i}", x, 102, w, 30, cls="sub", rx=8)
    d.text(f"tn-f{i}-value", x + 14, 122, val, 11, "t")
    if i:
        d.text(f"tn-f{i}-caret", x + w - 16, 122, "\u25BE", 9, "t-mut")

d.rect("tn-header", 44, 148, 612, 56, cls="", rx=10,
       style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("tn-header-label", 62, 170, "HEADER", 11, "t b")
d.rect("tn-header-kind", 580, 158, 60, 22, cls="sub", rx=8)
d.text("tn-header-kind-v", 610, 173, "none \u25BE", 9.5, "t-mut", "middle")
d.text("tn-header-hint", 62, 192, "Optional \u2014 text, image, document or video. 60 characters.",
       9.5, "t-mut")

d.rect("tn-body", 44, 214, 612, 118, cls="", rx=10,
       style=f"fill:none;stroke:{C['pri']};stroke-width:1.5")
d.text("tn-body-label", 62, 238, "BODY *", 11, "t b")
d.rect("tn-add-param", 560, 226, 80, 22, cls="", rx=11,
       style=f"fill:{C['priL']};stroke:{C['pri']}")
d.text("tn-add-param-v", 600, 241, "+ {{n}}", 9.5, "t b", "middle", f"fill:{C['pri']}")
d.rect("tn-body-box", 62, 250, 578, 54, cls="sub", rx=8)
d.text("tn-body-text", 76, 272, "Hi {{1}}, your order {{2}} is on its way.", 11, "t")
d.text("tn-body-count", 640, 320, "41/1024", 9.5, "t-mut", "end")

d.rect("tn-footer", 44, 342, 612, 40, cls="", rx=10,
       style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("tn-footer-label", 62, 366, "FOOTER", 11, "t b")
d.text("tn-footer-hint", 130, 366, "Optional, 60 characters", 9.5, "t-mut")

d.text("tn-buttons-label", 44, 408, "Buttons", 9, "t-mut b")
d.rect("tn-buttons", 44, 416, 612, 36, cls="", rx=10,
       style="fill:none;stroke:#E4EAF4;stroke-width:1.5")
d.text("tn-buttons-hint", 62, 439, "Up to three. Quick reply, or a link.", 10, "t-mut")

d.text("tn-preview-label", 44, 478, "Preview", 9, "t-mut b")
d.rect("tn-preview", 44, 486, 300, 54, cls="", rx=10, style=f"fill:{C['waOut']};stroke:#00000014")
d.text("tn-preview-text", 60, 508, "Hi Dana, your order 4471 is", 10.5, "t")
d.text("tn-preview-text2", 60, 524, "on its way.", 10.5, "t")

d.text("tn-params-label", 364, 478, "Parameters", 9, "t-mut b")
d.rect("tn-params", 364, 486, 292, 54, cls="sub", rx=10)
d.text("tn-params-v", 382, 508, "HEADER: 0  \u00B7  BODY: 2", 10.5, "t")
d.text("tn-params-total", 382, 526, "Total: 2", 10.5, "t b")

d.rect("tn-issues", 44, 552, 612, 28, cls="", rx=8,
       style=f"fill:{C['warnL']};stroke:{C['warn']}66")
d.text("tn-issues-text", 62, 571, "\u26A0 2 issues to fix", 10.5, "t b",
       style=f"fill:{C['warn']}")

d.btn("tn-cancel", 476, 590, 76, "Cancel", "ghost", 28)
d.btn("tn-save", 562, 590, 94, "Save", "primary", 28)

d.note("tn-f0", "Name, language and category \u2014 all three go to Meta", 300, 8,
       (300, 14, 160, 98))
d.note("tn-add-param", "Adds the next {{n}} where the cursor is", 692, 237,
       (681, 237, 644, 237))
d.note("tn-body-count", "1,024 characters in the body; 60 in the header and footer",
       692, 320, (681, 320, 648, 320))
d.note("tn-preview", "What the message will look like, with your examples filled in",
       692, 462, (681, 462, 352, 480))
d.note("tn-issues", "Everything Meta would reject, counted before you send it", 692, 566,
       (681, 566, 660, 566))
d.save()

# ══════════════════════════════════════════════════ users ══
d = Dia("screen-members", 900, 396, "The Users tab", "27-team", "/phones/members")
d.tabs("mb-tab", 24, 16, ["My phones", "Scenarios", "Templates", "Users"], 3)
d.btn("mb-invite", 716, 58, 130, "+ Invite user", "primary", 32)
d.rect("mb-search", 24, 58, 280, 32, cls="sub", rx=8)
d.text("mb-search-ph", 40, 78, "Search by name or email", 11, "t-mut")
d.rect("mb-list", 24, 106, 822, 270, rx=10)
d.head("mb", 24, 106, 822, [("user", 44, "User"), ("role", 330, "Permission"), ("status", 480, "Status")])
for i, (nm, mail, role, st, fg, bg, acts) in enumerate([
        ("SALEMAN", "saleman@example.com", "Owner", "Active", C["ok"], C["okL"], []),
        ("Noa Levi", "noa@example.com", "Read & write", "Active", C["ok"], C["okL"], [("off", "Deactivate", "danger", 96)]),
        ("Dan Cohen", "dan@example.com", "Read only", "Inactive", "#868E96", "#F1F3F5", [("on", "Activate", "ghost", 96)]),
        ("new@example.com", "", "Read only", "Invited", C["pri"], C["priL"], [("resend", "Send again", "ghost", 92), ("cancel", "Cancel invitation", "ghost", 122)])]):
    ry = 136 + i * 60
    d.line(24, ry, 846, ry)
    if mail:
        d.raw(f'<circle id="mb-{i}-avatar" cx="58" cy="{ry+30}" r="15" fill="{C["pri"]}" fill-opacity="0.15"/>')
        d.text(f"mb-{i}-initial", 58, ry + 35, nm[0], 12, "t b", "middle", f"fill:{C['pri']}")
        d.text(f"mb-{i}-name", 84, ry + 27, nm, 12, "t b")
        d.text(f"mb-{i}-mail", 84, ry + 43, mail, 10, "t-mut")
    else:
        d.text(f"mb-{i}-name", 44, ry + 35, nm, 12, "t b")
    if i == 1:
        d.btn(f"mb-{i}-role", 326, ry + 16, 124, role + "  \u25be", "ghost", 28)
    else:
        d.chip(f"mb-{i}-role", 330, ry + 21, 84, role, "#FFFFFF" if i == 0 else C["pri"], "#1E3A8A" if i == 0 else C["priL"])
    d.chip(f"mb-{i}-status", 480, ry + 21, 62, st, fg, bg)
    x = 836
    for eid, lab, kind, w in reversed(acts):
        x -= w
        d.btn(f"mb-{i}-{eid}", x, ry + 16, w, lab, kind, 28)
        x -= 8
d.note("mb-tab-3", "The Users tab \u2014 owner only", 368, 31, (357, 31, 344, 31))
d.note("mb-invite", "+ Invite user \u2014 the link lasts 7 days", 876, 74, (865, 74, 850, 74))
d.note("mb-1-role", "A member's permission, changed here and in force at once", 300, 226, (311, 226, 322, 226))
d.note("mb-2-status", "Deactivated \u2014 still listed, nothing deleted", 568, 286, (557, 286, 546, 286))
d.note("mb-2-on", "Activate puts them back", 876, 286, (865, 286, 840, 286))
d.note("mb-3-status", "An invitation nobody has accepted yet", 568, 346, (557, 346, 546, 346))
d.note("mb-3-resend", "Send it again, or cancel it and the link dies", 582, 322, (593, 330, 608, 340))
d.key("mb-1-off", "Deactivate \u2014 the access stops at once, the user stays in the list")
d.save()

# ══════════════════════════════════════════════════ choose application ══
d = Dia("screen-app-picker", 520, 360, "Choose application", "27-team", "/")
d.rect("ap-card", 40, 20, 420, 320, rx=14)
d.text("ap-title", 64, 54, "Choose application", 15, "t b")
d.text("ap-count", 64, 72, "You belong to 2 applications", 10, "t-mut")
d.raw(f'<circle id="ap-me" cx="84" cy="104" r="18" fill="{C["pri"]}"/>')
d.text("ap-me-i", 84, 110, "N", 14, "t b", "middle", "fill:#FFFFFF")
d.text("ap-me-name", 114, 100, "Noa Levi", 12.5, "t b")
d.text("ap-me-mail", 114, 117, "noa@example.com", 10, "t-mut")
d.text("ap-logout", 436, 108, "Logout", 11, "t b", "end", f"fill:{C['pri']}")
d.line(64, 138, 436, 138)
for i, (nm, sub, role, fg, bg) in enumerate([
        ("Noa Workspace", "Your application", "Owner", "#FFFFFF", "#1E3A8A"),
        ("SALEMAN Workspace", "Owner: SALEMAN", "Read & write", C["pri"], C["priL"])]):
    ry = 154 + i * 76
    d.rect(f"ap-app-{i}", 64, ry, 372, 64, rx=12)
    d.rect(f"ap-app-{i}-pic", 78, ry + 14, 36, 36, cls="", rx=10, style=f"fill:{C['priL']}")
    d.text(f"ap-app-{i}-i", 96, ry + 38, nm[0], 15, "t b", "middle", f"fill:{C['pri']}")
    d.text(f"ap-app-{i}-name", 126, ry + 29, nm, 12.5, "t b")
    d.text(f"ap-app-{i}-sub", 126, ry + 46, sub, 10, "t-mut")
    d.chip(f"ap-app-{i}-role", 344, ry + 23, 80, role, fg, bg)
d.text("ap-tab", 250, 322, "The choice is kept for this browser tab", 10, "t-mut", "middle")
d.note("ap-count", "How many you belong to \u2014 with one, there is no question to ask", 488, 68, (477, 68, 220, 68))
d.note("ap-me", "The account itself, not an application", 22, 104, (33, 104, 63, 104))
d.note("ap-app-0", "Your own \u2014 you are always its Owner", 488, 186, (477, 186, 440, 186))
d.note("ap-app-1", "Somebody else's \u2014 the badge is what you may do in it", 488, 262, (477, 262, 440, 262))
d.note("ap-tab", "Per browser tab, so two tabs can be two applications", 488, 318, (477, 318, 410, 318))
d.save()

# ══════════════════════════════════════════════════ the assistant ══
d = Dia("screen-assistant", 980, 560, "The AI assistant beside the page", "28-ai-assistant", "/")
d.rect("as-bar", 20, 20, 560, 48, rx=0)
d.chip("as-nav-0", 40, 35, 66, "Phones", C["pri"], C["priL"], 10)
d.text("as-nav-1", 122, 48, "Schedules", 10.5, "t")
d.ai("ai-badge", 420, 28, 32)
d.raw('<circle cx="451" cy="30" r="4.5" fill="#22C55E"/>')
d.text("as-theme", 474, 48, "\u2600", 12, "t-mut")
d.text("as-lang", 498, 48, "\U0001F1FA\U0001F1F8 EN \u25BE", 10, "t")
d.rect("as-page", 20, 68, 560, 472, rx=0, cls="sub")
d.text("as-page-title", 44, 104, "My Phones", 15, "t b")
for i, nm in enumerate(["Sales", "Support"]):
    d.rect(f"as-phone-{i}", 44 + i * 262, 126, 248, 116, rx=12)
    d.text(f"as-phone-{i}-name", 62 + i * 262, 154, nm, 12.5, "t b")
    d.text(f"as-phone-{i}-num", 62 + i * 262, 172, "97250123456" + str(7 + i), 10.5, "t-mut")
    d.btn(f"as-phone-{i}-manage", 62 + i * 262, 194, 96, "Manage", "ghost", 28)
d.rect("ast-panel", 588, 20, 340, 520, rx=0)
d.rect("ast-edge", 584, 250, 5, 48, cls="", rx=3, style=f"fill:{C['pri']}")
d.text("ast-title", 606, 49, "AI assistant", 14, "t b")
d.btn("ast-dark", 842, 30, 32, "\U0001F319", "ghost", 30)
d.btn("ast-close", 882, 30, 32, "\u2715", "ghost", 30)
d.line(588, 70, 928, 70)
d.rect("ast-question", 606, 88, 216, 32, cls="", rx=10, style=f"fill:{C['priL']}")
d.text("ast-question-t", 620, 108, "How do I create a scenario?", 11.5, "t", style="fill:#1A2332")
d.rect("ast-answer", 600, 130, 316, 108, cls="", rx=8, style="fill:none")
for i, t in enumerate(["Go to Phones and open the Scenarios tab.", "1. Press + New and pick the phone.",
                       "2. Give it a name and choose the bot (agent).", "3. Press Design and build the steps."]):
    d.text(f"ast-answer-{i}", 606, 150 + i * 23, t, 11.5, "t")
d.rect("ast-action", 606, 248, 210, 32, cls="", rx=8, style=f"fill:none;stroke:{C['pri']};stroke-width:1.5")
d.text("ast-action-t", 711, 268, "Show where to create a scenario", 10.5, "t b", "middle", f"fill:{C['pri']}")
d.rect("ast-question-2", 606, 306, 206, 32, cls="", rx=10, style=f"fill:{C['priL']}")
d.text("ast-question-2-t", 620, 326, "Can I copy one to a phone?", 11.5, "t", style="fill:#1A2332")
d.raw('<g id="ast-thinking" transform="translate(606 354)" fill="none" stroke="#8593A5" stroke-width="1.8" stroke-linejoin="round">'
      '<path d="M8 2 15 14H1Z"/><circle cx="28" cy="8" r="6.3"/><rect x="42" y="2" width="12" height="12" rx="1.5"/></g>')
d.line(588, 446, 928, 446)
d.rect("ast-page-only", 606, 460, 13, 13, rx=3)
d.text("ast-page-only-t", 626, 471, "Search this page only", 10.5, "t-mut")
d.text("ast-new", 910, 471, "New chat", 10.5, "t-mut", "end", "text-decoration:underline")
d.rect("ast-input", 606, 486, 234, 36, cls="sub", rx=9)
d.text("ast-input-ph", 620, 508, "Ask about the system\u2026", 11, "t-mut")
d.btn("ast-send", 850, 486, 62, "Send", "primary", 36)
d.note("ai-badge", "The AI button \u2014 opens and closes the assistant", 436, 92, (436, 81, 436, 62))
d.note("ast-edge", "Drag it to make the assistant wider or narrower", 556, 274, (567, 274, 582, 274))
d.note("ast-dark", "Light or dark, for the assistant only", 858, 86, (858, 75, 858, 62))
d.note("ast-close", "Close \u2014 the conversation is kept", 954, 45, (943, 45, 916, 45))
d.note("ast-answer", "The answer, written as it is generated", 954, 180, (943, 180, 880, 180))
d.note("ast-action", "Show where \u2014 opens the screen and marks the button", 954, 264, (943, 264, 820, 264))
d.note("ast-page-only", "Search this page only", 760, 467, (749, 467, 734, 467))
d.note("ast-new", "New chat \u2014 clears the conversation", 954, 467, (943, 467, 914, 467))
d.save()

# ══════════════════════════════════════════════════ the assistant in the designer ══
d = Dia("screen-assistant-designer", 1000, 600, "The assistant beside the designer", "28-ai-assistant",
        "/phones/scenarios/<phone>/<scenario>/design")
d.rect("ad-ribbon", 20, 20, 580, 52, rx=0)
for i, lab in enumerate(["Undo", "Redo", "Export", "Import", "Navigate"]):
    d.chip(f"ad-r-{i}", 34 + i * 62, 37, 56, lab, "#8896A7", "#F1F5F9", 9.5)
d.ai("rb-ai", 352, 30, 32)
d.chip("ad-save", 398, 37, 56, "Save", C["pri"], C["priL"], 9.5)
d.chip("ad-publish", 460, 37, 60, "Publish", C["ok"], C["okL"], 9.5)
d.rect("ad-canvas", 20, 72, 580, 508, rx=0, cls="sub")
d.chip("ad-start", 262, 92, 96, "\u25CF Start", "#2B8A3E", "#EBFBEE", 11)
for i, (side, txt, col, new) in enumerate([("EXPECT \u00B7 Text", "Hello, how can I help?", C["pri"], 0), ("SEND \u00B7 Text", "I want to book a table", C["warn"], 0)]):
    y = 134 + i * 104
    d.text(f"ad-arrow-{i}", 310, y - 6, "\u2193", 13, "t-mut", "middle")
    d.rect(f"ad-step-{i}", 150, y, 320, 76, rx=10, style=f"stroke:{C['pri']};stroke-width:2.5" if new else None)
    d.text(f"ad-step-{i}-side", 168, y + 26, side, 10, "t b", style=f"fill:{col}")
    d.text(f"ad-step-{i}-t", 168, y + 50, txt, 12.5, "t b")
d.rect("ast-panel", 608, 20, 340, 560, rx=0)
d.text("ast-title", 626, 44, "AI assistant", 14, "t b")
d.text("ast-scenario", 626, 62, "\U0001F9E9 Book a table", 10.5, "t b", style=f"fill:{C['pri']}")
d.line(608, 74, 948, 74)
d.rect("ast-editor-card", 608, 74, 340, 96, cls="sub", rx=0)
d.text("ast-editor-title", 626, 98, "In the editor now: 2 steps", 11.5, "t b")
d.chip("ast-steps", 826, 85, 48, "Steps", C["pri"], C["priL"], 9.5)
d.text("ast-json", 902, 98, "JSON", 10, "t-mut b", "middle")
for i, (a_, b_, col) in enumerate([("Text", "Hello, how can I help?", C["pri"]), ("Input", "I want to book a table", C["warn"])]):
    d.text(f"ast-st-{i}-n", 626, 124 + i * 22, str(i + 1), 10, "t-mut")
    d.text(f"ast-st-{i}-a", 642, 124 + i * 22, a_, 10.5, "t b", style=f"fill:{col}")
    d.text(f"ast-st-{i}-b", 716, 124 + i * 22, b_, 10.5, "t-mut")
d.rect("ast-ans-1", 626, 190, 124, 28, cls="", rx=10, style=f"fill:{C['priL']}")
d.text("ast-ans-1-t", 638, 208, "Which branch?", 11, "t", style="fill:#1A2332")
d.rect("ast-ans-2", 758, 190, 62, 28, cls="", rx=10, style=f"fill:{C['priL']}")
d.text("ast-ans-2-t", 770, 208, "Haifa", 11, "t", style="fill:#1A2332")
d.text("ast-q", 626, 250, "What does the bot send now?", 12, "t")
d.rect("ast-options", 620, 260, 316, 116, cls="", rx=8, style="fill:none")
ox, oy = 626, 266
for i, (lab, w) in enumerate([("Text", 54), ("Menu", 58), ("Buttons", 70), ("A code by SMS", 106), ("A code by mail", 106), ("A transfer to an agent", 148), ("Done", 56)]):
    if ox + w > 934: ox, oy = 626, oy + 36
    d.rect(f"ast-opt-{i}", ox, oy, w, 28, cls="", rx=8, style=f"fill:none;stroke:{C['pri']};stroke-width:1.4")
    d.text(f"ast-opt-{i}-t", ox + w / 2, oy + 18, lab, 10.5, "t b", "middle", f"fill:{C['pri']}")
    ox += w + 8
d.line(608, 450, 948, 450)
d.rect("ast-update", 626, 464, 148, 34, cls="", rx=8, style=f"fill:{C['ok']}")
d.text("ast-update-t", 700, 485, "Update scenario +2", 11, "t b", "middle", "fill:#FFFFFF")
d.btn("ast-export", 784, 464, 146, "Export to JSON", "ghost", 34)
d.text("ast-leave", 626, 518, "Leave the scenario wizard", 10, "t-mut", "start", "text-decoration:underline")
d.rect("ast-input", 626, 530, 234, 34, cls="sub", rx=9)
d.text("ast-input-ph", 640, 551, "Pick one of the buttons above", 10.5, "t-mut")
d.btn("ast-send", 868, 530, 62, "Send", "off", 34)
d.note("rb-ai", "AI \u2014 opens and closes the assistant", 368, 92, (368, 81, 368, 64))
d.note("ast-editor-card", "The scenario as it is on the canvas now, saved or not", 974, 122, (963, 122, 950, 122))
d.note("ast-options", "The question, with its possible answers as buttons", 974, 316, (963, 316, 938, 316))
d.note("ast-update", "Update scenario \u2014 puts the finished steps on the canvas", 700, 430, (700, 441, 700, 462))
d.note("ast-export", "Export to JSON \u2014 the scenario as a file", 974, 481, (963, 481, 932, 481))
d.save()

# Hand-drawn screens: the .svg in this folder is the artifact and is never
# rewritten from here. Their callouts are still declared, so _build_index.py
# can go on checking the numbered table under the image in the chapter.
MANUAL = json.loads((OUT / "_manual.json").read_text(encoding="utf-8")) \
         if (OUT / "_manual.json").exists() else {}
for name, m in MANUAL.items():
    INDEX[name] = {"title": m["title"], "chapter": m["chapter"], "url": m["url"],
                   "elements": m["elements"], "callouts": m.get("callouts", {})}

(OUT / "index.json").write_text(json.dumps(
    {"generated_from": "src/screens + src/components (ui repo)",
     "note": "Element ids match the id attributes in the matching .svg file.",
     "screens": dict(sorted(INDEX.items()))}, ensure_ascii=False, indent=2), encoding="utf-8")
print("index.json:", len(INDEX), "screens",
      sum(len(v["elements"]) for v in INDEX.values()), "elements")
