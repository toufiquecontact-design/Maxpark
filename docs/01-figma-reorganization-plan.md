# 01 · MaxPark Figma File Reorganization Plan

> **Target File:** `MaxPark-App-Web` (`https://www.figma.com/design/JcqzVKc2KyfPIyZkEkogNK/MaxPark-App-Web?node-id=1-4`)  
> **Status:** Blueprint ready for execution once file access is shared with `toufique.contact@gmail.com` or applied directly by the owner.

---

## 1. Safety First (Before Touching Any Layer)

1. Duplicate the file in Figma as: `MaxPark-App-Web — Backup YYYY-MM-DD`.
2. Create a named Version History checkpoint inside the live file: `Before Design Director Reorg`.
3. **Never delete** old or messy frames — move them to `99 · Archive` with a dated note explaining why they were deprecated.

---

## 2. Target Page Architecture

Organize the left Pages panel with clear numbered sections and separator headers so any PM, engineer, recruiter, or systems lead understands the file in 10 seconds:

```text
00 · ━━━ COVER & NAVIGATION ━━━
  00.1  Cover                    (Thumbnail, title, status badge, owners, links, version)
  00.2  Start Here & Index       (File map, status legend, Jira/Notion/Git/Live links)

01 · ━━━ STRATEGY & RESEARCH ━━━
  01.1  Product Brief            (Problem, goals, KPIs, scope, platform constraints)
  01.2  Competitor Analysis      (Feature matrix, annotated teardowns, gap opportunities)
  01.3  User Research & Insights (Drivers vs Operators, pain points, evidence tags)
  01.4  Decisions & Trade-offs   (6-field Decision Blocks from the Playbook)

02 · ━━━ ARCHITECTURE & FLOWS ━━━
  02.1  Information Architecture (App + Web sitemaps, navigation hierarchy)
  02.2  User Flows — Driver App  (Discovery → Reserve → Gate Entry → Active → Pay → Exit)
  02.3  User Flows — Web Portal  (Onboarding, lot config, pricing, hardware/ANPR, reports)
  02.4  Edge Cases & System Map  (Offline, ANPR misread, overstay, slot taken, refund)

03 · ━━━ DESIGN SYSTEM ━━━
  03.1  Foundations              (Color, type, spacing, radius, elevation, grids — rationale only)
  03.2  Iconography & Map Pins   (Icon grid, stroke rules, parking slot & gate markers)
  03.3  Components — Core        (Buttons, inputs, tags, badges, modals, bottom sheets)
  03.4  Components — Parking     (Status badge, slot card, rate card, QR pass, timer, map pin)
  03.5  Patterns — Web Data      (Tables, filters, KPI tiles, charts, operator sidebar)

04 · ━━━ READY FOR DEV ━━━
  04.1  ✅ App — Auth & Onboarding
  04.2  ✅ App — Discovery & Map
  04.3  ✅ App — Booking, Pass & Payment
  04.4  ✅ App — Active Session & History
  04.5  ✅ Web — Operator Dashboard
  04.6  ✅ Web — Lots, Pricing & Hardware/ANPR
  04.7  ✅ Web — Bookings, Disputes & Reports

05 · ━━━ PROTOTYPES ━━━
  05.1  Prototype — Driver App E2E
  05.2  Prototype — Operator Web E2E

06 · ━━━ WORK IN PROGRESS ━━━
  06.1  🚧 Exploration — [Feature Name]
  06.2  🧪 Usability & Handover Test Sandbox

99 · ━━━ ARCHIVE ━━━
  99.1  Deprecated Screens       (Dated, reason noted)
```

---

## 3. Cover Frame Spec (`00.1 · Cover`)

Size: `1600 × 960px` (set as Figma thumbnail). Include:
- Product wordmark / title: **MaxPark — App & Web**
- Subtitle: *Driver mobile experience, operator web portal & parking design system*
- Status pill: `In Progress` / `Ready for Dev` / `Shipped` (one clear color + icon + text)
- Metadata row: `Owner · Platforms (iOS / Android / Web) · Last Updated · Version`
- Compact preview of 2 key screens (Driver QR Pass + Operator Dashboard) — no cluttered collage.

---

## 4. Layer, Frame & Section Naming Conventions

Eliminate every `Frame 124`, `Group 37`, and `Rectangle 8` in `03` and `04`.

- **Top-level Screens:** `[Platform] · [Flow#].[Screen#] · [Screen Name] · [State]`
  - `APP · 02.01 · Map Discovery · Default`
  - `APP · 02.02 · Map Discovery · No Slots Nearby`
  - `APP · 03.04 · Gate Entry Pass · Offline QR Fallback`
  - `WEB · 05.01 · Operator Overview · Loaded`
  - `WEB · 05.02 · Operator Overview · Hardware Alert`
- **Inside Every Screen:**
  - Structural names: `Header`, `Content`, `MapCanvas`, `BottomSheet`, `StickyFooter`, `SlotCard`, `PriceSummary`, `PrimaryCTA`.
  - Replace empty `Group` wrappers with **Auto Layout `Frame`s**.
- **Canvas Sections (`Shift + S`):**
  - Wrap each logical flow inside a Figma Section named `[Flow#] · [Flow Title]`.
  - Place a compact **Section Header Card** above each flow: `Goal · Entry Point · Primary Action · Edge Cases · Open Questions`.

---

## 5. Step-by-Step Execution Order

1. **Backup:** Duplicate file and save a named Version History checkpoint.
2. **Skeleton:** Create all separator and content pages above.
3. **Quarantine:** Move duplicates, unapproved explorations, and legacy drafts into `99 · Archive`.
4. **Audit Counts:** Record exact pre-cleanup counts (unique buttons, unique colors, unique status badges, unique tables/cards) on `01.3` / case study notes before merging — **this becomes your honest Type A / Type C audit evidence**.
5. **Tokens & System:** Build the 3-tier variable collections and parking components per [02-design-system-spec.md](./02-design-system-spec.md).
6. **Rebuild & Rename:** Promote only approved screens to `04 · Ready for Dev`, bind them to variables/components, apply Auto Layout, and rename screens + layers.
7. **Story & Research:** Populate `01 · Strategy & Research` and `02 · Architecture & Flows` using [03-user-flows-and-edge-cases.md](./03-user-flows-and-edge-cases.md) and [04-research-and-competitor-analysis.md](./04-research-and-competitor-analysis.md).
8. **QA & Link:** Run the checklist in [05-governance-and-handoff.md](./05-governance-and-handoff.md) before linking the file from your portfolio (Layer 4 reader test).
