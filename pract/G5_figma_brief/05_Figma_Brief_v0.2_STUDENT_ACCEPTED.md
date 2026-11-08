# Mini Issue Tracker — Figma Design Implementation Brief v0.2 (STUDENT-ACCEPTED)

**Document ID:** `05_Figma_Brief_v0.2_STUDENT_ACCEPTED.md`  
**Status:** **ACCEPTED BY STUDENT FOR EDUCATIONAL WIREFRAME DRAFTING; INDEPENDENT COURSE REVIEW NOT RECORDED**  
**Decision date:** 08 November 2026.  
**Decision maker's role:** Sole student-developer / individual project author — **Єлизавета Кметик**.  
**Decision record:** Student explicitly accepted D-01–D-08 and Q-03a, Q-03b, Q-04a, Q-06a in conversation on this date.  
**Scope of permission:** The student may use this version to create and review **preliminary editable low-fidelity wireframes** for their own coursework. This is **not** instructor approval or an independent Control B review. Do not claim that a final approved F1 deliverable exists until the required course review is completed.  
**Provenance note:** Older sections inherited from v0.1 may still use `PROVISIONAL` to label previously unsettled design assumptions. Those choices have now been **accepted by the student**, but **not independently verified/approved**. Source business requirements do not change.

**Authority and version order:**

1. `SD_Spec(1).docx` (S1) — source of product requirements and business rules; §8 defines the Release MVP.
2. `UX/UI Design Input Pack v0.2` (G1) — checked source extraction, 33 acceptance criteria and Q-ID register.
3. `Decision Log v0.2_STUDENT_ACCEPTED` and `Control_B_Student_Decision_Record_v0.1_UA` — all 12 options accepted by the sole student-developer on 08 November 2026. `Decision Log v0.1` remains the historical PROPOSED record.
4. `02_Screen_Map_v0.2_UA` (SM) — corrected canonical screens, states, navigation and T-01–T-21.
5. `03_Screen_Contracts_v0.2_UA` (SC) — corrected C-01–C-17, permission and status matrices, UIR-01–UIR-33, TC-01–TC-33.
6. `04_G4_Recheck_v0.1_UA` (G4) — review of DEF-01–DEF-10 and their documentation corrections.

This file is self-contained for a future design operator who cannot see the prior ChatGPT conversation. **It does not supersede S1; it represents a student-accepted design draft, not an instructor-approved implementation contract.** The names `SOURCE`, `DERIVED`, and `PROVISIONAL` indicate requirement provenance, not testing results. All planned tests remain **NOT RUN**.

## 1. Purpose and Scope

Prepare a **desktop, low-fidelity design specification** for Mini Issue Tracker, an internal web issue tracker for a small development team. The final approved design, if subsequently authorized, would cover **Release MVP US-01–US-08 only**:

- US-01 Create Issue; US-02 View Issues; US-03 Assign Issue to a responsible member; US-04 Set Issue Priority.
- US-05 Track Issue Progress; US-06 Add Comment; US-07 Update Issue Status; US-08 View Important Open Issues.

Three fictional example users are sufficient: **Member A**, **Member B**, and **Lead**. The two system roles are **Team Member** and **Team Lead**. Being the **current assignee** is an issue-specific relationship, **not** a third global role. All product surfaces assume an authenticated team user, except the S-01 authentication boundary. [S1: BR-01, BR-02, §5 US-01–US-08, §8; G1]

**Canonical product composition:** two product screens (`S-02`, `S-03`), one modal (`M-01`), and one non-login boundary placeholder (`S-01`). `S-02-A`, `S-02-B`, and `S-02-C` are **states of one screen**, not additional product screens. `REF-01` is a reviewer annotation area, **not a product screen**. [SM v0.2; PROVISIONAL D-01, D-02]

This brief is for static editable design frames and concise **navigation annotations only**. It does **not** request an interactive prototype, an application, or successful tests. [Methodology §12; PROVISIONAL D-08]

## 2. Design Constraints

These presentation constraints were **accepted by the individual student-developer on 8 November 2026**. They remain provisional with respect to independent course review:

- Use **desktop low-fidelity wireframes** in **grayscale**, without branding or visual decoration. Prioritize readable hierarchy and legible data. [D-01 — PROVISIONAL]
- Use **one working Figma page**; keep screen IDs in frame names. Build with **native, editable Figma layers**, not flattened screenshots or a single raster image.
- Use **reusable local components** for repeated issue rows, tabs, inputs, selectors, action controls, and status/read-only fields; apply **Auto Layout where practical**. Use meaningful frame, layer and component names, including applicable C-IDs.
- Place all reviewer annotations, rules, test-context labels, and source references **outside product frames**, in or alongside `REF-01`.
- Allow separate demonstration frames for states of the same screen, without treating them as independent product destinations.
- Use the **12-frame demonstration inventory** in Section 3 as a provisional planning target; it is neither a 12-screen product specification nor evidence that frames already exist. [SM §1.4; D-01, D-08 — PROVISIONAL]
- Do **not** create page-icon placeholders, decorative square-icon placeholders, row-selection checkboxes, or bulk-operation controls. See the full prohibited-feature list in Section 11.

