# Technical Approach

**RFP #MC-2026-0417 — Meridian Components**

---

## Onboarding & Architecture Review

Before writing a line of code, we will conduct a structured review of the inherited codebase. We have already reviewed the previous vendor's handoff notes and the source code as part of preparing this proposal. Our assessment: the Vue 3 / FastAPI stack is sound, the data model is coherent, and the issues are contained — no architectural rework is required.

During the first week of the engagement, we will produce a full current-state architecture document (R4) that will serve double duty: it orients our team and becomes Meridian's handoff artifact at the end of the engagement.

---

## R1 — Reports Module Remediation

**Approach:** We will begin with a structured defect audit of the Reports module — reviewing all known issues as well as conducting our own pass to identify anything not yet logged. We will not close the audit until we are confident we have a complete picture.

Remediation will proceed issue by issue, with each fix tested against the live application before the next is started. We will not batch-fix and batch-test; this approach has a poor track record on inherited codebases.

**Specific areas we have already identified from the handoff notes:**
- Filter wiring: The Time Period, Warehouse, Category, and Order Status filters are not fully connected to the Reports API. We will wire each filter using the same query-parameter pattern already established in the working views (Inventory, Orders).
- Internationalization gaps: User-visible strings in the Reports view are not fully covered by the i18n system. We will audit against the existing locale files (`client/src/locales/`) and close all gaps.
- Data pattern inconsistencies: Some views use older Options API patterns rather than the Composition API used elsewhere. We will align the Reports module to the codebase standard.
- Console errors: Any JavaScript console errors or API response mismatches will be resolved as part of this work.

**Assumption:** We are treating "at least eight issues" as a floor, not a ceiling. The final defect count will be confirmed during the audit in Week 1.

**Deliverable:** A defect log documenting each issue found, the fix applied, and the test confirming resolution.

---

## R2 — Restocking Recommendations View

**Approach:** We will add a new Restocking view to the dashboard, accessible from the main navigation alongside the existing Inventory, Orders, Spending, and Reports views.

The recommendation engine will use data already present in the system:
- **Current stock levels** from `/api/inventory` — quantity on hand per SKU, per warehouse
- **Demand forecasts** from `/api/demand` — projected consumption per SKU
- **Operator-supplied budget ceiling** — entered by the user in the Restocking view UI; not a system-wide configuration

**Recommendation logic:**
1. For each SKU, calculate projected days of stock remaining based on current quantity and demand rate
2. Flag SKUs where projected stock falls below a configurable threshold (default: 30 days)
3. Calculate recommended order quantity to restore stock to a target level (default: 90 days)
4. Estimate cost using the most recent unit price from purchase history
5. Rank recommendations by urgency (lowest days-remaining first)
6. Apply budget ceiling: include recommendations in ranked order until budget is exhausted

**UI:** The view will present a ranked table of recommendations — SKU, warehouse, current stock, days remaining, recommended quantity, estimated cost — with warehouse and category filters. An operator enters their budget ceiling at the top of the view; the table updates in real time as they adjust it.

**Backend:** We will add a `/api/restocking` endpoint to the FastAPI backend, following the same Pydantic model and filter-parameter patterns already established. The budget ceiling will be passed as a query parameter.

**Assumption:** Budget ceiling is per-session operator input, not a persisted system setting. If Meridian requires persistence, this can be scoped as a follow-on item.

**Deliverable:** Fully functional Restocking view with backend endpoint, integrated into the existing navigation and filter system.

---

## R3 — Automated Browser Testing

**Approach:** We will establish end-to-end browser test coverage using Playwright, which is already configured for this project. Tests will run against the live application — not against mocks — to ensure they catch real integration issues.

**Coverage scope (critical flows):**
1. Dashboard summary loads with correct data
2. Inventory view — browse, filter by warehouse, filter by category
3. Orders view — browse, filter by status and warehouse
4. Reports view — all filters apply correctly, data updates as expected (this directly validates R1)
5. Restocking view — enter budget ceiling, verify recommendations appear and respond to filter changes

**Approach to test design:** Tests will be written to be maintainable by Meridian's IT team, not just by us. We will document the test structure and include a README explaining how to run, extend, and interpret results.

**CI readiness:** Tests will be runnable with a single command. We will document the prerequisite (both servers running) and provide a simple script. If Meridian has a CI pipeline, we can advise on integration — but this is out of scope for the current engagement.

**Assumption:** "Critical flows" are the five listed above. If Meridian's IT team has additional flows they consider critical, we ask that they be identified during Week 1 so we can include them in scope.

**Deliverable:** Playwright test suite covering all five critical flows, passing against the delivered application, with documentation.

---

## R4 — Architecture Documentation

**Approach:** We will produce a current-state architecture overview during Week 1, before significant changes are made to the codebase. This ensures the document reflects the inherited state accurately and is not retroactively written to match our changes.

**Contents:**
- System overview: what the application does, who uses it, and how it is deployed
- Stack summary: Vue 3 + Vite (frontend), FastAPI + Pydantic (backend), JSON file data layer
- Component map: views, composables, API client, backend endpoints, data files — with the relationships between them
- Data flow diagram: from user interaction through the Vue filter system, to the API client, to the FastAPI endpoint, to the JSON data, and back
- Known limitations and operational notes: no database (data reloads on server restart), no authentication, CORS configuration

**Format:** HTML document with embedded diagrams. Written for a Meridian IT engineer who may not have worked with Vue or FastAPI before.

**Deliverable:** `proposal/architecture.html` — a self-contained document suitable for handoff.

---

## D1 — UI Modernization (Desired)

We will align all views to a consistent component and layout standard, using the existing design token system (slate/gray palette, status colors, chart patterns). No rebrand is required. This work will be sequenced after R1–R4 are complete and subject to budget confirmation.

## D2 — Internationalization (Desired)

The i18n framework is already in place (`client/src/locales/`, `useI18n` composable). We will extend coverage to all remaining views. Tokyo warehouse staff will be the primary beneficiary. This work will be sequenced after R1–R4 are complete and subject to budget confirmation.

## D3 — Dark Mode (Desired)

Operator-selectable theme using CSS custom properties, with preference persisted per user (localStorage). Designed for low-light warehouse floor environments. This work will be sequenced after R1–R4 are complete and subject to budget confirmation.

---

## Key Assumptions

| # | Assumption |
|---|---|
| A1 | "At least eight" Reports defects is a floor; we will audit fully and fix all issues found |
| A2 | Budget ceiling in R2 is operator-entered per session, not a persisted system setting |
| A3 | Critical flows for R3 are the five listed above; additions must be identified by end of Week 1 |
| A4 | D1–D3 are out of current fixed-fee scope; they will be scoped and priced separately if desired |
| A5 | No database migration is required; the JSON file data layer is retained as-is |
