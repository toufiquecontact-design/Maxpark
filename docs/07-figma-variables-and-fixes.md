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

## 4. Page-by-Page Pass #1 — `1416:1381` (`Consumer MaxPark Mobile 2025`) ✅

- **Renamed (`14` screens & component sets):**
  - `11585:13385` → `APP · 00.01 · Splash Screen · Default`
  - `11585:13172` → `APP · 01.01 · Home · Long Scroll Draft`
  - `11820:5736` → `APP · 01.02 · Home · Extended Scroll`
  - `11882:4756` → `APP · 01.03 · Home · Compact Scroll`
  - `11820:23333` → `APP · 01.04 · Home · Default`
  - `12105:17772` → `APP · 01.05 · Home · Notification Banner`
  - `11820:24515` → `APP · 01.06 · Home · Vehicle Dropdown Overlay`
  - `11985:6236` → `APP · 02.01 · Map View · Expanded`
  - `12621:12162` → `APP · 04.01 · Wrong Parking · Receiver Notification` *(fixed typo `Notifcation`)*
  - `11850:12395` → `APP · 05.01 · Sandbox · Android Compact`
  - `11820:9654` → `Card / Feature Tile` · `11836:11934` → `Card / Quick Action`
  - `11671:1530` → `Bottom Nav (Consumer 2025)` · `11836:12036` → `Banner / Emergency Alerts`
- **Explicit `Consumer` Brand Mode set on `12` active mobile screens.**
- **`522` live node fills bound to `02 · Semantic (Multi-Brand)`** (zero visual regression verified via screenshot of `11820:23333`):
  - `bg/surface` (`#FFFFFF`): `191` · `text/primary` (`#1C1B1F`): `135` · `action/primary/bg` (`#FF6B00`): `82` · `text/secondary` (`#4B5563`): `72` · `bg/canvas` (`#F6F6F6`): `28` · `status/full/fg` (`#D8394C`): `7` · `status/available/fg` (`#04875B`): `5` · `status/full/bg` (`#FFF2F2`): `2`
- **Width / Height Misalignments Flagged (kept untouched pending owner review):**
  - `11820:24515` (`Vehicle Dropdown Overlay`): `368px` (`+8px` wider than standard `360px`)
  - `11582:12746` (`Ver 1 Consumer Homescreen`): `390px` iOS width vs `360px` Android Compact
  - `11850:12395` (`Sandbox · Android Compact`): `792px` (`-8px` shorter than `800px`)
  - `11820:5736` (`Home · Extended Scroll`): `1965px` tall scroll canvas

## 5. Page-by-Page Pass #2 — `1:3` (`Commercial Dashboard Final`) ✅

- **Renamed (`20` sections, screens & loose frames):**
  - Sections: `00 · Login Flow`, `01 · Navigation Bar Flow`, `02 · Dashboard & Barrier Gate Flow`
  - Screens: `WEB · 00.01 · Login · Default`, `WEB · 00.02 · Sign Up · Default`, `WEB · 00.03 · OTP Verification · Default`, `WEB · 01.01 · Dashboard · Overview`, `WEB · 01.02 · Dashboard · Car Details Drawer`, `WEB · 01.03 · Statistics · Default`, `WEB · 01.04 · Profile · Default`, `WEB · 02.01 · Alerts · Default`, `WEB · 02.02 · Notifications · Default`, `WEB · 02.03 · Search · Default`, `WEB · 02.04 · Parking View · Expanded`, `WEB · 02.05 · Quick Note · Keyboard Overlay`, `WEB · 02.06 · Settings · Default`, `WEB · 03.01 · Barrier Gate Access · State A`, `WEB · 03.02 · Barrier Gate Access · State B` *(fixed `Barri Gate` typo & duplicates)*
  - Loose frames renamed: `262:3182` → `UI · Loose Header Group`, `262:6385` → `UI · Loose Side Instance`
- **Explicit `Commercial` Brand Mode set on all `15` full `1440px` desktop screens.**
- **`2,526` live node fills bound to `02 · Semantic (Multi-Brand)`:**
  - `action/primary/bg` (`#F12323`): `1,386` · `bg/surface` (`#FFFFFF`): `429` · `status/available/bg` (`#B4EBD4`): `322` · `text/primary` (`#2C2C2C`): `292` · `status/filling/bg` (`#FEDB99`): `42` · `status/available/fg` (`#01BA6E`/`#04875B`): `30` · `status/filling/fg` (`#FEA500`): `25`
