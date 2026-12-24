# Design System Case Study Playbook — Complete Markdown Reference

> **Source:** *The Design System Case Study Playbook* (Interface Anatomy · Student guide · Part 3, Molades · December 2026)  
> **Purpose:** Claude- and Git-compatible Markdown reference capturing every single rule, structure, story type, matrix, checklist, and template from the playbook HTML.

---

## 1. The One Rule of This Guide

**Follow one thread:**

```text
Problem → Token → Component → Screen → Proof
```

Anyone can show a button sheet. A thread shows that a small choice in your foundations fixed something a user felt — the hardest part of system work to fake.

| Dimension | Core Case Study (Part 2) | Design System Case Study (Part 3) |
| --- | --- | --- |
| **The user** | The person using the product | That person, **plus** the designers and engineers using your system |
| **The turning point** | A research insight | A pattern in the audit: the same failure on many screens |
| **The hero** | The final design | The mess and what replaced it, or one part working everywhere |
| **The proof** | A metric moved | The system held up under stress, and someone else could use it |
| **Length** | 900–1,500 words, 8–12 visuals | **900–1,400 words, 10–14 visuals** |

---

## 2. Converting a Submission to a Portfolio Story

| You Have / Submitted | Goes in Section | Show | Leave Out or Link |
| --- | --- | --- | --- |
| Problem statement & before state | `01 Failure`, `03 Audit` | The failure in one line; broken screen annotated | Full brief copied in |
| Foundations | `05 Foundations` | The 2–3 that fix the problem | Every scale (link Figma file) |
| Token file | `05 Foundations` | 1 diagram + 1 token traced raw → meaning → use | Raw variables panel screenshots |
| 15 mandatory components | `06 Deep dive` | 1 component in depth + 1 overview image of rest | 15 equal sections |
| Journeys | `08 In use` | 1 journey built only from system parts | Every journey screen by screen |
| Accessibility report | `09 Proof` | What passed, what failed, what you fixed | Raw report (link it) |
| Decision log (5 decisions) | `07 Decisions` | Best 3 rewritten as Decision Blocks | Other 2 (keep for interview) |
| Stretch goal | `07` or `09` | Use as strongest decision or stress test | Separate "bonus" section at end |

---

## 3. Honest Claims — The Three Number Buckets

1. **Given** *(from the brief / client context)* — e.g., `"The brief describes a 58% drop-off at KYC."`
2. **Measured** *(yours — real counts, contrast checks, stress tests, real people)* — e.g., `"4 of 5 testers found the risk level without help."`
3. **Target** *(needs a live launch)* — e.g., `"If this shipped, I'd track KYC completion. The target is 60%."`

- Put an explicit context line under the title (e.g., for concept briefs: *"Concept project. Brief by Molades; the company is fictional. System, decisions and testing are mine."*).
- If you rebuilt a "before" screen from a brief, caption it **"Rebuilt from the brief"**.
- If AI generated any part, state what it made and what you decided.
- **No number at all beats an invented one.**

---

## 4. Four Layers, Four Readers

| Layer | Reader | Read Time | What Goes There |
| --- | --- | --- | --- |
| **Layer 1 · Portfolio card** | Recruiter | `5 sec` | Hero image, 1 line on what the system fixed (max 12 words), chips: `Design system · [Real/Concept] · platform` |
| **Layer 2 · TL;DR block** | Hiring manager | `60 sec` | Headline, context row (`Brief · Role · Scope · Timeline · Tools`), Problem / System / Proof (**max 80 words**) |
| **Layer 3 · Full story** | Design lead | `5–10 min` | 10 sections (`01`–`10`), 1 thread, 1 component in depth, 3 decision blocks |
| **Layer 4 · The system itself** | Systems lead | `15 min` | Linked Figma library/docs — clean variants, states, and bindings |

---

## 5. The Skim Test — Headings Are Claims

Read **only** your headings and captions top to bottom. If they tell the whole story, you pass.
- **Fails (parts list):** *About the company · Colours · Typography · Components · Accessibility · Final screens*
- **Passes (story):** *Riders mark the wrong order delivered because the button sits where the thumb rests · Six screens put a permanent action next to a harmless one · Spacing became a safety rule...*
- Keep the section name as a small label above each claim heading.

---

## 6. Eleven-Part Anatomy (`00` TL;DR + `01`–`10`)

