# ERRORS.md — Self-Healing Error & Fix Ledger

> **Rule for AI / Claude / Antigravity:** Whenever any tool, build, Git, Figma API, Python, or OS error occurs, **check this file first** for an immediate solution, apply the fix automatically, and **append any newly encountered error + verified fix** before finishing.

---

## 1. Figma Plugin API & MCP (`use_figma` / `figma_figma`)

### E01 · Unicode / Emoji Glyphs Render as Blank Boxes in `Inter` (`⏱`, `⚡`)
- **Symptom:** `textNode.characters = "⏱"` or `"⚡"` renders invisible/blank in Figma `Inter` font.
- **Root Cause:** `Inter` lacks those emoji/symbol glyphs in Figma's font subset.
- **Instant Auto-Fix:** Use `figma.createNodeFromSvg(svgString)` with explicit `width` and `height` attributes, `resize(12, 12)`, and bind strokes/fills via `figma.variables.setBoundVariableForPaint(...)`.

### E02 · `Setting figma.currentPage is not supported`
- **Symptom:** Assigning `figma.currentPage = targetPage` throws synchronously.
- **Instant Auto-Fix:** Always use `await figma.setCurrentPageAsync(page)` and switch pages **at most once per `use_figma` call** (fan multi-page work into separate calls).

### E03 · `Cannot write to node with unloaded font` (e.g. `"SemiBold"` vs `"Semi Bold"`)
- **Symptom:** Writing `.characters`, appending text, or binding font variables throws because font style string doesn't match Figma's exact name (`Inter` uses `"Semi Bold"` with space; `Poppins` uses `"SemiBold"` without space).
- **Instant Auto-Fix:** Run `await figma.listAvailableFontsAsync()` if unsure, and `await Promise.all([...].map(f => figma.loadFontAsync(f)))` before any mutation.

### E04 · `layoutSizingHorizontal/Vertical` Rejects `'HUG'` or `'FILL'`
- **Symptom:** `FILL can only be set on children of auto-layout frames` or `Expected 'FIXED' | 'AUTO', received 'FILL'`.
- **Root Cause:** Crossed enums (`layoutSizing*` uses `'FIXED'|'HUG'|'FILL'`; `primaryAxisSizingMode`/`counterAxisSizingMode` uses `'FIXED'|'AUTO'`), or `FILL` was set before `parent.appendChild(child)`, or `resize()` reset sizing modes back to `'FIXED'`.
- **Instant Auto-Fix:**
  1. Call `parent.appendChild(child)` **before** `child.layoutSizingHorizontal = 'FILL'`.
  2. Call `node.resize(w, h)` **before** setting `layoutSizing*`.
  3. For wrapping text, set `textAutoResize = 'HEIGHT'` + `resize(width, h)` (never `FILL` on `WIDTH_AND_HEIGHT`).

### E05 · `componentPropertyDefinitions` Fails on Variant Child
- **Symptom:** Reading `componentPropertyDefinitions` on a `COMPONENT` inside a `COMPONENT_SET` throws.
- **Instant Auto-Fix:** Narrow owner first: `const asset = node.parent?.type === "COMPONENT_SET" ? node.parent : node;`

### E06 · `Figma could not access the requested file`
- **Symptom:** `create_session` / `get_metadata` fails with access denied.
- **Instant Auto-Fix:** Run `whoami` to verify the active Figma account email, stop retrying that `fileKey`, and ask the user to share the file with that email (or switch account).

---

## 2. Git & GitHub

### E07 · `git push` Rejected (`fetch first` / unrelated histories after GitHub `Add README: On`)
- **Symptom:** `! [rejected] main -> main (fetch first)` on first push to a newly created GitHub repo.
- **Instant Auto-Fix:**
  ```bash
  git fetch origin
  git merge origin/main --allow-unrelated-histories -X ours --no-edit -m "chore: integrate GitHub initial commit"
  git push -u origin main
  ```

---

## 3. Next.js, Node.js, Python & macOS Sandbox

### E08 · macOS iCloud Drive `compressed,dataless` / `os error 81` (`ENEEDAUTH`) / `ETIMEDOUT`
- **Symptom:** Node/Next.js fails reading `.env.local` or `node_modules` inside `~/Documents/...` with `Unknown system error -81` or `Need authenticator (os error 81)`.
- **Root Cause:** macOS iCloud "Optimize Mac Storage" evicted local file data blocks while FileProvider needs re-auth.
- **Instant Auto-Fix:** Check flags via `ls -lO <path>`. Instruct user to click **Keep Downloaded** in Finder (or move active code repos out of iCloud-synced `~/Documents/` to `~/Projects/`).

### E09 · Next.js 16 Turbopack Rejects Symlinked `node_modules`
- **Symptom:** `Error: Could not find the Next.js package` / `files outside of the workspace root are not compiled`.
- **Instant Auto-Fix:** Remove the symlink and run `npm --prefix "<dir>" ci --prefer-offline` so `node_modules` is material inside the worktree.

### E10 · Python 3.9 `TypeError: unsupported operand type(s) for |: 'type' and 'NoneType'`
- **Symptom:** System `python3` (3.9 on macOS) fails on `str | None` type hints or `\"` inside f-string `{...}` expressions.
- **Instant Auto-Fix:** Add `from __future__ import annotations` on line 2, and avoid backslashes inside f-string `{...}` expressions.

### E11 · `tsconfig.json` Path Alias Mismatch (`@/*`)
- **Symptom:** `Module not found: Can't resolve '@/app/...'`.
- **Instant Auto-Fix:** Check `tsconfig.json` `"paths"` first (`"./app/*"` vs `"./*"`) and match import prefixes (`@/components/...` vs `@/app/components/...`).