**Student design authorization:** The sole student-developer has accepted all twelve decisions. Preliminary editable grayscale wireframes may be generated for the student’s own coursework. Do not characterize the output as instructor-approved, independently reviewed, or as a completed prototype.

## 3. Canonical Screens and States

| ID | Classification | Intent and required representation | Authority / status |
|---|---|---|---|
| `S-01` — Authentication Boundary | Non-login placeholder | Neutral boundary with `Mini Issue Tracker` and the annotation `Authentication entry — mechanism TBD`. No form fields or working sign-in. Demo context begins at already-authenticated `S-02-A`. | BR-01, NFR-02; D-02, D-08 **PROVISIONAL** |
| `S-02` — Issues List | Product screen | One list surface, with `All` and `Important` tabs, `Create Issue`, and rows with required data. | US-02, US-05, US-08; D-01 **PROVISIONAL** |
| `S-02-A` — All Issues | State of S-02 | All registered sample issues. Each row shows ID, Title, Status, Priority, and Assignee if assigned. | AC-02.1–AC-02.3, AC-05.3; D-01/D-03 **PROVISIONAL** for presentation |
| `S-02-B` — Important Issues | State of S-02 | Only rows matching the exact predicate in Section 7; same list columns and issue IDs as All. A zero-match Important view may be empty even when All is nonempty. | AC-08.1–AC-08.4; D-01 **PROVISIONAL** for tab layout |
| `S-02-C` — Empty All Issues | State of S-02 | No registered issues. Show an empty list or absence-of-issues message; keep `Create Issue`, `All` and `Important` available. **Important is reachable from S-02-C.** | AC-02.5; SM T-02 correction (DEF-01); D-01 **PROVISIONAL** |
| `M-01` — Create Issue Modal | Modal / overlay, not a separate product screen | Two user-entered fields (`Title`, `Description`), plus `Create` and `Cancel`. Show default and invalid examples. | AC-01.1–AC-01.5; D-01/D-04/D-08 **PROVISIONAL** |
| `S-03` — Issue Details | Product screen | Required issue details; assignment, priority, status controls; comments and return navigation, all on **this same screen**. | AC-02.4; US-03–US-07; D-03–D-08 **PROVISIONAL** for interaction presentation |
| `REF-01` — Interaction State Reference | **Annotation outside product frames** | Compact permission matrix, four status examples with allowed destinations, negative examples, actor/assignee context, and source/D-ID notes. **No role switcher or functioning test controls.** | SM/SC; Methodology §12; D-05/D-08 **PROVISIONAL** |

### Provisional demonstration frame inventory (12 frames, one Figma page)

| # | Frame name / state | Required example |
|---:|---|---|
| 1 | `S-01 — Authentication Boundary` | Neutral placeholder; no login form |
| 2 | `S-02-A — All Issues` | Registered sample rows |
| 3 | `S-02-B — Important Issues` | High/Critical non-Closed, including Resolved |
| 4 | `S-02-C — Empty All Issues` | Zero registered issues, available tabs/Create action |
| 5 | `M-01 — Create Default` | Required Title and Description inputs |
| 6 | `M-01 — Validation Examples` | **Two clearly annotated variants in this existing frame:** (A) empty Title → `Title is required`; (B) empty Description → no issue created, with unspecified/non-mandatory presentation. **Do not create a new product frame for variant B.** |
| 7 | `S-03 — New Issue` | Open, priority absent displayed as Not Set, initially unassigned **PROVISIONAL D-04** |
| 8 | `S-03 — Assigned Open` | Current assignee and valid Open → In Progress destination |
| 9 | `S-03 — In Progress / Comment Saved` | Status visible, successful comment example with author and time |
| 10 | `S-03 — Resolved` | Resolved → In Progress and Resolved → Closed, with High + Resolved example |
| 11 | `S-03 — Closed` | No outgoing status destinations |
| 12 | `S-03 — Comment Save Error` | Error feedback; **no newly saved comment** |

Frames 7–12 demonstrate component states of **the same `S-03`**, not new product screens. `REF-01` must contain compact examples for all role/assignee contexts and statuses rather than sixteen complete issue-detail copies. [SM §1.4; DEF-08 correction; D-08 **PROVISIONAL**]

## 4. Required Labels and Visible Data

Keep the **exact contract labels and C-IDs** in Section 5. UI data fields are not automatically editable inputs.

### S-02: list row data

