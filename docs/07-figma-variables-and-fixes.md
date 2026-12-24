# 07 · Multi-Brand Variables & Live Fixes Applied (`BTSDiMUyeNvDvPndw8l4pZ`)

> **Date:** 2026-12-24  
> **Figma File:** `MaxPark-App_Web---Partial-file-saved-24-12-2026` (`BTSDiMUyeNvDvPndw8l4pZ`)

---

## 1. Real Color & Font Audit Extracted Before Building

| Page | Node ID | Total Nodes | Dominant Brand / Accent Hexes | Fonts Observed |
| --- | --- | ---: | --- | --- |
| **Consumer MaxPark Mobile 2025** | `1416:1381` | `8,611` | **`#FF6B00`** (`114×`, primary button/brand), `#04875B` (`10×`), `#2A6EE5` (`13×`), `#D8394C` (`9×`) | `Inter`, `Poppins`, `Plus Jakarta Sans`, `SF Pro Medium`, `Lilita One` |
| **Consumer MaxPark Mobile Designs** | `1416:1380` | `76,566` | `#9F9DF3` (`2,448×`), `#F12323` (`803×`) | Legacy mixed |
| **Commercial Dashboard Final** | `1:3` | `4,872` | **`#F12323`** (`1,386×`), `#01BA6E` / `#B4EBD4`, `#FEA500` / `#FEDB99` | Mixed |
| **Residential Solution Mobile App** | `10936:3335` | `20,647` | `#9F9DF3` (`612×`), `#F12323` (`378×`), `#FF6B00` (`165×`) | Mixed |

---

## 2. Live Variable Collections Created

1. **`01 · Primitives`** (`VariableCollectionId:40000003:2418`) — **63 variables** (`scopes: []`, Web CSS `var(--...)` syntax)
   - Orange ramp anchored on **Consumer Mobile App `#FF6B00`** (`50`–`900`)
   - Red ramp anchored on **Commercial Dashboard `#F12323`** (`50`–`800`)
   - Indigo ramp unified from **Residential / Legacy `#9F9DF3` → `#6E56CF`** (`50`–`800`)
   - Neutral ramp (`0`–`950`), Status ramps (`green`, `amber`, `blue`), Spacing (`0`–`64`), Radii (`0`–`999`)
2. **`02 · Semantic (Multi-Brand)`** (`VariableCollectionId:40000003:2482`) — **38 variables**, **3 Brand Modes** (`Consumer`, `Commercial`, `Residential`), aliased to `01 · Primitives`
   - Action states: `action/primary/bg`, `hover`, `pressed`, `disabled`, `subtle`, `fg`, `action/disabled/fg`, `border/focus`
   - Surfaces & text: `bg/canvas`, `bg/surface`, `bg/elevated`, `text/primary`, `text/secondary`, `text/muted`, `border/subtle`, `border/default`
   - Locked Type-C parking & gate statuses: `status/available`, `status/filling`, `status/reserved`, `status/full`, `status/overstay`, `status/offline` (`bg` + `fg`)
   - Semantic spacing (`xs`–`2xl`) & radii (`sm`, `md`, `lg`, `full`)

---

## 3. Live Components & Pages Updated

- **`2703:344` (`↳ Colors`):** Replaced empty canvas with **Multi-Brand Color & Button States Showcase** (`40000003:2521`, `1104 × 618`) rendering `Consumer (#FF6B00)`, `Commercial (#F12323)`, and `Residential (#6E56CF)` side-by-side via `setExplicitVariableModeForCollection`.
- **`2703:361` (`↳ Badge`):** Replaced empty canvas with **`StatusBadge` Component Set** (`40000003:2584`, **6 variants**: `Available`, `Filling fast`, `Reserved`, `Full`, `Overstay`, `Gate offline`). Missing unicode glyphs for `Reserved` and `Gate offline` were replaced with bound `12×12` SVG icons (`icon/clock`, `icon/bolt`) and verified visually.
- **Page names cleaned:** Trimmed trailing spaces on `0:1` (`Commercial Dashboard Design`), `1278:1119` (`MaxPark Website Design`), `1278:1120` (`Social Media`), `11812:432` (`Sales Pitch Deck`); renamed raw AI-prompt page `11576:7616` to `🚧 Exploration — Bento Home Concept`.
- **`7866:6640` (`Components`):** Fixed misspelled `Bottom Nav` (`1450:2690`) variants (`Property 1=Varient 1..Variant5` → `ActiveTab=Tab 1..Tab 5`) and renamed `Frame 1410125657` → `Nav Icons — Raw Set`.

---

## 4. Remaining Screen-by-Screen Manual / Phased Work (Not Bulk-Overwritten Safely)

The file contains **`110,696+` nodes across the 4 main product pages alone** (`76,566` on `1416:1380`, `20,647` on `10936:3335`, `8,611` on `1416:1381`, `4,872` on `1:3`). Blindly bulk-mutating every legacy frame in one script would risk breaking existing overrides and layouts. Recommended phased pass:
1. Delete empty `11764:50458` (`Page 103`) and split brand/print/hardware pages into a separate Figma file.
2. Promote approved flows **one page at a time**: replace raw `#FF6B00` / `#F12323` / `#9F9DF3` fills with `02 · Semantic (Multi-Brand)` variable bindings, swap ad-hoc status pills for `StatusBadge` (`40000003:2584`), unify fonts (`Inter` for UI + `Poppins` for headings), and rename AI-prompt frame names in `10936:3335`.
3. Remove legacy variable collections (`Focus GP - 1`, `Startup Pitch`, and the 41-variable AI-prompt collection) after confirming no active frames reference them.
