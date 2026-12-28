# Portfolio Project Mapping — Playbook Story Types (A–F)

Applies the **Design System Case Study Playbook** across all 6 projects currently in `toufique-portfolio/app/projects/`. Zero metrics are fabricated here — fill every count only from verified files and real tests.

| Priority | Project | Primary Story Type | Borrow From | Core Thread (`Problem → Token → Component → Screen → Proof`) | Suggested Deep-Dive Component | Required Decision to Show | Best Proof Without Live Launch |
| :---: | --- | --- | --- | --- | --- | --- | --- |
| **1** | **MaxPark / EasyParkAI** | **Type C** *(Status people can't misread)* | **Type F** *(Conditions)* | Misread slot/gate state → `status/hardware-offline` → `StatusBadge` (icon+label+color) → Offline `GatePassQR` & Operator alert → Greyscale scan test | `StatusBadge` | Which states you merged/removed & what operators lose | Greyscale test + offline edge-case walkthrough + handover test |
| **2** | **SocioSports** | **Type A** *(One system from many / flow consolidation)* | **Type E** *(Readable by all)* | Multi-screen onboarding clutter → spacing/type hierarchy tokens → unified step/action card → reduced onboarding flow → old vs new task test | `OnboardingStepCard` / primary action bar | What you deliberately kept separate vs merged | Count of duplicate patterns before/after + 5-person task test |
| **3** | **Medispa** *(note: check if also referred to as `Medispine`)* | **Type C** *(Status people can't misread)* | **Type A** *(Multi-module SaaS)* | Confusing clinic booking/billing states → semantic appointment tokens → `AppointmentStatusPill` → multi-module schedule table → greyscale staff scan | `AppointmentStatusPill` / schedule slot | Which legacy statuses were collapsed & trade-off for clinic staff | Table scan test in greyscale + handover test with 1 new clinic modal |
| **4** | **CloudZenia** | **Type D** *(Trust and tone)* | **Type E** *(Readable & contrast)* | Generic B2B marketing feel → surface/type/accent rules → `CaseStudyCard` / proof band → service landing page → 5-second word test | `CaseStudyCard` | What playful/decorative detail you gave up for B2B credibility | 5-second test (count brand-attribute matches) + Lighthouse audit (`Target` vs `Measured`) |
| **5** | **Clinic Pix** | **Type F** *(Built for the conditions)* | **Type E** *(Accessibility)* | Fast clinical capture under time pressure → hit-target/spacing/contrast tokens → `CaptureActionBar` → visit documentation flow → one-handed error test | `CaptureActionBar` | What you made bigger/slower than normal guidelines for accuracy | One-handed capture test + contrast/touch-target audit counts |
| **6** | **BoostInOrbit** | **Type B** *(One system, many modules/roles)* | **Type A** *(Consolidating 30+ admin modules)* | Repeated admin tables/forms across modules → 3-tier tokens (locked vs configurable) → shared `ModuleDataTable` → admin flow → adding 1 new module with 0 component changes | `ModuleDataTable` | Where you drew the line between locked core & configurable module parts | Timed test building 1 new admin module from library |

---

## Pre-Publish Rule for Existing Portfolio Pages

Before publishing any of these 6 case studies on `toufique-portfolio`:
1. Resolve every unverified metric flagged in `toufique-portfolio/research/portfolio/phase-03/portfolio-content-gap-analysis.md`.
2. Re-tag each remaining number as **Given**, **Measured**, or **Target**.
3. Run the **17-item Playbook Checklist** in [00-playbook-reference.md](./00-playbook-reference.md).