| Visible field | Requirement | Missing-value handling |
|---|---|---|
| `ID` | Display for each registered issue. | No missing ID case specified. |
| `Title` | Display for each issue; its value is the entry to S-03 through C-04. | No missing Title case specified. |
| `Status` | Show current status. | No missing status case specified. |
| `Priority` | Show current priority; **Not Set** means absent priority under provisional D-03. | Do not substitute Normal or a fifth priority level. |
| `Assignee` | Show **if assigned**. | The source does not require a specific placeholder string; do not mandate one. |

[S1: AC-02.2, AC-05.3, BR-04; D-03 **PROVISIONAL** for `Not Set` display]

### S-03: issue-detail data

Display `ID`, `Title`, `Description`, `Status`, `Priority`, `Assignee` **if assigned**, `Author`, and `Created at`. Preserve the current status as a visible value even when its control is disabled. The source does not supply a required placeholder string for an absent assignee. Do not turn Title and Description into post-creation editable fields. [S1: AC-02.4, US-05; SC §1.7.1]

### M-01: editable fields versus generated values

**User-entered inputs — exactly two:**

1. `Title` — required; single-line text.
2. `Description` — required; multiline text.

**Not user-entered:** unique issue `ID`, initial `Status = Open`, `Author = current authenticated user`, `Created at = generated creation time`, and initially absent priority, displayed **Not Set**. The example begins without an assignee **only under PROVISIONAL D-04**. These data appear after creation rather than as editable inputs in M-01. [AC-01.1–AC-01.5, BR-03/04; D-03/D-04 **PROVISIONAL**]

### S-03: comment entry and saved comment data

Provide input `Comment text` and action `Add Comment` (C-16, C-17). A successfully saved comment is represented by its **text, author, and creation date/time**, associated with the same issue. An empty input must not create a comment. A failed save must show an error without an added comment. [AC-06.1–AC-06.5]

## 5. Controls and Permissions

### Complete control inventory — C-01 through C-17

All seventeen C-IDs below are required to correspond to `03_Screen_Contracts_v0.2_UA`. `Apply` controls are the **PROVISIONAL D-06** interaction model; they are not new S1 acceptance criteria.

| C-ID | Surface | Exact label | Type | Enabled / usage and intended outcome | Source / design assumption |
|---|---|---|---|---|---|
| `C-01` | S-02 | `All` | Tab | Authenticated user selects All; shows S-02-A, or S-02-C when no registered issues. | AC-02.1; D-01 **PROVISIONAL** |
| `C-02` | S-02 | `Important` | Tab | Authenticated user selects Important from S-02-A **or S-02-C**; shows S-02-B. | US-08; SM T-02 / DEF-01; D-01 **PROVISIONAL** |
| `C-03` | S-02 | `Create Issue` | Action | Authenticated user opens M-01 from any S-02 state. | BR-02; D-01 **PROVISIONAL** |
| `C-04` | S-02 | `Issue Title` | Row navigation | Available only on an existing issue row; opens corresponding S-03. | AC-02.3; D-01 **PROVISIONAL** for entry mechanism |
| `C-05` | M-01 | `Title` | Required text input | User enters issue title; empty value does not create an issue. | AC-01.1, AC-01.2 |
| `C-06` | M-01 | `Description` | Required multiline input | User enters issue description; empty value does not create an issue. | AC-01.1, AC-01.3 |
| `C-07` | M-01 | `Create` | Action | Valid Title + Description → sample new S-03; missing required input → invalid submission, no issue created. Do not mandate disabling the button instead of showing validation. | AC-01.2–AC-01.5; D-01/D-08 **PROVISIONAL** for presentation |
| `C-08` | M-01 | `Cancel` | Action | Returns to the calling S-02 tab without creating an issue. **Not an S1 AC.** | Methodology §8; D-01/D-07 **PROVISIONAL**; DEF-09 |
| `C-09` | S-03 | `Return to Issues List` | Navigation | Restores **previous tab** All/Important; list empty/nonempty state derives from **current issue data**, not a frozen old view. | D-07 **PROVISIONAL**; SM T-09 / DEF-02 |
| `C-10` | S-03 | `Assignee` | Single-value selection | Team Lead enabled: select one **team member**. Team Member disabled under D-05. | US-03 four unnumbered criteria; D-04/D-05/D-06 **PROVISIONAL** |
| `C-11` | S-03 | `Apply (Assignee)` | Action | Team Lead applies one valid selection; show current assignee on S-03. Reassignment is **PROVISIONAL D-04**. | US-03; D-04/D-06 **PROVISIONAL** |
| `C-12` | S-03 | `Priority` | Selection | Team Lead enabled; selectable values **Low, Normal, High, Critical only**. Team Member disabled. | BR-05/06, AC-04.1; D-03/D-05 **PROVISIONAL** for control presentation |
| `C-13` | S-03 | `Apply (Priority)` | Action | Team Lead applies the chosen valid priority; remain on S-03. | AC-04.2; D-06 **PROVISIONAL** |
| `C-14` | S-03 | `Status` | Selection | Enabled **only for the current assignee**, with valid **next** statuses from Section 6. No valid options from Closed. | BR-08/08.1, AC-07.4; D-05/D-06 **PROVISIONAL** for disabled/Apply |
| `C-15` | S-03 | `Apply (Status)` | Action | Enabled only for current assignee with an allowed different next status; visible sample status changes remain on S-03. | BR-08.1, AC-07.3/07.4; D-06 **PROVISIONAL** |
| `C-16` | S-03 | `Comment text` | Text input | Authenticated Team Member or Team Lead may enter comment text; empty text cannot be saved. | US-06; AC-06.1 |
| `C-17` | S-03 | `Add Comment` | Action | Nonempty text: show success or prepared save-error outcome. Empty text: **no comment created**; particular validation presentation is **PROVISIONAL**. | AC-06.1–AC-06.5; D-08 **PROVISIONAL** for examples |

