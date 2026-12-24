# MaxPark — Case Study Draft (Playbook Template)

> **Story Type:** **Type C · Status people can't misread** · **Borrowing from:** **Type F · Built for the conditions** (outdoor sunlight, one-handed glanceable driver safety, underground no-signal lots)  
> **Honesty Status:** Every `[VERIFY: ...]` slot MUST be replaced with real counts, screenshots, or test results before publishing. Never invent numbers.

---

## Portfolio Card *(Layer 1 · 5 sec)*
- **Hero visual:** All MaxPark parking & hardware statuses in a row — in **color** above and **greyscale** below — alongside the Gate Entry Pass (`Offline QR fallback`).
- **One line (max 12 words):** Unified parking & gate statuses so drivers and operators stop misreading availability.
- **Chips:** `Design system` · `[VERIFY: Client / Concept]` · `iOS · Android · Web`

---

## 00 · TL;DR *(Layer 2 · max 80 words · 1 screen)*

**Unified parking and gate statuses across the driver app and operator portal so nobody arrives at a blocked barrier**

*[VERIFY: Exact role & project context — e.g., Client project at [Company] / Concept. System, decisions and testing are mine. Confirm AI assistance if any.]*

| Project | Role | Scope | Timeline | Tools |
| --- | --- | --- | --- | --- |
| MaxPark (Commercial, Admin, Consumer, Residential Web/Mobile, Marketing & Hardware) | `[VERIFY: Lead / Senior Product Designer]` | Tokens, components, 6 digital surfaces + boom barrier/print collateral | `[VERIFY: Exact dates — resolve 2022–2023 vs 2024–Present]` | Figma, Variables, Prototype |

- **Problem:** Drivers and lot operators had to interpret inconsistent availability, booking, and gate-hardware states across mobile and web surfaces.
- **System:** One semantic status model, one `StatusBadge` component (icon + label + color), and offline-safe gate pass tokens across App and Web.
- **Proof:** `[VERIFY: Rung on Evidence Ladder + real result, e.g. "X of Y testers identified blocked/offline lots in greyscale"]`

---

## The One Thread

| Link | MaxPark Thread |
| --- | --- |
| **Problem** | Drivers and operators misread slot availability and gate-offline states across App and Web |
| **Token** | Semantic status tokens named by **meaning** (`status/slot-available`, `status/hardware-offline`), not hue |
| **Component** | `StatusBadge` — icon + label + semantic color, locked so label cannot be omitted |
| **Screen** | Driver `Gate Entry Pass` (offline fallback) & Operator `Live Overview` alert row |
| **Proof** | `[VERIFY: Greyscale / outdoor readability test count + handover test result]` |

---

## 01 · The failure *(max 100 words + 1 visual)*

### Drivers waste time at full or offline gates when availability looks identical to open bays

MaxPark serves two people under stress: **drivers** trying to park quickly (often in outdoor glare or weak underground signal) and **lot operators** managing live barriers, queues, and disputes from a web portal. When slot, reservation, and hardware-offline states look inconsistent or rely on color alone, drivers arrive at unavailable bays and operators miss blocked gates.

- **Given / baseline context:** `[VERIFY: Insert real client/brief evidence, support ticket pattern, or mark as "Observed in existing Figma audit"]`
- **Visual 01:** Old/before driver lot card + operator status row with ambiguous states circled *(caption: "Rebuilt from audit/brief" if reconstructed)*.

---

## 02 · Scope and constraints *(max 80 words)*

### Two platforms, outdoor glare, and underground basements ruled out fragile UI

- **Given:** `[VERIFY: Existing brand colors, hardware/ANPR specs, backend states]`
- **Mine:** `[VERIFY: Token architecture, component library, Driver App & Operator Web flows, prototyping]`
- **Key constraints that shaped the system:**
  1. **Outdoor glare & motion:** Driver screens must read in a glance at high contrast with `48px+` primary targets.
  2. **Underground dead zones:** Gate entry cannot assume live internet connectivity.
  3. **Hardware latency:** ANPR cameras and barriers go offline; both driver and operator need the same honest state.

---

## 03 · The audit *(max 120 words + 1 visual)*

### `[VERIFY: N]` status labels and `[VERIFY: N]` button styles hid one root cause: no shared state model

Before changing visuals, audit every frame in `MaxPark-App-Web` and record exact counts here:
- **Unique status labels found (before → after):** `[VERIFY: e.g., 14 → 6]`
- **Unique button styles found (before → after):** `[VERIFY: e.g., __ → __]`
- **Unique raw colors found (before → after):** `[VERIFY: e.g., __ → __]`
- **Shared cause:** Surfaces evolved separately without a single contract defining what each parking or gate state means to a human.
- **Visual 02:** Inventory wall — all old status chips/buttons on the left, the unified system replacement on the right.

---

## 04 · System principles *(2–3 lines · each rules something out)*

1. **Status never relies on color alone.** Every state pairs icon + label + semantic color — *rules out color-only dots, pins, and table chips.*
2. **One meaning across App, Gate & Web.** A booking or gate state uses the same label everywhere — *rules out surface-specific synonyms.*
3. **Real-world conditions beat minimal aesthetics.** Sunlight contrast, `tabular-nums`, and offline fallback passes come first — *rules out low-contrast grey labels and online-only QR passes.*

---

## 05 · Foundations and tokens *(max 150 words + 2 visuals)*

### Status tokens are named by what the user must do, not by hue

Tokens are structured in three tiers: `01 · Primitives` (raw palette & numeric scales) → `02 · Semantic` (meaning-based tokens with Light/Dark modes) → `03 · Component` (scoped overrides like `gate-pass/qr-quiet-zone`).

