# 06 · Live Figma Audit — `MaxPark-App_Web` (`BTSDiMUyeNvDvPndw8l4pZ`)

> **Inspected:** 2026-12-24 via Figma MCP (`get_metadata`)  
> **Source File:** `MaxPark-App_Web---Partial-file-saved-24-12-2026` (`BTSDiMUyeNvDvPndw8l4pZ`, 102 top-level pages / separator entries)  
> **Note:** This is a **partial saved copy** (`24-12-2026`). Every page name, node ID, and count below comes directly from Figma MCP output — zero guesses.

---

## 1. Verified Platforms & Product Surfaces Found in the File

MaxPark is **far larger than 2 apps** — it spans **6 digital product surfaces** plus **hardware & full B2B brand collateral**:

| Category | Verified Figma Pages (Node IDs) | Notes |
| --- | --- | --- |
| **Commercial Dashboard (Web)** | `0:1` Commercial Dashboard Design · `1:3` Commercial Dashboard Final (`8` top-level items, `2,368` nodes: `Navigation Bar Flow`, `Login Flow`, `Dashboard Flow`) | Split across draft vs final |
| **Admin Panel (Web)** | `4617:6101` Admin Panel Design | Separate top-level surface |
| **Consumer Mobile App** | `1416:1380` Consumer MaxPark Mobile Designs · `1416:1381` Consumer MaxPark Mobile 2025 (`54` top-level items, `1,413` nodes, `14` loose images, `11` generic names) · `11576:7616` AI prompt exploration page | Duplicate generations mixed at top |
| **Residential Solution (Web)** | `1278:1117` Residential Solution Web App | Separate product line |
| **Residential Solution (Mobile)** | `10936:3335` Residential Solution Mobile App (`51` top-level items, `7,331` nodes, `14` sections) | Contains raw prompt frame names + inline feature list note |
| **Marketing Web & Store Assets** | `1278:1119` MaxPark Website Design · `9713:42707` App Store Assets | Public acquisition surfaces |
| **Hardware & Print / Sales Collateral** | `8775:120` Boom Barrier Designs · `6342:36870` Maxpark Sticker · `7870:38695` Maxpark ID Cards · `1:4` Logo · `1:6` Letter Head · `1278:1116` Quotation Format · `1278:1118` DPR · `1278:1120` Social Media · `7546:50014` Brochure Design · `6341:36121` Visiting Cards · `11812:432` Sales Pitch Deck · `10745:889` Proposal Design | Should move into a separate **MaxPark — Brand & Hardware Collateral** file |

---

## 2. Verified Design System & Hygiene Issues

1. **Fragmented / Empty Imported Library Skeleton:**
   - The file carries a large imported component-page hierarchy (`2703:341` `02. Foundation` through `2703:414` `↳ Time Picker`, plus `2703:416` `04. Misc`).
   - Sampled pages **`2703:344` (`↳ Colors`)** and **`2703:361` (`↳ Badge`)** are **completely empty** (`0 × 0`).
2. **Loose `Components` Page (`7866:6640`):**
   - Only **1 component set**: `Bottom Nav` (`1450:2690`) with **misspelled/default variant names**: `Property 1=Varient 1`, `Property 1=Varient 2`, `Property 1=Variant3`, `Property 1=Variant4`, `Property 1=Variant5`.
   - **1 unnamed icon wrapper**: `Frame 1410125657` containing `Frame 1410125559`, `Frame 1410125564`, `Group 1171274932`, `Group 1171274931` (loose nav icons: `bookmark`, `bookmark_heart`, `search`, `data_loss_prevention`, `swap_driving_apps`, `face`).
   - **1 loose raster image**: `image 1` (`277 × 492`).
3. **Unconsolidated `✨ Sticker sheet` (`12041:8907`):**
   - Contains `43` top-level frames (`314` nodes) mixing product components (`Action Pop Group`, `Warning/Error Pop-Ups Group`, `Time Picker Group`, `Menu 1–5 Group`, `ic_loc Group`) with `Play Store Hosting Files Group` (`1104 × 6201`).