### Permission matrix (show compactly in REF-01)

The following **SOURCE permissions** do not depend on whether controls are drawn disabled. **Disabled rather than hidden** is the **PROVISIONAL D-05 presentation choice**.

| Actor / issue relationship | View | Create | Comment | Assign | Change priority | Change status |
|---|---|---|---|---|---|---|
| **Team Member non-assignee** | Yes | Yes | Yes | **No** | **No** | **No** |
| **Team Member assignee** | Yes | Yes | Yes | **No** | **No** | **Yes, allowed transitions only** |
| **Team Lead non-assignee** | Yes | Yes | Yes | **Yes** | **Yes** | **No** |
| **Team Lead assignee** | Yes | Yes | Yes | **Yes** | **Yes** | **Yes, allowed transitions only** |

[S1: BR-02, BR-06, BR-08; US-03 unnumbered AC; AC-04.2, AC-07.4]

**Nonnegotiable examples:** a Lead viewing an issue assigned to Member A **cannot** change its status; an unassigned issue has **no current assignee**, so no user can change its status before assignment. Lead permissions to assign and reprioritize **do not override** AC-07.4. Reassignment (a Lead replacing the current assignee) remains **PROVISIONAL D-04**, not an established new product rule.

## 6. Status Transition Rules

**Canonical status values — exactly four:** `Open`, `In Progress`, `Resolved`, `Closed`. Initial status after issue creation is **Open**. `Resolved` is **not** `Closed`. [BR-03, BR-07, BR-08.1, BR-09 1.; AC-07.1/07.2]

**Only the current assignee may change status**; this includes Team Lead **only when Lead is the issue's current assignee**. [BR-08, AC-07.4]

| Current status | Permitted next status values | Forbidden other status destinations |
|---|---|---|
| **Open** | **In Progress** | Resolved, Closed |
| **In Progress** | **Resolved** | Open, Closed |
| **Resolved** | **In Progress**, **Closed** | Open |
| **Closed** | **None** | Open, In Progress, Resolved |

These are the **only four permitted transitions**, preserving their exact direction:

1. `Open → In Progress`
2. `In Progress → Resolved`
3. `Resolved → In Progress`
4. `Resolved → Closed`

Do not offer the **current** status as a new transition; selecting the same value does not add a self-transition. Do not invent an approval or reviewer step between Resolved and Closed. **Closed has no outgoing status transitions**, but that fact does not independently prohibit commenting or priority changes. [BR-08.1; G1 Q-02/Q-05/Q-14 resolved by source]

Show four compact status examples in REF-01. Avoid constructing four new product screens or one full S-03 frame for each role × status combination. This matrix describes **annotated UI availability**, not a functioning authorization system.

## 7. Important Issues Predicate

**Exact SOURCE predicate:**

```text
priority IN (High, Critical) AND status != Closed
```

This is the **sole criterion** for membership in `S-02-B` Important Issues. [BR-09, BR-09 1.; AC-08.1–AC-08.4]

- **High + Resolved → INCLUDED**; **Critical + Resolved → INCLUDED**.
- **Critical + Closed → EXCLUDED**; **High + Closed → EXCLUDED**; **all Closed → EXCLUDED**, regardless of priority.
- **Not Set → EXCLUDED**: it means *no established priority*, not a fifth selectable level.
- **Low / Normal → EXCLUDED**, regardless of status.
- High or Critical with **Open**, **In Progress**, or **Resolved** is included.
- A nonempty All list with **zero matches** produces an **empty `S-02-B` state**, not a new screen. [SC TC-25–TC-29 / DEF-07]

Use the **same issue IDs and underlying example attributes** between All and Important examples; do not create unrelated Important-only data. Treat the static selection as a demonstration, **not** real filtering or persistence.

## 8. Empty, Validation and Error States

