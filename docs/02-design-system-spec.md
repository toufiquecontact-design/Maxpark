# 02 · MaxPark Design System Specification

> **Core Architecture:** 3-tier Figma Variables (`Primitives → Semantic → Component`) serving both **Driver Mobile App** (sunlight, one-handed, glanceable) and **Operator Web Portal** (high-density tables, live hardware alerts).

---

## 1. System Principles (Each Rules Something Out)

1. **Status never relies on color alone.** Every parking or hardware state always combines **icon + label + color** — ruling out color-only dots, pins, or table chips.
2. **Outdoor & basement reality beats minimal aesthetics.** On Driver App screens, body text, prices, and gate passes prioritize high contrast, large touch targets (`≥ 48px` for primary driving/gate actions), and offline clarity — ruling out thin light-grey labels and gesture-only entry controls.
3. **One status model across App, Gate & Web.** A slot or session state uses the exact same label and semantic token on the driver's phone, the gate screen, and the operator dashboard — ruling out surface-specific synonyms (`"Pending"` vs `"Processing"` vs `"Holding"`).

---

## 2. Three-Tier Token Architecture

| Tier | Figma Collection | Role | Naming Pattern | Example |
| --- | --- | --- | --- | --- |
| **1 · Primitives** | `01 · Primitives` | Raw hex hues, numeric scales, radii (never bound directly to components) | `palette/<hue>/<step>`, `scale/space/<n>` | `palette/emerald/600` (`#059669`), `scale/space/16` (`16`) |
| **2 · Semantic** | `02 · Semantic` | Meaning-based tokens with `Light` / `Dark` modes (where components bind) | `<role>/<surface-or-intent>` | `status/slot-available-fg`, `bg/surface`, `text/primary` |
| **3 · Component** | `03 · Component` *(optional)* | Scoped overrides only when semantic tokens aren't enough | `<component>/<part>/<prop>` | `gate-pass/qr-quiet-zone`, `map-pin/selected-stroke` |

### Semantic Parking Status Model (Type C Core)

Map every old/duplicate label in your Figma audit into a small, mutually exclusive state model:

| Status Token | Label | Icon | When Used | Driver Meaning | Operator Action |
| --- | --- | --- | --- | --- | --- |
| `status/slot-available` | `Available` | `✓` | Open capacity above threshold | Safe to book & drive in | None |
| `status/slot-filling` | `Filling fast` | `!` | Remaining capacity low | Book now or pick nearby | Monitor queue |
| `status/slot-reserved` | `Reserved` | `⏱` | Held by active booking | Your spot is locked until grace end | Hold bay |
| `status/slot-full` | `Full` | `×` | Zero open capacity | Pick alternate lot | Redirect / waitlist |
| `status/session-overstay` | `Overstay` | `▲` | Past booking expiry + grace | Extend session or expect fee | Alert / billing |
| `status/hardware-offline` | `Gate offline` | `⚡` | ANPR/barrier heartbeat lost | Use backup QR / call support | Dispatch / manual override |

> **Token Trace Example (for Case Study Section 05):**
> `palette/amber/700` → `status/hardware-offline-fg` → `StatusBadge` (`Gate offline` variant with bolt icon + label) → `WEB · Operator Overview` alert banner & `APP · Gate Entry Pass` fallback state.

---

## 3. Typography & Grids

- **Tabular Numerals (`tabular-nums`):** Mandatory on prices, hourly rates, countdown timers, license plates, occupancy counts, and table metrics so numbers never jump width as values tick.
- **Mobile App (`390px` baseline):** 4-column grid, `16px` margin, `12px` gutter. Minimum `14px` body for readability outdoors; `≥ 44px` minimum hit target (`48px+` for primary booking/gate CTAs).
- **Web Operator Portal (`1440px` baseline + `1280px` check):** 12-column grid, `24px–32px` margin, `24px` gutter. Compact table density with clear row hover/focus and sticky headers.

---

## 4. Core Component Inventory (`03.3`–`03.5`)

- **Core (`03.3`):** Button, IconButton, Input, Select, SearchBar, Toast/Banner, Modal, BottomSheet, Tabs, Tooltip.
- **Parking Domain (`03.4`):**
  - **`StatusBadge` *(recommended Deep-Dive Component for Case Study Section 06)*** — Icon + Label + Semantic Color, never color-only; light/dark + greyscale tested.
  - `SlotCard` (lot name, total price, distance, `StatusBadge`, amenity chips).
  - `MapPin` (default, selected, filling, full, offline, cluster).
  - `GatePassQR` (high-contrast white quiet zone, license plate, live/offline state, backup code).
  - `SessionTimer` (active, grace warning, overstay).
  - `PriceBreakdownRow` (base rate, taxes/fees, total upfront).
- **Web Data (`03.5`):** DataTable, FilterBar, KPITile, HardwareStatusRow, AlertStrip, SidebarNav.

### Component Hygiene Rules
- **Auto Layout everywhere** (`Hug` / `Fill`, no floating fixed rectangles).
- **Component Properties:** `Variant` for `State=Default | Hover | Pressed | Focus | Disabled | Loading | Error`; `Boolean` for optional icons/badges; `Text` for editable copy.
- **Internal Helpers:** Prefix private sub-components with `_` (e.g., `_slot-meta-row`) so the Assets panel stays clean.
- **Required States:** Every interactive component ships with `Default`, `Hover`, `Pressed`, `Focus`, `Disabled`, `Loading`, and `Error` — plus **longest real string** stress test (e.g., long lot names, international license plates, currency values).
