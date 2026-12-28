# 08 · MaxPark Figma Clutter Audit & Cleanup Action Plan

> **Updated:** 2026-12-28  
> **Figma File:** `MaxPark-App_Web---Partial-file-saved-24-12-2026` (`BTSDiMUyeNvDvPndw8l4pZ`)  
> **Target Node Audited:** `1416:1380` (*Consumer MaxPark Mobile Designs*)

---

## 1. Non-Destructive Cleanup Applied Live (2026-12-28)

Zero user artwork or design frames were deleted. Only verified empty/naming clutter was cleaned:

| Area | Node / Collection ID | Change Applied |
| :--- | :--- | :--- |
| **Empty Page Removed** | `11764:50458` | Deleted verified empty stray `Page 103` (`0` children) — file now has **104 pages**. |
| **Variable Collection Renamed** | `VariableCollectionId:11576:7617` | Renamed 400-char raw AI-prompt collection → `99 · Legacy — AI Prompt Variables (Review to Retire)`. |
| **Typo Fixed** | `4354:9752` | `Exciting User Flow` → `Existing User Flow`. |
| **Raw Prompt Layers Labeled** | `1433:519`, `1433:645` | Renamed to `SPEC · AI Prompt — EasyParkAI Bookings (Archive)` and `SPEC · AI Prompt — EasyParkAI Home Page (Archive)`. |
| **Duplicate Section Pairs Disambiguated** | `1416:2044` / `1541:2694` | `Flow chart (v1 · 25 items)` / `Flow chart (v2 · 28 items)`. |
| **Duplicate Store Asset Sections** | `1824:4520` / `7361:50976` | `Play Store Hosting Files (Earlier Copy · Review)` / `Play Store Hosting Files (Later Copy)`. |
| **Duplicate App Store Sections** | `1824:4521` / `7361:53396` | `App Store Hosting Files (Earlier · 9 items)` / `App Store Hosting Files (Later · 14 items)`. |
| **Duplicate Valet Flow Sections** | `7273:41482` / `9243:14937` | `Valet Parking App Flow (Earlier · 24 items)` / `Valet Parking App Flow (Later · 23 items)`. |

---

## 2. Current Live State (`BTSDiMUyeNvDvPndw8l4pZ`)

- **Top-level pages:** `104` (including `18` separator pages, `0` trailing-space page names)
- **`1416:1380` (*Consumer MaxPark Mobile Designs*):** `214` top-level items (`44` generic `Frame`/`Group`/`image` names remaining)
- **Variable collections (`5` total):**
  - `01 · Primitives` (`VariableCollectionId:40000003:2418`) — `63` variables, `1` mode (`Value`)
  - `02 · Semantic (Multi-Brand)` (`VariableCollectionId:40000003:2482`) — `38` variables, `3` modes (`Consumer`, `Commercial`, `Residential`)
  - `Focus GP - 1` (`VariableCollectionId:3030:5291`) — `8` legacy variables
  - `Startup Pitch` (`VariableCollectionId:11082:206`) — `2` legacy variables
  - `99 · Legacy — AI Prompt Variables (Review to Retire)` (`VariableCollectionId:11576:7617`) — `41` legacy variables

---

## 3. Remaining Decisions (Owner Review Required Before Deleting Anything)

1. **Split collateral into a second file:** Move print/hardware/sales pages (`Logo`, `Boom Barrier Designs`, `Sticker`, `ID Cards`, `Brochure`, `Visiting Cards`, `Sales Pitch Deck`, `Proposal Design`, `Quotation Format`, `DPR`, `Letter Head`, `Social Media`) into a separate **MaxPark — Brand & Hardware Collateral** Figma file.
2. **Archive reviewed duplicate sections on `1416:1380`:** Compare the 4 pairs labeled above and move superseded copies to `🔄 Time Machine` (`2703:418`).
3. **Retire legacy variable collections:** Verify zero live bindings reference `Focus GP - 1`, `Startup Pitch`, and `99 · Legacy — AI Prompt Variables`, then delete them.
4. **Normalize remaining generic names:** `44` top-level nodes on `1416:1380` still use default names (`image 1..5`, `Group 1..4`, `Depth 4, Frame 0`, `Frame 1410125700`).
5. **Confirm Residential brand accent:** Decide whether `Residential` stays `#6E56CF` indigo or aligns with `#FF6B00` orange (see `docs/07-figma-variables-and-fixes.md`).