4. **Stray, Empty & Raw-Prompt Pages:**
   - **`11764:50458` (`Page 103`)** — completely empty default page.
   - **`1:5` (`Old Version`)** — archive sitting near the top of the file.
   - **`11576:7616`** — raw AI prompt string pasted as a page name (`"Design a modern consumer parking app home screen inspired by Ather mobile app dashboard..."`).
   - Raw AI prompt strings also used as frame names inside `10936:3335` (`Residential Solution Mobile App`): e.g. `Design a mobile screen showing today's entry and exit logs...`, `Design a control screen for security to open_close barricades...`, `Design a visitor entry form...`.
5. **Inconsistent Naming & Separators:**
   - Trailing spaces in page names: `Commercial Dashboard Design `, `MaxPark Website Design `, `Social Media `, `Sales Pitch Deck `.
   - Three different separator conventions mixed (`––––`, `----`, `❖` / `↳`).
   - Cover / Thumbnail (`2703:417` `↳ File Thumbnail`) is buried near the bottom instead of at position `00.1`.
6. **Missing Executive & Strategy Pages:**
   - Zero `Start Here / Index`, `Product Brief`, `Competitor Analysis`, `User Research & Insights`, `Decisions & Trade-offs`, `IA`, or `Edge Cases` pages.

---

## 3. Concrete Node-by-Node Cleanup Plan

1. **Split into 2 Figma files (high impact):**
   - **File 1 — `MaxPark — Product & Design System`** (Commercial, Admin, Consumer, Residential Web/Mobile, Website, Foundations, Components, Research, Flows).
   - **File 2 — `MaxPark — Brand, Print & Hardware`** (`1:4` Logo, `1:6` Letter Head, `1278:1116` Quotation, `1278:1118` DPR, `1278:1120` Social Media, `7546:50014` Brochure, `6341:36121` Visiting Cards, `11812:432` Sales Pitch Deck, `6342:36870` Sticker, `7870:38695` ID Cards, `8775:120` Boom Barrier Designs, `10745:889` Proposal Design, `9713:42707` App Store Assets).
2. **Delete empty junk & move old drafts:**
   - Delete `11764:50458` (`Page 103`) and any confirmed empty `2703:*` template pages (like `2703:344` `↳ Colors` & `2703:361` `↳ Badge` until rebuilt).
   - Move `1:5` (`Old Version`), `0:1` (draft Commercial Dashboard), `1416:1380` (older Consumer Mobile), and `11576:7616` (rename to `🚧 Exploration — Bento Home Concept`) into `06 · WIP` or `99 · Archive`.
3. **Fix `Components` (`7866:6640`) & `✨ Sticker sheet` (`12041:8907`):**
   - Rename `Bottom Nav` variants from `Property 1=Varient 1..5` to meaningful tab names (e.g. `Active=Home | Search | Activity | Pass | Profile`).
   - Rename `Frame 1410125657` and remove loose `image 1`.
   - Move `Action Pop Group`, `Warning/Error Pop-Ups Group`, `Time Picker Group`, and `Menu 1–5` out of `✨ Sticker sheet` into proper `03 · Components` pages; move `Play Store Hosting Files Group` to `App Store Assets`.
4. **Clean `10936:3335` (`Residential Solution Mobile App`) & `1416:1381` (`Consumer MaxPark Mobile 2025`):**
   - Rename all AI-prompt frame names to `[Platform] · [Flow#].[Screen#] · [Screen Name] · [State]`.
   - Remove/archive the `14` loose screenshots (`image 1`, `image 2`, etc.) and `11` generic `Frame` / `Card` layers sitting directly on the canvas outside Sections.
   - Move the inline text note (`1. Add Resident --> ... 8. Login/logout`) into a proper Section Brief card.
5. **Promote `File Thumbnail` (`2703:417`) to `00.1 · Cover`**, add `00.2 · Start Here`, and add `01 · Strategy & Research` (`Brief`, `Competitor Analysis`, `User Research`, `Decisions & Trade-offs`).
