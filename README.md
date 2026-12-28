# MaxPark — Design System, Figma Architecture & Case Study Repo

A Git-ready, Design-Director-grade documentation repository for **MaxPark (App + Web)** covering Figma file reorganization, 3-tier design system tokens, user flows, research & competitor analysis templates, and **Design System Case Study Playbook** documentation — compatible with both **Antigravity** and **Claude Code** (`CLAUDE.md`).

> **Live Figma Audit Completed (2026-12-24):** Inspected **`MaxPark-App_Web---Partial-file-saved-24-12-2026`** (`BTSDiMUyeNvDvPndw8l4pZ`, **102 top-level pages**) via Figma MCP. See [docs/06-figma-live-audit.md](./docs/06-figma-live-audit.md) for the exact verified platforms, node IDs, naming/empty-page findings, and cleanup order.

---

## Repository Structure

```text
maxpark/
├── .gitignore
├── README.md
├── CLAUDE.md                                  # Claude Code master context, rules & playbook guide
├── ERRORS.md                                  # Self-healing Error & Fix Ledger (auto-lookup & auto-log)
├── docs/
│   ├── 01-figma-reorganization-plan.md        # Page skeleton, layer naming, cleanup order
│   ├── 02-design-system-spec.md               # 3-tier tokens, semantic parking statuses, components
│   ├── 03-user-flows-and-edge-cases.md        # Driver App & Operator Web swimlanes + edge states
│   ├── 04-research-and-competitor-analysis.md # Research framing, competitor matrix, teardown format
│   ├── 05-governance-and-handoff.md           # Handoff checklist, review cadence, versioning
│   └── 06-figma-live-audit.md                 # Verified live audit of BTSDiMUyeNvDvPndw8l4pZ (102 pages)
├── case-study/
│   ├── 00-playbook-reference.md               # Complete Markdown port of the Case Study Playbook (Part 3)
│   ├── maxpark-case-study.md                  # MaxPark draft mapped to Type C (borrowing Type F)
│   ├── portfolio-case-study-template.md       # Blank reusable template for all portfolio projects
│   └── portfolio-project-mapping.md           # Story Type (A–F), thread & test plan for all portfolio works
└── templates/
    ├── decision-block.md                      # 6-field reusable Decision Block
    └── handover-test-protocol.md              # 1-hour Handover Test worksheet (Evidence Ladder Rung 2)
```

---

## Quick Start

1. **Using with Claude / Claude Code:** Open this folder in Claude Code — it automatically loads [CLAUDE.md](./CLAUDE.md) for all project rules, anti-fabrication guardrails, and case study formatting standards.
2. **Reorganizing Figma (`MaxPark-App-Web`):** Follow [docs/01-figma-reorganization-plan.md](./docs/01-figma-reorganization-plan.md) step by step after creating a dated backup copy in Figma.
3. **Writing the MaxPark Case Study:** Fill the `[VERIFY]` / `___` slots inside [case-study/maxpark-case-study.md](./case-study/maxpark-case-study.md) using real counts from your Figma audit and real user/handover tests.
4. **Applying to All Other Portfolio Projects:** Copy [case-study/portfolio-case-study-template.md](./case-study/portfolio-case-study-template.md) and pick each project's starting Story Type from [case-study/portfolio-project-mapping.md](./case-study/portfolio-project-mapping.md).

---

## Git Workflow Convention

- `main` — Approved, clean documentation and finalized case studies.
- `draft/<topic>` — Work-in-progress audits, new competitor teardowns, or case study revisions.
- Commit format: `docs(figma): ...`, `docs(ds): ...`, `docs(case-study): ...`, `chore: ...`.
