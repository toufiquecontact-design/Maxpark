# 05 · Governance, Versioning & Dev Handoff

> Makes `MaxPark-App-Web` pass **Layer 4** of the Design System Case Study Playbook — when a Systems Lead or Engineer opens your Figma file for 15 minutes to inspect whether it is genuinely real and usable.

---

## 1. Status Legend (Put on `00.2 · Start Here & Index`)

- `✅ Ready for Dev` — Approved copy, all states present, bound to tokens, annotated edge cases.
- `🚧 WIP` — Active exploration; do **not** implement.
- `🧪 Testing` — Under usability or handover test.
- `🗄️ Archived` — Superseded or rejected; kept for history and decision evidence.

---

## 2. Contribution & Change Workflow

1. **Explore** inside `06 · Work in Progress` or a Figma Branch (`feat/<short-name>`).
2. **Critique** against the 3 System Principles (`docs/02-design-system-spec.md`) before proposing a new token or component variant.
3. **Promote** only when all states exist (`Default`, `Hover`, `Pressed`, `Focus`, `Disabled`, `Loading`, `Error`) and strings survive long-label stress tests.
4. **Version & Log:** Record every breaking token or component change in a compact changelog on `00.2` (`Date · Version · What changed · Who is affected`).
5. **Deprecate safely:** Never delete a used component — mark it `[DEPRECATED]` and point to its replacement.

---

## 3. Pre-Handoff QA Checklist (Run Before Moving to `04 · Ready for Dev`)

- [ ] No raw hex values or detached component instances on `04` screens (bound to semantic tokens)
- [ ] Every status uses **icon + label + color** (passes greyscale inspection)
- [ ] Text contrast checked against WCAG 2.1 AA (`≥ 4.5:1` body, `≥ 3:1` UI boundaries)
- [ ] Primary mobile touch targets `≥ 44×44px` (`48px+` on gate/booking actions)
- [ ] Tabular numerals enabled on prices, timers, counts, and plates
- [ ] Empty, loading, error, offline, and hardware-down states included
- [ ] Long real-world strings tested (no clipped buttons, cards, or table cells)
- [ ] Screen and layer names follow `docs/01-figma-reorganization-plan.md`
- [ ] Prototype links tested with zero dead ends
- [ ] Public view link opens cleanly without requesting access (verify before putting it in your portfolio!)
