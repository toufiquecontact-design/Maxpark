# 03 · MaxPark User Flows, Swimlanes & Edge Cases

> Use this structure for Figma pages `02.1`–`02.4`. Separate **Driver App** and **Operator Web** clearly, and always map **system/hardware handoffs** so engineering catches failure states before building.

---

## 1. Connector Legend (Place on Every Flow Page)

- **Solid dark arrow:** Happy path
- **Amber dashed arrow:** Alternate / user correction path
- **Red dashed arrow:** Error / timeout / offline / hardware failure fallback

---

## 2. Driver App Core Flow (`02.2 · Swimlane`)

Swimlanes: **`Driver` | `Mobile App` | `Backend / Payment` | `Gate Hardware / ANPR`**

1. **Discover:** Location permission (or manual search) → Map + list of lots with live `StatusBadge` and upfront total price.
2. **Select & Configure:** Choose lot → Pick vehicle/plate → Select entry time & duration → Review total price breakdown (no hidden fee surprise).
3. **Reserve & Pay:** Confirm → Payment processing → Booking confirmed → Generate QR pass + sync plate to ANPR whitelist.
4. **Arrive & Enter:** Gate camera reads plate (auto-open) **OR** driver scans offline-cached QR pass.
5. **Active Session:** Live `SessionTimer` → Grace period warning → One-tap **Extend session** option.
6. **Exit & Receipt:** Gate opens on exit → Final settlement (if overstay) → Digital receipt + history.

---

## 3. Operator Web Core Flow (`02.3 · Swimlane`)

Swimlanes: **`Operator / Manager` | `Web Portal` | `Backend / Billing` | `Site Hardware`**

1. **Monitor Overview:** Live occupancy across sites, revenue snapshot, active hardware/ANPR alerts (`status/hardware-offline`).
2. **Lot & Pricing Config:** Edit bay counts, reserved quotas, dynamic/tiered hourly rules, grace window.
3. **Live Gate & Override:** View camera/ANPR feed status, misread plate queue, one-click audited manual barrier open.
4. **Bookings, Disputes & Refunds:** Search by plate/booking ID, inspect entry/exit timestamps, issue partial/full refund with reason log.
5. **Shift Reports:** Export occupancy, peak utilization, revenue, and downtime logs.

---

## 4. Mandatory Edge Cases (`02.4 · Edge Cases & System Map`)

| # | Edge Case | Trigger | Required UX Fallback |
| --- | --- | --- | --- |
| 1 | **Slot sold out mid-checkout** | Inventory drops to `0` before payment completes | Hold warning + instant 1-tap swap to nearest available lot with price delta shown |
| 2 | **Underground / no signal** | Lost network inside basement garage | Pre-cached QR pass + last synced booking details + clear `Offline — cached pass still valid` status |
| 3 | **Payment pending / double charge** | Gateway timeout during reserve | Clear pending state (no blind retry button), auto-reconcile banner, support ticket ID |
| 4 | **ANPR plate misread / gate stuck** | Camera fails to match plate or barrier offline | Fallback QR scan prompt + manual override request / call gate attendant CTA |
| 5 | **Grace expiry & overstay** | Driver stays past booked end time | Proactive warning before expiry + 1-tap extend + transparent overstay fee calc |
| 6 | **GPS denied or inaccurate** | Location permission off / indoor drift | Immediate address/landmark search input + recent/favorite lots |
| 7 | **Refund / cancelled booking** | User cancels inside/outside window | Clear refund amount & timeline before confirming cancellation |