- **Flagged for review:** `469:4754` stray `17×16` `menu-expanded 3`, `262:3228` loose `Reservations` label, and `262:4555` (`Quick Note`) height `1036px` (`+12px` vs `1024px`).

## 6. Page-by-Page Pass #3 — `10936:3335` (`Residential Solution Mobile App`) ✅

- **Renamed (`23` frames, sections & component sets):**
  - Replaced all **5 raw AI-prompt frame names** (`10936:4896`, `10936:6452`, `10936:5757`, `10936:3635`, `10936:8032`) with `RES · [Flow#].[Screen#]` names (`Entry Exit Logs`, `Barricade Control`, `Visitor Entry Form`).
  - Standardized **11 sections** (`00 · Login Flow` through `07 · Complete Flow (Master)`, `99 · Duplicate Flow (Review to Archive)`, `STORE · Residential Screenshots (8–12)`, `STORE · Mobile App Screenshots (8–12)`).
  - Renamed component sets (`RES · Modal / Dialogue Box`, `RES · Bottom Nav Bar`) & `5` standalone screens (`RES · 08.01`–`08.05`).
- **Explicit `Residential` Brand Mode set on all `8` primary flow sections (`00`–`07`).**
- **`609` live node fills bound to `02 · Semantic (Multi-Brand)`** (zero visual regression verified via screenshot of `11171:8844`):
  - `text/primary` (`#1C1B1F`/`#2C2C2C`): `401` · `bg/surface` (`#FFFFFF`): `159` · `text/secondary` (`#4B5563`): `42` · `bg/canvas` (`#F6F6F6`): `7`
- **Accent discovery inside primary flows (`00`–`07`):** `#9f9df3` = `0`, `#f12323` = `0`, **`#ff6b00` = `28`** (meaning the active Residential screens already align visually with `#FF6B00` orange — ready for Toufique to decide whether Residential should share `#FF6B00` or stay `#6E56CF` indigo).

## 7. Visual QA Fixes Applied — `WEB · 01.01 · Dashboard · Overview` (`469:3336`) ✅

- **Typo fixed:** `469:3441` `"Block Barri Gate"` → **`"Block Barrier Gate"`**.
- **Currency consistency fixed:** `469:3346`, `469:3354`, `469:3362`, `469:3370` `"₹ 110.66"` → **`"CA$ 110.66"`** (matching `Ottawa, Canada`).
- **Math reconciled to `1,020` Total Slots:** `Available` (`469:3472`) → **`220`** (matches floor map), `Occupied` (`469:3477`) → **`700`**, `Car Parked` (`469:3925`) → **`700`** (`220 + 700 + 80 + 20 = 1,020`).
- **Overlap fixed:** Nudged `469:3897` (`Tooltip / Filling Fast`) up `14px` (`y: 53 → 39`) so it clears the `Ground Floor` tab border cleanly. Visually verified.

## 8. Remaining Optional Hygiene

- Delete empty `11764:50458` (`Page 103`), split Brand/Print/Hardware pages into a second Figma file, and retire legacy variable collections (`Focus GP - 1`, `Startup Pitch`, 41-var AI-prompt collection) after checking references.

---

## 9. Consumer Mobile Component Sets Built (2026-12-28) ✅

Built sequentially on dedicated design-system pages, pinned to `Consumer` mode (`40000003:1`, `#FF6B00`), bound to `02 · Semantic (Multi-Brand)`, and visually verified via `get_screenshot`:

1. **`2703:371` (`↳ Icon`) — `Icon` Component Set (`40000014:2460`)**
   - **10 variants** (`24×24` SVG outline vectors via `createNodeFromSvg`): `Home`, `Search`, `Booking`, `QRPass`, `Car`, `Gate`, `Location`, `Alert`, `Wallet`, `ChevronRight`
   - All vector strokes/fills bound to `text/primary` (`VariableID:40000003:2494`)