| Location / state | Preconditions and required visible outcome | Source versus provisional presentation |
|---|---|---|
| `S-02-C` — Empty All Issues | **Zero registered issues**; show an empty list or absence-of-issues message. `All`, `Important`, `Create Issue` remain available. | AC-02.5 SOURCE; tab/modal presentation D-01 **PROVISIONAL**; DEF-01 |
| `S-02-B` — empty Important | All may contain issues, but none satisfy the predicate; display no matching rows **within the same S-02 screen**. | AC-08.1–AC-08.4 DERIVED; SC TC-29 / DEF-07 |
| `M-01` — default | Title and Description are the **only** user-editable issue fields. | AC-01.1 SOURCE |
| `M-01` — missing Title | Attempted Create creates **no issue**; the source BDD example says **`Title is required`**. | AC-01.2 + US-01 BDD SOURCE |
| `M-01` — missing Description | Attempted Create creates **no issue**. The source specifies required Description, **not mandatory error copy**. Annotate the invalid variant in existing validation frame #6. | AC-01.3 SOURCE; particular visual treatment D-08 **PROVISIONAL**; DEF-08/DEF-10 |
| `M-01` — valid Create | A prepared new issue detail example shows ID, Open, absent priority/Not Set, author, creation time; initial unassigned value is **PROVISIONAL**. | AC-01.4/01.5 SOURCE; D-03/D-04/D-08 **PROVISIONAL** |
| `S-03` — no assignee | Current assignee is absent in example; status action unavailable because nobody is current assignee. No mandated visible placeholder string. | US-03/AC-07.4; initial unassigned D-04 **PROVISIONAL** |
| `S-03` — unavailable status | Team Member or Lead who is **not current assignee** sees status value but cannot change it; disabled presentation only under D-05. | AC-07.4 SOURCE; D-05 **PROVISIONAL** |
| `S-03` — Closed | Show Closed and **no next status destination**; other unrelated controls are not automatically disabled. | BR-08.1 SOURCE |
| `S-03` — empty comment | Attempt to add empty comment creates **nothing**. No mandatory validation message wording is defined. | AC-06.1 SOURCE; visible response styling **PROVISIONAL**, DEF-10 |
| `S-03` — saved comment | Show saved comment **text, author and creation date/time** for this issue. | AC-06.2–AC-06.4 SOURCE; preset outcome D-08 **PROVISIONAL** |
| `S-03` — failed comment save | Show error feedback; **no new comment** appears. The exact error text is unspecified (**Q-08**). | AC-06.5 SOURCE; preset outcome D-08 **PROVISIONAL** |

**No required copy is invented** for missing Description, empty comment, or failed comment save. A visible mockup treatment for those cases is an annotated PROVISIONAL example, not a new SOURCE requirement. Do not make empty and error states appear to be successfully saved data.

## 9. Navigation and Interaction Intent

These are **annotations for later manual prototyping only**. **Do not wire links, create clickable prototype interactions, generate code, or claim persistence at G5.** All navigation/Apply presentation below is **PROVISIONAL** under the listed D-ID. Preserve the existing Screen Map **T-01–T-21**; do not invent new T-IDs.

