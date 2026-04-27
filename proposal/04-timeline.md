# Timeline

**RFP #MC-2026-0417 — Meridian Components**

---

## Overview

We propose a six-week delivery plan across three phases. Each phase ends with a milestone deliverable that Meridian can review before the next phase begins. All dates below assume contract execution by May 16, 2026.

| Phase | Weeks | Focus | Milestone |
|---|---|---|---|
| 1 — Stabilize | 1–2 | R4 + R1 | Architecture doc delivered; Reports module remediated |
| 2 — Extend | 3–4 | R2 | Restocking view live in staging for operations review |
| 3 — Ship | 5–6 | R3 + handoff | Full test suite passing; IT sign-off; engagement closed |

---

## Phase 1 — Stabilize (Weeks 1–2)
**Target completion: May 30, 2026**

**Week 1**
- Kickoff call with Meridian stakeholders (J. Okafor, R. Tanaka, IT lead)
- Full defect audit of the Reports module
- Architecture review of inherited codebase
- Draft architecture documentation (R4)

**Week 2**
- Reports module remediation — all defects identified in audit (R1)
- Deliver defect log with before/after evidence for each fix
- Finalize and deliver architecture documentation (R4)
- Milestone review call

**Milestone 1 deliverables:**
- Working Reports module with all filters wired and i18n gaps closed
- Architecture document suitable for IT handoff

---

## Phase 2 — Extend (Weeks 3–4)
**Target completion: June 13, 2026**

**Week 3**
- Restocking recommendation engine design — align logic with R. Tanaka's team
- Backend: `/api/restocking` endpoint with budget ceiling parameter
- Frontend: initial Restocking view scaffold

**Week 4**
- Restocking view — complete UI with filters, ranked table, budget input
- Staging review with operations team
- Incorporate feedback; finalize feature

**Milestone 2 deliverables:**
- Live Restocking view in staging
- Operations team sign-off on recommendation logic

---

## Phase 3 — Ship (Weeks 5–6)
**Target completion: June 27, 2026**

**Week 5**
- Playwright browser test suite — all five critical flows (R3)
- Tests passing against delivered application
- Test documentation and run instructions

**Week 6**
- User acceptance testing support
- Final documentation updates
- Handoff walkthrough with Meridian IT
- Engagement close

**Milestone 3 deliverables:**
- Full test suite passing (R3)
- All R1–R4 complete
- IT team signed off

---

## Desired Items (D1–D3)

D1 (UI modernization), D2 (i18n extension), and D3 (dark mode) are not included in the six-week plan above. If Meridian wishes to pursue any of these, we propose scoping them as a Phase 4 following IT sign-off on R1–R4. Estimated additional duration: 2–3 weeks depending on scope selected.

---

## Schedule Risks & Mitigations

| Risk | Likelihood | Mitigation |
|---|---|---|
| Defect audit reveals more than 8 issues | Medium | Audit is scheduled in Week 1; additional issues are fixed in Week 2 buffer |
| Restocking logic requires iteration with operations team | Medium | Staging review is built into Week 4; one round of feedback is in scope |
| IT sign-off delayed | Low | IT engagement begins in Week 1 (architecture review); no surprises at handoff |
| Contract execution delayed past May 16 | Low | Timeline shifts by the same number of days; phases are relative |