2. **`2703:352` (`↳ Button`) — `Button` Component Set (`40000015:2466`)**
   - **24 variants** (`Variant=Primary | Secondary | Outline | Ghost` × `Size=Large (48px) | Medium (40px)` × `State=Default | Pressed | Disabled`)
   - Exposes `Label` text component property; fills, strokes, text colors, and `radius/md` bound to semantic tokens
3. **`2703:376` (`↳ Card`) — `ParkingSlotCard` Component Set (`40000016:2479`)**
   - **4 variants** (`Status=Available | Filling fast | Full | Gate offline`, `358px` mobile card width)
   - Composes live instances of `StatusBadge` (`40000003:2584`) and `Button` (`40000015:2466`), with `bg/surface`, `border/subtle`, `text/*`, `spacing/*`, and `radius/lg` bound to semantic tokens
4. **`2703:413` (`↳ Text Input`) — `InputField` Component Set (`40000017:2460`)**
   - **8 variants** (`Type=Text | Search` × `State=Default | Focused | Error | Disabled`, `358px` width)
   - Composes `Search` icon instances (`40000014:2460`), focus ring (`border/focus`), error state (`status/full/fg`), and `radius/md`
5. **`2703:391` (`↳ Top Bar`) — `MobileHeader` Component Set (`40000018:2446`)**
   - **3 variants** (`Variant=HomeLocation | InnerBack | SearchHeader`, `390px` width)
   - Composes `Location`, `Alert`, and `Search` icon instances with semantic surface and border tokens
6. **`2703:388` (`↳ Navigation`) — `BottomNav` Component Set (`40000019:2558`)**
   - **5 variants** (`ActiveTab=Home | Search | Bookings | Pass | Wallet`, `390×68px`)
   - Composes 5 `Icon` instances per bar with active `action/primary/bg` (`#FF6B00`) and inactive `text/muted`
7. **`2703:376` (`↳ Card`) — `QRGatePassCard` Component Set (`40000021:2521`)**
   - **3 variants** (`State=Reserved | GateOffline | Overstay`, `358px` width)
   - Composes `StatusBadge`, vector QR code (`createNodeFromSvg`), and `Button` CTA (including offline backup PIN fallback)
8. **`2703:394` (`↳ Drawer`) — `BottomSheet` Component Set (`40000022:2451`)**
   - **3 variants** (`Variant=BookingConfirm | FilterParking | GateAlert`, `390px` width, `24px` top radius)
   - Includes drag handle, header/description, summary pill, and full-width `Large` `Button` CTA

---

## 10. Full Token Binding Pass — Typography, Shadows, Strokes, Radii & Spacing (2026-12-28) ✅

- **Typography Styles Created (`11` `Inter` TextStyles):** `Display / Hero` (28/34 Bold), `Heading / H1` (22/28 Bold), `Heading / H2` (18/24 Bold), `Heading / H3` (16/22 Semi Bold), `Body / Large` (16/24), `Body / Default` (14/20), `Body / Small` (12/16), `Label / Button Lg` (16/20 Semi Bold), `Label / Button Md` (14/18 Semi Bold), `Label / Caption` (11/14 Medium), `Metric / Price` (20/24 Bold).
- **Shadow Effect Styles Created (`4` EffectStyles):** `Shadow / Card`, `Shadow / Elevated`, `Shadow / Sheet`, `Shadow / Focus Ring`.
- **Component Sets Bound:** `Button` (`72` bindings), `ParkingSlotCard` + `QRGatePassCard` (`115` bindings), `InputField` (`48` bindings incl. `Shadow / Focus Ring`), `MobileHeader` (`27` bindings), `BottomNav` (`65` bindings), `BottomSheet` (`66` bindings).
- **Product Pages Bound (Strokes, Radii, Spacing, Shadows):**
  - `1416:1381` (`Consumer MaxPark Mobile 2025`): `195` strokes · `166` radii · `461` spacing · `68` shadows
  - `1:3` (`Commercial Dashboard Final`): `42` strokes · `13` radii · `405` spacing · `75` shadows
  - `10936:3335` (`Residential Solution Mobile App`): `30` strokes · `53` radii · `281` spacing · `218` shadows
