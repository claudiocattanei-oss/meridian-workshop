from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

# Color palette
DARK_BG    = RGBColor(0x0f, 0x17, 0x2a)
MID_BG     = RGBColor(0x1e, 0x29, 0x3b)
ACCENT     = RGBColor(0x38, 0xbd, 0xf8)
WHITE      = RGBColor(0xf1, 0xf5, 0xf9)
MUTED      = RGBColor(0x94, 0xa3, 0xb8)
BORDER     = RGBColor(0x33, 0x41, 0x55)
BLUE_TAG   = RGBColor(0x1d, 0x4e, 0xd8)
GREEN_TAG  = RGBColor(0x06, 0x5f, 0x46)

W = Inches(13.33)
H = Inches(7.5)

prs = Presentation()
prs.slide_width  = W
prs.slide_height = H

blank_layout = prs.slide_layouts[6]  # completely blank


def add_slide():
    return prs.slides.add_slide(blank_layout)


def bg(slide, color=DARK_BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def box(slide, left, top, width, height, bg_color=None, border_color=None):
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.line.fill.background()
    if bg_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
    else:
        shape.fill.background()
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(0.75)
    else:
        shape.line.fill.background()
    return shape


def txt(slide, text, left, top, width, height,
        size=18, bold=False, color=WHITE, align=PP_ALIGN.LEFT, wrap=True):
    txb = slide.shapes.add_textbox(left, top, width, height)
    tf  = txb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return txb


def accent_bar(slide, top=Inches(0.55)):
    box(slide, Inches(0.6), top, Inches(0.35), Pt(3), bg_color=ACCENT)


def slide_label(slide, text):
    txt(slide, text.upper(), Inches(0.6), Inches(0.2), Inches(12), Inches(0.3),
        size=9, color=RGBColor(0x47, 0x55, 0x69), bold=False)
    # divider line
    box(slide, Inches(0.6), Inches(0.55), Inches(12.1), Pt(0.5), bg_color=RGBColor(0x1e, 0x29, 0x3b))


def eyebrow(slide, text, top=Inches(1.2)):
    txt(slide, text.upper(), Inches(0.75), top, Inches(10), Inches(0.35),
        size=10, bold=True, color=ACCENT)


def heading(slide, text, top=Inches(1.6), size=40):
    txt(slide, text, Inches(0.75), top, Inches(11.8), Inches(1.6),
        size=size, bold=True, color=WHITE)


def divider(slide, top=Inches(3.15)):
    box(slide, Inches(0.75), top, Inches(0.5), Pt(3), bg_color=ACCENT)


def card(slide, left, top, width, height, title, body, tag=None, tag_color=BLUE_TAG):
    box(slide, left, top, width, height, bg_color=MID_BG, border_color=BORDER)
    y = top + Inches(0.2)
    if tag:
        txt(slide, tag, left + Inches(0.2), y, width - Inches(0.4), Inches(0.28),
            size=9, bold=True, color=ACCENT)
        y += Inches(0.32)
    txt(slide, title, left + Inches(0.2), y, width - Inches(0.4), Inches(0.4),
        size=13, bold=True, color=ACCENT)
    txt(slide, body, left + Inches(0.2), y + Inches(0.42), width - Inches(0.4),
        height - Inches(0.75 + (0.32 if tag else 0)),
        size=11, color=MUTED, wrap=True)


def bullet_list(slide, items, left, top, width):
    for item in items:
        txt(slide, "→  " + item, left, top, width, Inches(0.45),
            size=13, color=RGBColor(0xcb, 0xd5, 0xe1))
        top += Inches(0.48)


# ── Slide 1: Title ──────────────────────────────────────────────────────────
s = add_slide(); bg(s)
box(s, 0, 0, W, H, bg_color=DARK_BG)
# gradient strip
box(s, 0, Inches(5.8), W, Inches(1.7), bg_color=MID_BG)

eyebrow(s, "Capabilities Presentation", top=Inches(1.5))
heading(s, "Stabilize. Extend.\nHand off right.", top=Inches(2.0), size=44)
divider(s, top=Inches(4.05))
txt(s, "Response to RFP #MC-2026-0417 — Inventory Dashboard Modernization",
    Inches(0.75), Inches(4.25), Inches(10), Inches(0.5), size=16, color=MUTED)
txt(s, "Client: Meridian Components, Inc.   |   Response due: May 8, 2026   |   Submitted by: [Your Firm]",
    Inches(0.75), Inches(6.8), Inches(12), Inches(0.4), size=11, color=RGBColor(0x47, 0x55, 0x69))

# ── Slide 2: Situation ───────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 2 — Understanding your situation")
heading(s, "You have a working system.\nYou need confidence in it.", top=Inches(0.8), size=30)
divider(s, top=Inches(2.25))

cw = Inches(3.9); ch = Inches(3.2); ct = Inches(2.6)
card(s, Inches(0.6),  ct, cw, ch, "Reports are broken",
     "At least 8 known defects — filters not wired, i18n gaps, inconsistent data — left unresolved at the previous vendor's contract end.")
card(s, Inches(4.72), ct, cw, ch, "IT has blocked changes",
     "No automated test coverage means your IT team cannot safely approve any modifications. Everything is frozen.")
card(s, Inches(8.83), ct, cw, ch, "Operations needs more",
     "Restocking decisions are still manual. Tokyo staff work in English-only views. The dashboard isn't serving the full team.")

# ── Slide 3: Assessment ──────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 3 — Our assessment")
heading(s, "The foundation is sound.\nThe finish line is close.", top=Inches(0.8), size=30)
divider(s, top=Inches(2.25))

txt(s, "We reviewed the codebase and the previous vendor's handoff notes. The Vue/Python stack is well-chosen. The data model is solid. The core views work.\n\nWhat was left unfinished is fixable — without a rewrite, and without a long runway before your team sees results.",
    Inches(0.6), Inches(2.55), Inches(6.2), Inches(3.5), size=14, color=RGBColor(0xcb, 0xd5, 0xe1), wrap=True)

bullet_list(s, [
    "No architectural rework required",
    "Reports remediation is scoped and bounded",
    "Restocking feature fits the existing data model",
    "Test coverage can be layered on the current stack",
], Inches(7.3), Inches(2.6), Inches(5.5))

# ── Slide 4: Approach overview ───────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 4 — Our approach")
heading(s, "Four required deliverables. Three phases.", top=Inches(0.8), size=30)
divider(s, top=Inches(2.1))

cw = Inches(2.9); ch = Inches(3.6); ct = Inches(2.4)
card(s, Inches(0.6),  ct, cw, ch, "Reports Remediation",
     "Audit and fix all defects. Filters, i18n, data consistency.", tag="R1 — Required")
card(s, Inches(3.65), ct, cw, ch, "Restocking View",
     "New module: stock + demand + budget ceiling → purchase recommendations.", tag="R2 — Required")
card(s, Inches(6.7),  ct, cw, ch, "Browser Test Suite",
     "End-to-end coverage of critical flows. IT's green light for future changes.", tag="R3 — Required")
card(s, Inches(9.75), ct, cw, ch, "Architecture Docs",
     "Current-state overview for your IT team. Diagrams, data flow, component map.", tag="R4 — Required")

# ── Slide 5: R1 ──────────────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 5 — Requirement R1")
txt(s, "R1 — REPORTS REMEDIATION", Inches(0.75), Inches(0.75), Inches(6), Inches(0.35),
    size=10, bold=True, color=ACCENT)
heading(s, "Fix what was left behind.", top=Inches(1.1), size=32)
divider(s, top=Inches(2.3))

bullet_list(s, [
    "Full audit of the Reports module against all known defects",
    "Wire up all four filters to the Reports API",
    "Close i18n gaps — all user-visible strings translated",
    "Align data patterns with the rest of the application",
    "Resolve console errors and API inconsistencies",
], Inches(0.6), Inches(2.6), Inches(6.0))

card(s, Inches(7.1), Inches(2.5), Inches(5.6), Inches(3.6), "How we'll work",
     "We begin with a structured defect audit — not just the eight logged issues, but a full pass. We fix, test, and document each item. You get a defect log with before/after for every issue resolved.")

# ── Slide 6: R2 ──────────────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 6 — Requirement R2")
txt(s, "R2 — RESTOCKING RECOMMENDATIONS", Inches(0.75), Inches(0.75), Inches(6), Inches(0.35),
    size=10, bold=True, color=ACCENT)
heading(s, "Turn data into decisions.", top=Inches(1.1), size=32)
divider(s, top=Inches(2.3))

bullet_list(s, [
    "New Restocking view alongside Inventory, Orders, Spending",
    "Inputs: current stock + demand forecasts + budget ceiling",
    "Output: ranked purchase order recommendations",
    "Filterable by warehouse and category",
    "Designed for operations staff, not developers",
], Inches(0.6), Inches(2.6), Inches(6.0))

card(s, Inches(7.1), Inches(2.5), Inches(5.6), Inches(3.6), "Design principle",
     "This feature is for R. Tanaka's team. The UI will follow the same patterns as the rest of the dashboard — no training required. Budget ceiling is operator-entered per session, staying flexible without admin configuration.")

# ── Slide 7: R3 ──────────────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 7 — Requirement R3")
txt(s, "R3 — AUTOMATED BROWSER TESTING", Inches(0.75), Inches(0.75), Inches(6), Inches(0.35),
    size=10, bold=True, color=ACCENT)
heading(s, "Give IT the green light.", top=Inches(1.1), size=32)
divider(s, top=Inches(2.3))

bullet_list(s, [
    "End-to-end browser tests for all critical user flows",
    "Coverage: inventory with filters, orders, Reports, Restocking",
    "Tests run against the live application — not mocks",
    "CI-ready: documented so your team can run and extend",
    "Outcome: repeatable signal before any future change ships",
], Inches(0.6), Inches(2.6), Inches(6.0))

card(s, Inches(7.1), Inches(2.5), Inches(5.6), Inches(3.6), "Why this unblocks everything",
     "R3 is listed as one of four required items, but it is effectively the prerequisite for everything else. Without test coverage your IT team cannot approve changes. We treat R3 as the foundation, not an afterthought.")

# ── Slide 8: R4 ──────────────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 8 — Requirement R4")
txt(s, "R4 — ARCHITECTURE DOCUMENTATION", Inches(0.75), Inches(0.75), Inches(6), Inches(0.35),
    size=10, bold=True, color=ACCENT)
heading(s, "Docs your IT team will actually use.", top=Inches(1.1), size=32)
divider(s, top=Inches(2.3))

bullet_list(s, [
    "Current-state architecture: stack, ports, data flow",
    "Component map: views, API client, endpoints, data files",
    "Deployment and operational notes",
    "Written for your IT team — not for us",
    "Delivered as a visual document alongside the codebase",
], Inches(0.6), Inches(2.6), Inches(6.0))

card(s, Inches(7.1), Inches(2.5), Inches(5.6), Inches(3.6), "What the previous vendor left",
     "The handoff notes we received are thin — stack, ports, a file map, and a short list of known issues. We will produce documentation suitable for a new engineer to onboard without vendor support.")

# ── Slide 9: Desired D1-D3 ───────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 9 — Desired items D1–D3")
heading(s, "Beyond the required scope.", top=Inches(0.8), size=30)
divider(s, top=Inches(2.05))

cw = Inches(3.9); ch = Inches(3.0); ct = Inches(2.35)
card(s, Inches(0.6),  ct, cw, ch, "UI Modernization",
     "Visual refresh aligned to the existing design token system. Consistent component patterns across all views. No rebrand required.", tag="D1 — Desired")
card(s, Inches(4.72), ct, cw, ch, "Full i18n",
     "Extend internationalization to all remaining modules. Tokyo warehouse staff currently work in English-only views — this closes that gap.", tag="D2 — Desired")
card(s, Inches(8.83), ct, cw, ch, "Dark Mode",
     "Operator-selectable theme for low-light warehouse floor environments. Preference persisted per user.", tag="D3 — Desired")

txt(s, "D1–D3 are scoped separately. We recommend confirming R1–R4 delivery first, then deciding on desired items based on remaining budget and timeline.",
    Inches(0.6), Inches(5.6), Inches(12.1), Inches(0.5), size=12, color=MUTED)

# ── Slide 10: Timeline ───────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 10 — Phased delivery")
heading(s, "Six weeks. Three milestones.", top=Inches(0.8), size=30)
divider(s, top=Inches(2.05))

phases = [
    ("Weeks 1–2", "Phase 1 — Stabilize",
     "Architecture review, defect audit, Reports remediation (R1), architecture documentation (R4).\nDeliverable: working Reports module + architecture doc."),
    ("Weeks 3–4", "Phase 2 — Extend",
     "Restocking view design and build (R2).\nDeliverable: live Restocking module in staging for operations team review."),
    ("Weeks 5–6", "Phase 3 — Ship",
     "Automated browser test suite (R3), UAT support, final documentation, handoff.\nDeliverable: all R1–R4 complete, IT sign-off."),
]

top = Inches(2.4)
for date, title, body in phases:
    txt(s, date, Inches(0.6), top, Inches(1.5), Inches(0.4), size=12, color=MUTED)
    txt(s, title, Inches(2.3), top, Inches(10.5), Inches(0.4), size=14, bold=True, color=ACCENT)
    txt(s, body, Inches(2.3), top + Inches(0.42), Inches(10.5), Inches(0.7),
        size=12, color=RGBColor(0xcb, 0xd5, 0xe1), wrap=True)
    # connector dot
    box(s, Inches(2.0), top + Inches(0.1), Inches(0.12), Inches(0.12), bg_color=ACCENT)
    top += Inches(1.55)

# ── Slide 11: Why us ─────────────────────────────────────────────────────────
s = add_slide(); bg(s)
slide_label(s, "Slide 11 — Why us")
heading(s, "We finish what we start.", top=Inches(0.8), size=32)
divider(s, top=Inches(2.05))

cw = Inches(3.9); ch = Inches(3.2); ct = Inches(2.4)
card(s, Inches(0.6),  ct, cw, ch, "We read the code first",
     "Before writing this proposal, we reviewed the codebase and the previous vendor's handoff. Our scope is grounded in what actually exists — not assumptions.")
card(s, Inches(4.72), ct, cw, ch, "Fixed-fee commitment",
     "R1–R4 on a fixed fee with milestone-based payments. Timeline confidence matters more than the lowest number — we price for what we'll actually deliver.")
card(s, Inches(8.83), ct, cw, ch, "Handoff is part of the work",
     "We don't consider an engagement done until your IT team can own what we built. Documentation, tests, and a walkthrough are included — not optional extras.")

# ── Slide 12: Next steps ─────────────────────────────────────────────────────
s = add_slide(); bg(s)
box(s, 0, Inches(5.5), W, Inches(2.0), bg_color=MID_BG)

eyebrow(s, "Next steps", top=Inches(1.4))
heading(s, "Let's get Meridian\nunblocked.", top=Inches(1.8), size=40)
divider(s, top=Inches(3.8))

bullet_list(s, [
    "Submit clarifying questions to procurement by April 28",
    "Shortlist presentation available upon request",
    "Ready to start Phase 1 within one week of contract execution",
], Inches(0.75), Inches(4.1), Inches(11.0))

txt(s, "Contact: [Your name]   |   Email: [your@firm.example]   |   RFP ref: MC-2026-0417",
    Inches(0.75), Inches(6.9), Inches(12), Inches(0.4), size=11, color=RGBColor(0x47, 0x55, 0x69))

# ── Save ─────────────────────────────────────────────────────────────────────
out = "proposal/capabilities-deck.pptx"
prs.save(out)
print(f"Saved: {out}  ({len(prs.slides)} slides)")