- **Naming & why:** Role-first (`status/hardware-offline-fg`). Alternative considered: hue-first (`amber-700`), rejected because dark mode and future brand updates break meaning.
- **One token traced:** `palette/amber/700` → `status/hardware-offline-fg` → `StatusBadge` (`Gate offline` variant) → Driver `Gate Entry Pass` & Operator `Overview` alert strip.
- **Visual 03:** 3-tier token diagram highlighting locked semantic status tokens.
- **Visual 04:** Single token traced from raw value to final App & Web screens.

---

## 06 · One component in depth *(max 150 words + 2–3 visuals)*

### `StatusBadge` cannot be rendered without its icon and label

Chosen because it sits closest to the core failure on every surface.
- **Anatomy:** Leading semantic icon · concise action label · semantic fill/border container (`tabular-nums` when paired with counts/timers).
- **Variants:** `Available` · `Filling fast` · `Reserved` · `Full` · `Overstay` · `Gate offline` × `Compact` / `Standard` × `Light` / `Dark`.
- **States:** Default, Hover (Web), Focus ring, Disabled/Stale, Loading skeleton.
- **Content & a11y rules:** Max 2 words; no truncated labels (`Hug` width, never fixed); `≥ 4.5:1` text contrast; icon + label readable in greyscale and screen readers.
- **Visual 05:** `StatusBadge` anatomy + all 6 states in color & greyscale.
- **Visual 06:** Long-label & dark-mode stress test.
- **Visual 07:** One clean overview image of the remaining core + parking components (`SlotCard`, `MapPin`, `GatePassQR`, `SessionTimer`, `DataTable`).

---

## 07 · Key decisions *(3 blocks · max 80 words each)*

### Decision 1 *(Type C required — merged/removed states)*
- **Decision:** Collapsed legacy labels into 6 mutually exclusive parking & gate states (`Available`, `Filling fast`, `Reserved`, `Full`, `Overstay`, `Gate offline`).
- **Options:** Keep all existing labels · Recolor only · Merge into 6 action-based states.
- **Why:** Users cannot act on internal backend synonyms when driving toward a gate.
- **Evidence:** `[VERIFY: Audit count + greyscale scan comparison]`
- **Trade-off:** Operators lose granular sub-states inside the table row (moved to row detail drawer).
- **Who it affects:** Drivers scan faster; engineers maintain one enum across API, App, and Web.

### Decision 2 *(Locked / omitted rule)*
- **Decision:** Locked `StatusBadge` so label and icon are mandatory — squads cannot render color-only pills.
- **Options:** Color only · Color + optional icon · Mandatory icon + label + color.
- **Why:** Color-only indicators fail in sunlight glare and for color-blind users.
- **Evidence:** `[VERIFY: Greyscale / CVD simulation result]`
- **Trade-off:** Slightly wider table columns on Web (1 secondary column moved to detail view).
- **Who it affects:** Designers and frontend engineers cannot ship ambiguous badges.

### Decision 3 *(Borrowed from Type F — conditions)*
- **Decision:** Cached `GatePassQR` offline with a high-contrast white quiet zone and visible backup code.
- **Options:** Live-only QR · Cached QR only · Cached QR + plain backup code + offline notice.
- **Why:** Basement garages regularly drop mobile signal right at the barrier.
- **Evidence:** `[VERIFY: Offline walkthrough / user test feedback]`
- **Trade-off:** Extra local caching logic for mobile engineering.
- **Who it affects:** Drivers avoid blocked exits; support gets fewer stuck-gate calls.

---

## 08 · The system in use *(4–6 annotated screens)*

### One booking-to-exit journey built strictly from system parts — including an offline gate

- **Screens (`04`):** `02.01 Map Discovery` → `02.04 Lot Detail & Total Price` → `03.02 Booking Confirmed` → `03.04 Gate Entry Pass (Offline QR fallback)` → `WEB 05.02 Operator Hardware Alert`.
- **Visuals 08–12:** Annotated screens outlining which system component powers each region, highlighting the hard edge case (**lost signal / ANPR offline at gate**).

---

## 09 · Proof *(max 100 words · real numbers only)*

### `[VERIFY: Claim headline summarizing real test outcome]`

- **Evidence Ladder Rung:** `[VERIFY: e.g., Rung 4 (stress test) / Rung 2 (handover test) / Rung 1 (old vs new test)]`
- **What I tested:** `[VERIFY: Who, how many (e.g., "5 drivers" not "100%"), exact task, and exact counts]`
- **What failed & what I changed:** `[VERIFY: Include at least ONE real failure found in contrast, greyscale, or testing and how you fixed it]`
- **If it shipped, I'd track (Target):** Gate-entry failure rate, time-to-confirm booking, manual barrier overrides, and support tickets for misread slots.

---

## 10 · Handover and reflection *(max 100 words · 2–3 points)*

### Built to survive new lots, teams, and hardware failures

- **How someone extends it:** Follow `docs/05-governance-and-handoff.md` — add new states only through the 3-tier semantic collection, verify greyscale + `≥ 4.5:1` contrast, and update the `StatusBadge` spec.
- **What I'd do differently:** `[VERIFY: Honest retrospective — e.g., involve gate hardware engineers earlier / start from semantic naming before drawing screens]`

---

## Links
- **System file (Figma):** `[ADD PUBLIC VIEW LINK after cleanup]`
- **Docs repo:** `maxpark/docs/`
- **Prototype:** `[ADD LINK]`