| T-ID | From → destination | Intent / required annotation | Provenance |
|---|---|---|---|
| `T-01` | S-01 → S-02-A | Begin **already-authenticated** demo; no simulated login method. | BR-01; D-02/D-08 **PROVISIONAL** |
| `T-02` | **S-02-A or S-02-C → S-02-B** | Selecting Important also works from **Empty All**. **DEF-01 correction**. | AC-08.1–AC-08.4; D-01 **PROVISIONAL** |
| `T-03` | S-02-B → S-02-A or S-02-C | Selecting All shows its **current** nonempty/empty condition. | AC-02.1/02.5; D-01 **PROVISIONAL** |
| `T-04` | Any S-02 list state → M-01 | `Create Issue` opens the modal. | BR-02; D-01 **PROVISIONAL** |
| `T-05` | M-01 → calling S-02 tab/state | `Cancel` returns without creating an issue. **Not an S1 AC.** | Methodology §8; D-01/D-07 **PROVISIONAL**; DEF-09 |
| `T-06` | M-01 valid Create → S-03 New Issue | Show prepared new issue. | AC-01.4/01.5; D-04/D-08 **PROVISIONAL** |
| `T-07` | M-01 invalid Create → M-01 validation | Required-field omission does **not** create an issue. | AC-01.2/01.3; visible treatment **PROVISIONAL** |
| `T-08` | S-02-A/S-02-B issue Title → S-03 | Open the selected issue details. | AC-02.3; D-01 **PROVISIONAL** for control form |
| `T-09` | S-03 → **previous S-02 tab, current data state** | Restore All or Important **tab**, then determine empty/nonempty rows from **current issue data**. After the first Create from S-02-C, returning to All shows **S-02-A**, not stale S-02-C. **DEF-02 correction**. | D-07 **PROVISIONAL**; AC-02.5 |
| `T-10` | S-02-A → S-02-C | No registered issues produces Empty All. | AC-02.5 |
| `T-11` | S-03 unassigned → assigned S-03 | Lead selects one team member and applies assignment. | US-03; D-04/D-06 **PROVISIONAL** |
| `T-12` | S-03 assigned → reassigned S-03 | Lead replaces current assignee under **student-accepted D-04/Q-03b**; separate course review, if required, remains outstanding. | D-04/D-06 **PROVISIONAL** |
| `T-13` | S-03 Not Set → selected priority | Lead sets Low/Normal/High/Critical; remains on S-03. | BR-05/06; D-03/D-06 **PROVISIONAL** |
| `T-14` | S-03 set priority → another valid priority | Lead changes priority; remains on S-03. Do not add reset-to-Not-Set as a selectable action. | AC-04.2; D-03/D-06 **PROVISIONAL**; Q-04 |
| `T-15` | S-03 Open → In Progress | Current assignee applies valid change. | BR-08.1; D-06 **PROVISIONAL** for Apply |
| `T-16` | S-03 In Progress → Resolved | Current assignee applies valid change. | BR-08.1; D-06 **PROVISIONAL** |
| `T-17` | S-03 Resolved → In Progress | Current assignee reopens work. | BR-08.1; D-06 **PROVISIONAL** |
| `T-18` | S-03 Resolved → Closed | Current assignee closes issue; no outgoing status actions. | BR-08.1; D-06 **PROVISIONAL** |
| `T-19` | S-03 → S-03 Comment Saved | Nonempty comment with prepared successful outcome; author/time visible. | AC-06.1–AC-06.4; D-08 **PROVISIONAL** |
| `T-20` | S-03 → S-03 Comment Error | Prepared failed save; error shown, no new comment. | AC-06.5; D-08 **PROVISIONAL** |
| `T-21` | S-03 → S-03 Comment Validation | Empty comment: no new comment; appearance not mandated. | AC-06.1; presentation **PROVISIONAL** |

**Forbidden operations have no T-ID and do not create transitions.** Examples: non-Lead assigning or changing priority; non-assignee (including Lead non-assignee) changing status; any prohibited status destination; unknown status value; empty comment being saved. [SC §2.4/§4; DEF-06]

**Important tab return:** if a High/Critical issue changes to Closed, the prior Important tab is restored but that issue is **no longer a row there**; do not freeze prior membership. [AC-08.4; D-07 **PROVISIONAL**; DEF-02]

## 10. Sample Data for Demonstration

The examples below are **fictional, static design fixtures** under **PROVISIONAL D-08**. They are not database records, do not prove saved data, and do not require building a data service. User names are generic: **Member A**, **Member B**, **Lead**.

### Canonical list fixture (consistent across All and Important)

| ID | Title | Status | Priority | Assignee | In Important? |
|---|---|---|---|---|---|
| `ISS-001` | Login fails on return | Open | Critical | Member A | **Yes** |
| `ISS-002` | Settings page does not refresh | In Progress | High | Member B | **Yes** |
| `ISS-003` | Export completed with wrong label | Resolved | High | Member A | **Yes** |
| `ISS-004` | Closed navigation issue | Closed | Critical | Member B | **No** |
| `ISS-005` | Secondary text alignment | Open | Normal | Not assigned (data state) | **No** |
| `ISS-006` | New issue needs triage | Open | Not Set (absent priority) | Not assigned (data state) | **No** |
| `ISS-007` | Startup warning resolved | Resolved | Critical | Lead | **Yes** |
| `ISS-008` | Minor spacing defect | In Progress | Low | Member A | **No** |

`S-02-A` uses all eight fixture IDs. `S-02-B` contains **ISS-001, ISS-002, ISS-003, ISS-007** only. The strings “Not assigned (data state)” in this fixture are **documentation values**, **not required UI placeholder copy**. [Predicate: Section 7; D-08 **PROVISIONAL**]

### Required state-specific fixtures

