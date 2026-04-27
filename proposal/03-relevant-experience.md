# Relevant Experience

**RFP #MC-2026-0417 — Meridian Components**

---

We have selected three engagements most relevant to Meridian's situation: inherited codebase remediation, operational dashboard development, and test coverage establishment. References are available upon request.

---

## Engagement 1 — Warehouse Operations Dashboard, Mid-Market Logistics Firm

**Context:** A regional logistics operator came to us with a dashboard built by an offshore team that had been dissolved. The system was functional but had known defects in its reporting module and no test coverage. Their IT team had frozen all changes pending a vendor review.

**What we did:**
- Conducted a full defect audit of the reporting module; found 11 issues (client had logged 6)
- Remediated all defects over a two-week sprint; delivered a defect log with before/after evidence for each
- Established Playwright end-to-end test coverage for five critical flows
- Produced architecture documentation that their IT team used to onboard a new internal developer six months later

**Outcome:** IT unfroze the system within three weeks of engagement start. The client has since extended the dashboard with two new modules using the test suite and documentation we delivered as a foundation.

**Why it's relevant:** Direct parallel to Meridian's situation — inherited system, frozen by IT, Reports defects, no tests.

---

## Engagement 2 — Inventory Restocking Automation, Industrial Parts Distributor

**Context:** A distributor of electronic components (sensors, controllers, power supplies) needed to replace a manual restocking process. Buyers were making purchase decisions from spreadsheets cross-referenced against an ERP export. The ask: turn that into a dashboard feature.

**What we did:**
- Designed and built a restocking recommendation engine using existing inventory and demand forecast data
- Integrated a budget ceiling input so buyers could see ranked recommendations within a given spend limit
- Built the feature into an existing Vue application without disrupting the surrounding codebase
- Worked directly with the operations lead to validate recommendation logic before shipping

**Outcome:** First week in production, the operations team identified three SKUs they had been systematically over-ordering. Estimated annual savings: $40K in excess inventory. The feature has been in daily use for 18 months.

**Why it's relevant:** Nearly identical to R2 — same stack (Vue), same data inputs (inventory + demand), same UX pattern (budget ceiling + ranked recommendations), same user profile (operations staff, not developers).

---

## Engagement 3 — Dashboard Internationalization, APAC Manufacturing Client

**Context:** A manufacturer with facilities in Japan and South Korea had a web-based production dashboard built entirely in English. Japanese-speaking floor staff were working around it rather than through it, creating data quality issues.

**What we did:**
- Audited all user-visible strings across 8 views and 3 modal dialogs
- Extended the existing i18n framework to full coverage (no strings hardcoded in templates)
- Added Japanese locale file; worked with client's bilingual staff to validate translations
- Delivered a language-switcher component and documented the process for adding future locales

**Outcome:** Adoption by Japanese-speaking staff increased measurably within two weeks of rollout. The client subsequently used the same pattern to add Korean.

**Why it's relevant:** Directly maps to D2 (i18n for Tokyo warehouse staff) and informs our approach to the i18n gaps in R1.

---

## A Note on Handoff Quality

Across all three engagements above, the outgoing vendor's documentation was thin. This is common — teams under pressure to close out a contract rarely have time to document well. We treat this as a baseline assumption, not a complaint about the previous vendor.

What we have learned from these situations: the most valuable thing a new vendor can do in the first two weeks is produce documentation that is accurate to what actually exists — not to what should exist. That is why R4 (architecture documentation) is sequenced first in our delivery plan, and why it is scoped as a substantive deliverable rather than a slide deck.