| # | Section | What It Must Do | Budget |
| --- | --- | --- | --- |
| `00` | **TL;DR block** | Hero image, claim headline, context row, Problem / System / Proof, honest context line | Max 80 words · 1 screen |
| `01` | **The failure** | Company/context, who gets hurt, the 1 failure the system fixes, attributed baseline | Max 100 words + 1 visual |
| `02` | **Scope & constraints** | Given vs Mine; 2–3 constraints that shaped the system most | Max 80 words |
| `03` | **The audit** | Count what's duplicated/unclear/broken, group by **shared cause** | Max 120 words + 1 visual |
| `04` | **System principles** | 2–3 rules that settle arguments — **each rules something out** | 2–3 lines |
| `05` | **Foundations & tokens** | 2–3 foundations carrying the fix; tier diagram; naming rationale (+ 1 alternative); **1 token traced raw → meaning → use** | Max 150 words + 2 visuals |
| `06` | **One component in depth** | Component closest to the problem: anatomy, variants, all states, content rules, a11y + 1 overview image of rest | Max 150 words + 2–3 visuals |
| `07` | **Key decisions** | Best 3 from decision log in fixed 6-field blocks (at least 1 left out or locked + story type's required decision) | 3 blocks · max 80 words each |
| `08` | **The system in use** | 1 journey built only from system parts, parts labelled, + at least 1 hard edge case | 4–6 annotated screens |
| `09` | **Proof** | What you tested, how, what happened, **something that failed**, Evidence Ladder rung named | Max 100 words · real numbers only |
| `10` | **Handover & reflection** | How someone extends/challenges it + what you'd change | Max 100 words · 2–3 points |

---

## 7. Reusable Formats

### The Thread (Use Once)
`Problem` → `Token` → `Component` → `Screen` → `Proof`

### The Decision Block (Use Three Times)
- **Decision:** `[What you chose]`
- **Options:** `[Option A · Option B · Option C]`
- **Why:** `[Root cause / constraint / goal]`
- **Evidence:** `[Test, count, or greyscale/stress check]`
- **Trade-off:** `[What you lost or accepted]`
- **Who it affects:** `[Users, other designers, engineers]`

---

## 8. Six Story Types & Section Weights

| Type | Name | What It Proves | Required Decision | Hero Visual | Main Trap |
| --- | --- | --- | --- | --- | --- |
| **A** | One system from many | Cut duplication, decide what survives, plan migration | What you deliberately left different, and why merging hurt | Inventory wall (old left, replacement right) | Showing tidy library without the mess it replaced |
| **B** | One system, many brands | Architecture: shared vs themable vs locked | Where you drew locked vs themable line & who can move it | 1 screen in 3 themes side by side | Only hand-picked nice themes — show a hostile color |
| **C** | Status people can't misread | Messy states → clear model → tokens & components | Which states you merged/removed & what users lose | All statuses in a row: color + greyscale | Recoloring 14 messy badges without fixing the model |
| **D** | Trust and tone | Turn feeling into enforceable rules | What you gave up to change the tone | Before/after at the moment trust matters most | "Feels more premium" — use testers' words |
| **E** | Readable by everyone | Build a11y & language into foundations | Which part of brand/layout you changed for access | Hardest setting (200% text, longest script, CVD sim) | Contrast-checker screenshot with no working task |
| **F** | Built for the conditions | Turn physical/work setting into sizes, contrast, spacing, density | What you made bigger, slower, or denser than normal | Key screen in its real setting | Clean mockups on a grey background |

### Section Weights (`●●●` Heavy · `●●○` Standard · `●○○` Light)

| Type | Failure | Audit | Principles | Foundations | Deep Dive | Decisions | In Use | Proof |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A · One from many** | ●●○ | ●●● | ●○○ | ●●○ | ●●○ | ●●● | ●●● | ●●● |
| **B · Many brands** | ●●○ | ●○○ | ●●○ | ●●● | ●●○ | ●●● | ●●● | ●●● |
| **C · Status clarity** | ●●● | ●●○ | ●●○ | ●●○ | ●●● | ●●● | ●●○ | ●●● |
| **D · Trust & tone** | ●●● | ●●○ | ●●● | ●●● | ●●○ | ●●○ | ●●● | ●●○ |
| **E · Readable by all** | ●●● | ●●○ | ●○○ | ●●● | ●●● | ●●○ | ●●○ | ●●● |
| **F · Conditions** | ●●● | ●○○ | ●●○ | ●●● | ●●● | ●●○ | ●●● | ●●● |

---

## 9. Evidence Ladder (Without a Launch)

1. Old vs new, tested with real people on the same tasks *(Strongest)*
2. **Handover test:** someone else builds one new screen from your library *(Strong)*
3. New version tested with people *(Good)*
4. Stress test: new theme, longest script, 200% text, greyscale *(Good)*
5. Counts from your own files: contrast passes, duplicates removed *(Fair)*
6. Review by a mentor, engineer, or systems designer *(Weak)*
7. "What I would measure, and how" *(Minimum)*

**Rules for numbers:** Say who tested, how many, and what task. Use `"4 of 5 people"`, not `"80% of users"`. Count duplicates the same way before and after. Label rebuilt "before" screens. Report one thing that failed.

---

## 10. Visuals & 20-Minute Interview Flow

- **Earns its place:** Mess left vs replacement right · 1 token traced raw → screen · 1 component with all states · annotated screen with system parts outlined · 3 themes/scripts/sizes · greyscale/CVD sim · ugliest edge case · do/don't pair.
- **Padding (cut):** Full 50–900 ramps · huge "Aa" specimens · icon grids · Figma variables panel screenshots · atomic design diagrams · random bento collages · spacing boxes · tilted phones on gradients.
- **Caption test:** Never name the image — **say what to notice**.
- **20-minute interview timing:** `2 min` Failure → `3 min` Audit → `8 min` Thread + 2 decisions → `4 min` Proof (what held, what broke, what you fixed) → `3 min` Reflection.

---

## 11. Pre-Ship Checklist (`0 / 17`)

- [ ] 1. TL;DR block fits one screen and is under 80 words
- [ ] 2. The headline says what the system fixed, not how big it is
- [ ] 3. The project context/status (Real / Client / Concept) is labelled near the title
- [ ] 4. Every number is clearly `Given`, `Measured`, or `Target`
- [ ] 5. The failure is stated before any token or component
- [ ] 6. The audit has counts and names a shared cause
- [ ] 7. Each principle rules something out
- [ ] 8. One thread runs from Problem → Token → Component → Screen → Proof
- [ ] 9. One component is shown in depth, with every state
- [ ] 10. Three decision blocks, each with a trade-off
- [ ] 11. Story type's required decision is one of the three
- [ ] 12. One journey is shown with its system parts labelled
- [ ] 13. At least one hard edge case is shown
- [ ] 14. Proof names its rung on the Evidence Ladder and includes something that failed
- [ ] 15. Headings and captions alone tell the story (skim test)
- [ ] 16. The linked system file is clean and opens for anyone
- [ ] 17. Under 1,400 words, with 10–14 visuals