- **Lead non-assignee example:** Lead opens **ISS-003**, currently assigned to Member A and Resolved. Assignee/Priority can be shown enabled; **Status must be shown disabled** despite Lead's global role. [AC-07.4; D-05 **PROVISIONAL**]
- **Member assignee example:** Member A opens **ISS-003**; status options are **In Progress** or **Closed** only. [BR-08.1]
- **Member non-assignee example:** Member B opens **ISS-003**; assign, priority, status actions are unavailable, while viewing and commenting remain available. [Permission matrix]
- **Lead assignee example:** Lead opens **ISS-007**; status options are In Progress or Closed because Lead is the current assignee, **not simply because Lead is a Team Lead**. [AC-07.4]
- **Create sample:** fictional authenticated Member A submits `Title = Login fails` and `Description = Application crashes after login`. A prepared new details example has a generated issue ID, `Open`, `Not Set`, Member A as Author and a sample Created-at value; initial assignee absent is **PROVISIONAL D-04**. Do not make ID/status/priority/author/time editable in M-01. [US-01 BDD; AC-01.4/01.5]
- **Comment success:** a fictional nonempty comment such as `Reproduced the issue in the current build.` appears with `Author: Member A` and an example creation date/time. It is **not** proof of actual storage. [AC-06.2–AC-06.4; D-08]
- **Comment failure:** the same issue has a prepared error notice with **no newly added comment**. Avoid committing to exact error wording (Q-08). [AC-06.5; D-08]
- **All empty:** a separate fixture contains **zero registered issues**, producing S-02-C. From there the Important tab is still available. [AC-02.5; DEF-01]
- **Important empty but All nonempty:** a separate fixture has only a Normal + Open issue; All contains its row, Important contains **zero**. [SC TC-29; DEF-07]
- **Return after first Create:** a new issue created from S-02-C makes the All tab **nonempty** upon return. [D-07; DEF-02]

Keep sample actor/issue/status labels in `REF-01` or next to relevant demonstration frames, **not as product role-switcher controls**. Do not produce 20 complete frames for the 20 priority × status test permutations; those belong to future implementation verification. [SC TC-25–TC-29]

## 11. Exclusions and Prohibited Features

The following must **not** appear as product features, controls, or independently navigable product screens. This list prevents scope creep; it does not create new product requirements.

- **No page-icon placeholders or decorative square-icon placeholders.** No fake icon-only squares, branding, decorative imagery or unrelated illustration.
- **No row-selection checkboxes, select-all checkboxes or bulk actions.** No extra action toolbar for bulk operations.
- **No Reviewer or Approve workflow**, approval buttons, review queue, or third system role. No Team Lead status override for non-assignees.
- **No new global roles**, role-switcher product UI, user administration or team-management page.
- **No invalid status values, extra priority levels, extra status transitions, or reset-to-Not-Set control** under provisional D-03. No status change from Closed.
- **No attachment upload/download** or attachment controls (`US-09` is **Deferred**).
- **No automatic AI categorization or priority recommendation** (`SR-10` and `SR-11` are **Future**).
- **No separate Assignment, Priority, Status or Comments pages; no separate Important Issues product page.** Keep the related controls in S-03 and Important as a state of S-02.
- **No editing Title or Description after creation, issue deletion, user-visible history, dashboards, analytics, notifications, search, sorting, pagination, integrations, time tracking, or extra issue metadata.** None is included as a required Release MVP UI feature.
- **No invented login form, login method, password fields or SSO controls.** S-01 is a boundary placeholder only.
- **No working backend, database, real authentication, authorization logic, saved-data/persistence mechanism, actual filtering service, or conditional business logic implementation.**
- **No clickable prototype wiring at G5.** Annotate navigation only; actual prototype interactions belong to a later phase.

[S1 §2, §3 BR-10/11, §8 Release MVP/Deferred/Future; SM/SC; Methodology §12]

## 12. Acceptance Checklist

Use this as a **future review checklist for the design brief and any subsequently authorized wireframes**, not a report of completed work. All design/prototype tests are **NOT RUN**, and none of these items is marked PASS.

