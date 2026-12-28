# CLAUDE.md — MaxPark & Portfolio Case Study Workspace

This file gives Claude (and any AI assistant) complete context and strict operating rules for working in the `maxpark/` repository.

---

## 1. Project Context

- **Product:** **MaxPark** — multi-surface smart parking ecosystem covering **Commercial Dashboard (Web)**, **Admin Panel (Web)**, **Consumer Mobile App**, **Residential Solution (Web + Mobile)**, **Marketing Website**, plus **Boom Barrier / Sticker / ID / Sales Collateral**.
- **Owner:** Toufique Alam (Product Designer / Senior Product Designer portfolio).
- **Verified Reference Figma File:** `https://www.figma.com/design/BTSDiMUyeNvDvPndw8l4pZ/MaxPark-App_Web---Partial-file-saved-24-12-2026?node-id=0-1`
  - *Live Audit Status:* Inspected via Figma MCP on 2026-12-24 (**102 top-level pages**). See `docs/06-figma-live-audit.md` for verified node IDs, counts, empty pages, and cleanup plan. (Earlier link `JcqzVKc2KyfPIyZkEkogNK` returned an access error.)
- **Goals of This Repo:**
  1. Organize `MaxPark-App-Web` in Figma to a Design-Director standard (pages, variables, naming, flows, research, competitor analysis, handoff).
  2. Standardize **all portfolio case studies** (MaxPark, SocioSports, Medispa, CloudZenia, Clinic Pix, BoostInOrbit) using the **Design System Case Study Playbook** (Interface Anatomy · Part 3, Molades, Dec 2026).

---

## 2. Non-Negotiable Rules (Playbook + Portfolio Integrity)

1. **Zero Fabrication:**
   - Never invent launch metrics, conversion lifts, retention numbers, user interview counts, usability pass rates, or company adoption claims.
   - Always label every number using one of three honest buckets:
     - **Given** (from the brief, client problem statement, or stakeholder baseline)
     - **Measured** (counted from real files, contrast checks, stress tests, or real tests with people)
     - **Target** (what would require a live launch / post-ship telemetry)
   - Write small test counts honestly: `"4 of 5 testers"`, **not** `"80% of users"`.
   - Always include an explicit role/context line under the case study title (distinguishing real shipped/client work vs concept project, and labeling rebuilt "before" screens honestly).
   - No number at all beats an invented one. Leave `[VERIFY: ...]` placeholders when data is missing.

2. **The One Rule of Every Case Study — Follow One Thread:**
   ```
   Problem → Token → Component → Screen → Proof
   ```
   If you cannot fill all five links, the token or component is not solving the core problem. Pick another.

3. **The Skim Test — Headings Are Claims:**
   - Never write parts-list headings like `"Colours"`, `"Typography"`, `"Components"`, `"Accessibility"`, or `"Final Screens"`.
   - Put the section number/name as a small label above a **claim heading** that tells the story when read top to bottom.
   - Every visual caption must say **what to notice**, not merely name the image.

4. **Strict Length & Structure Budgets:**
   - **Layer 1 · Portfolio Card (5 sec):** Hero visual + 1-line fix (max 12 words) + chips (`Design system · [Real/Concept] · platform`).
   - **Layer 2 · TL;DR Block (60 sec):** Headline + context row (`Project/Brief · Role · Scope · Timeline · Tools`) + Problem / System / Proof (**max 80 words**, fits one screen).
   - **Layer 3 · Full Story (5–10 min):** 10 sections (`01`–`10`), **900–1,400 words total**, **10–14 visuals**, **1 component in depth** (never 15 equal sections), **3 decision blocks** (max 80 words each).
   - **Layer 4 · System File (15 min):** Linked Figma library/docs must be clean, variant-complete, and bound to tokens before sharing.

5. **Decision Block Format (Fixed 6 Fields, Use 3 Times):**
   `Decision · Options · Why · Evidence · Trade-off · Who it affects`
   - At least one decision must cover something **left out or locked**.
   - At least one decision must match the **required decision** for the project's Story Type (A–F).

6. **Visuals That Prove vs Padding:**
   - **Keep:** Before/after mess-to-system, 1 token traced raw → meaning → use, 1 component with all states, annotated journey with system parts outlined, theme/script/size comparison, greyscale/color-blind simulation, ugliest edge case, do/don't pair.
   - **Cut:** Full 50–900 ramps, giant "Aa" specimens, icon grids, raw Figma variables panel screenshots, atomic design diagrams, bento collages, spacing boxes, tilted phones on gradients.

---

## 3. Where Everything Lives

- **Self-healing Error Ledger (CHECK & UPDATE ON EVERY ERROR):** `ERRORS.md`
- Full Playbook reference (all rules, 6 Story Types A–F, weights matrix, 7-rung Evidence Ladder, 20-min interview flow, 17-item checklist): `case-study/00-playbook-reference.md`
- MaxPark Figma plan & live audit/fixes: `docs/01-figma-reorganization-plan.md`, `docs/06-figma-live-audit.md`, `docs/07-figma-variables-and-fixes.md`
- MaxPark Design System & tokens: `docs/02-design-system-spec.md`
- MaxPark User Flows & edge cases: `docs/03-user-flows-and-edge-cases.md`
- MaxPark Research & Competitor Analysis: `docs/04-research-and-competitor-analysis.md`
- Governance & Handoff: `docs/05-governance-and-handoff.md`
- MaxPark Case Study draft (Type C, borrowing Type F): `case-study/maxpark-case-study.md`
- Reusable blank template for **any** portfolio project: `case-study/portfolio-case-study-template.md`
- Story Type mapping for **all** Toufique portfolio projects: `case-study/portfolio-project-mapping.md`
- Decision block template: `templates/decision-block.md`
- 1-hour Handover Test worksheet: `templates/handover-test-protocol.md`

---

## 4. Mandatory Operating Rules for Every Future Task

- **Project Organization:** Whenever asked about *any* portfolio project (`MaxPark`, `SocioSports`, `Medispa` / `Medispine`, `CloudZenia`, `Clinic Pix`, `BoostInOrbit`, etc.), ALWAYS organize it using `case-study/00-playbook-reference.md` + `case-study/portfolio-project-mapping.md` and pull verified details from existing `.md` files before drafting.
- **Auto-Fix & Error Logging (`ERRORS.md`):** Whenever any error occurs during processing, immediately look up the matching error in `ERRORS.md` and apply its verified fix automatically. Whenever a **new** error is encountered and solved, append it to `ERRORS.md` with symptom, root cause, and instant auto-fix.
- Run the **17-item checklist** at the bottom of `case-study/00-playbook-reference.md` before marking a case study ready to publish.
- When editing Figma via MCP, inspect actual nodes first, duplicate/archive before deleting, and never hallucinate node IDs or metrics.
