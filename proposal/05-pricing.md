# Pricing

**RFP #MC-2026-0417 — Meridian Components**

---

## Pricing Structure

We propose a **fixed-fee engagement** for the required scope (R1–R4), with milestone-based payment tied to deliverable acceptance. This gives Meridian cost certainty and aligns our incentives with delivery quality.

---

## Required Scope — Fixed Fee

| Phase | Deliverables | Fee |
|---|---|---|
| Phase 1 — Stabilize | R4: Architecture documentation; R1: Reports remediation + defect log | $18,000 |
| Phase 2 — Extend | R2: Restocking view (backend + frontend) | $22,000 |
| Phase 3 — Ship | R3: Automated browser test suite + documentation; UAT support; handoff | $15,000 |
| **Total — R1–R4** | | **$55,000** |

**Payment schedule:**
- 25% on contract execution ($13,750)
- 25% on Milestone 1 acceptance ($13,750)
- 25% on Milestone 2 acceptance ($13,750)
- 25% on Milestone 3 acceptance / engagement close ($13,750)

---

## Desired Scope — T&M with Not-to-Exceed

D1–D3 are priced separately on a time-and-materials basis with a not-to-exceed cap. These are available as an optional Phase 4 following R1–R4 completion.

| Item | Estimated Effort | Rate | Not-to-Exceed |
|---|---|---|---|
| D1 — UI modernization | 20–30 hrs | $175/hr | $5,250 |
| D2 — i18n extension | 15–20 hrs | $175/hr | $3,500 |
| D3 — Dark mode | 10–15 hrs | $175/hr | $2,625 |
| **All three (D1–D3)** | 45–65 hrs | $175/hr | **$11,375** |

Items can be selected individually or bundled. If all three are selected together, we offer a bundled not-to-exceed of **$10,500** (saving $875 vs. individual caps).

---

## Assumptions & Exclusions

**Included in fixed fee:**
- All work described in the Technical Approach (§02) for R1–R4
- One round of stakeholder feedback per milestone
- Architecture documentation, defect log, and test suite documentation
- Handoff walkthrough session with Meridian IT

**Not included:**
- Infrastructure changes (hosting, deployment pipeline, CI/CD setup)
- Database migration (current JSON file data layer is retained)
- Training beyond the handoff walkthrough
- Work on D1–D3 unless separately authorized
- Changes to scope identified after Week 1 defect audit that fall outside normal remediation (will be flagged and scoped separately if found)

**Expenses:** Not anticipated. If travel to Meridian's San Francisco office is requested for kickoff or handoff, travel costs will be billed at actuals with prior approval.

---

## Why Fixed Fee

We reviewed the codebase before writing this proposal. Our scope is grounded in what we found — not in assumptions. Fixed-fee pricing is appropriate here because the work is bounded, the stack is familiar, and we have done comparable engagements. We are not using fixed fee as a risk-transfer mechanism; we are using it because we are confident in our estimate.

If the defect audit in Week 1 surfaces issues materially outside the anticipated scope, we will flag them immediately, provide a change-order estimate, and let Meridian decide how to proceed. We will not proceed with out-of-scope work without written authorization.