| Check | Required review evidence | Reference |
|---|---|---|
| Scope | Only US-01–US-08; two product screens, one modal, one boundary placeholder; REF-01 outside product frames. | S1 §8; SM |
| Editable design | One Figma page; native editable layers, reusable local components, Auto Layout where practical, meaningful names. | Methodology §12; D-01 PROVISIONAL |
| Screen identity | Exact IDs `S-01`, `S-02`, `S-02-A`, `S-02-B`, `S-02-C`, `M-01`, `S-03`, `REF-01`; states not mislabeled as new product screens. | SM v0.2 |
| Controls | Every `C-01` through `C-17` included as defined; no unrequested product control. | SC §2 |
| Create | **Only Title and Description** are user inputs; required validation, initial Open, absent priority, generated fields. | AC-01.1–AC-01.5; TC-02–TC-04 |
| Missing Description | Explicit variant in existing M-01 validation frame #6, with no mandated invented error wording. | AC-01.3; DEF-08/10 |
| List and details | All required list fields and all eight required details fields; conditional assignee. | AC-02.1–AC-02.5; TC-05–TC-07 |
| Empty All + navigation | S-02-C with `Important` reachable by T-02; first Create then Return yields current nonempty All. | DEF-01/02; T-02/T-09; TC-30 |
| Roles | Four issue-specific contexts; **Team Lead non-assignee cannot change status**; disabled style is PROVISIONAL. | AC-07.4; D-05; TC-17/18/32 |
| Assignee | One team member only; initial unassigned and reassignment clearly labeled PROVISIONAL, not SOURCE. | US-03 four unnumbered AC; D-04; Q-03 |
| Priority | `Not Set` only as absent display; selectable Low, Normal, High, Critical; no reset control in provisional design. | BR-04–BR-06; D-03; Q-04 |
| Status | **Exactly four** status values and **exactly four** allowed transitions; no current-status self-transition; Closed has no next status action. | BR-08.1; TC-13–TC-21 |
| Important | **Exact predicate**; High/Critical + Resolved included; all Closed excluded; Not Set excluded; empty Important while All nonempty. | AC-08.1–AC-08.4; TC-25–TC-29 |
| Comments | Empty comment creates nothing; saved example shows text/author/date-time; save-error example shows error without new comment. | AC-06.1–AC-06.5; TC-22–TC-24 |
| State reference | REF-01 includes **four statuses and all four role/assignee contexts**, without 16 full S-03 duplicates. | SM/SC; Methodology §12 |
| Navigation intent | **Annotations only** for T-01–T-21; disabled/invalid actions do not create transitions; restore prior tab with recalculated data state. | SM v0.2; D-07; DEF-01/02 |
| Defect corrections | DEF-01–DEF-10 reflected in route, state, provenance and planned verification examples; not reintroduced. | G4 Recheck; SC §9.2 |
| Source traceability | **33 source AC** represented in SC by UIR-01–UIR-33; US-03's four source points remain **unnumbered**, not fictional AC-03.x. | G1/SC §6 |
| No unsupported features | Every prohibition in Section 11 respected. | S1 §8; Methodology §12 |
| Verification honesty | No claims that a static design proves saved data, authentication, permissions, HTTPS, backups or response-time performance. No claimed PASS. | SC §0.5, §5.2; NFR-01–NFR-04 |
| Review status | D-01–D-08 and Q-03a/Q-03b/Q-04a/Q-06a **ACCEPTED BY STUDENT** on 08 Nov 2026; independent/instructor review not recorded. | Student decision record; Section 13 |

The future reviewer should document actual created frames, actual reusable components, visible omissions, and unresolved items **only after design work really occurs**. This is not a request to claim the work is already done or to generate a prototype at G5.

## 13. Student Decisions and Remaining Review Conditions

### Decisions recorded on 08 November 2026

The sole student-developer has explicitly selected **ACCEPT for all twelve options**. This is a real personal decision, not AI-generated assent or instructor signoff.

| ID | Student decision | Applied design consequence |
|---|---|---|
| `D-01` | **ACCEPTED BY STUDENT** | Desktop low-fidelity, grayscale; S-02 з All / Important; M-01 Create modal. |
| `D-02` | **ACCEPTED BY STUDENT** | S-01 як Authentication Boundary; без вигаданої login form. |
| `D-03` | **ACCEPTED BY STUDENT** | Not Set — відсутній priority; встановлення лише Low / Normal / High / Critical; без reset-контролу в навчальному макеті. |
| `D-04` | **ACCEPTED BY STUDENT** | Нове issue спочатку без assignee; Team Lead може призначати та перепризначати одного виконавця. |
| `D-05` | **ACCEPTED BY STUDENT** | Недоступні за правами контроли показувати disabled, а не приховувати. |
| `D-06` | **ACCEPTED BY STUDENT** | Вибір значення → Apply; після змін залишатися на S-03. |
| `D-07` | **ACCEPTED BY STUDENT** | Повернення з деталей у попередню вкладку; вміст переоцінюється за поточними даними. |
| `D-08` | **ACCEPTED BY STUDENT** | Фіктивні навчальні дані й підготовлені результати; без backend, persistence або real authentication. |
| `Q-03a` | **ACCEPTED BY STUDENT** | Нова issue створюється без assignee. |
| `Q-03b` | **ACCEPTED BY STUDENT** | Team Lead може змінити поточного assignee на іншого члена команди. |
| `Q-04a` | **ACCEPTED BY STUDENT** | Не показувати reset до Not Set у навчальному Figma-макеті. |
| `Q-06a` | **ACCEPTED BY STUDENT** | Достатньо S-01 Authentication Boundary без login form для навчального макета. |

### What is resolved for this student's draft

- **Q-03a:** new issues start unassigned; **Q-03b:** Team Lead may reassign the current assignee. The current assignee alone may change issue status.
- **Q-04a:** do not draw a priority-reset-to-Not-Set UI control; do not create a backend prohibition.
- **Q-06a:** use S-01 as a neutral authentication boundary without inventing a login method.
- D-01–D-08 are the student’s accepted design choices, replacing their former student-level PROPOSED status. Earlier historical documents remain unchanged.

### What remains unverified

An independent student/teacher review of the decision matrices may still be required by the methodology or instructor. No such review, instructor acceptance, real authentication, persistence, server authorization or implementation tests are claimed. All tests are **NOT RUN**. This brief is suitable for **preliminary editable wireframe drafting by the student**, not for claiming formal final approval. If an independent reviewer must approve the course work before any generation, follow that course requirement.
