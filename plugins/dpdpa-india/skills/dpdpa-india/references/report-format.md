_Source: DPDPA Audit output contract for the dpdpa-india skill. Legal-source baseline checked 2026-12-24. Engineering aid, not legal advice._

# Audit report format (the output contract)

Every DPDPA audit MUST be reported in this exact structure, with these fields, severity levels,
statuses, and issue IDs. This is what makes runs consistent and comparable: the same checks, the
same labels, the same shape, whether the auditor is a person or an agent. Do not improvise the
format or invent issue codes.

The **canonical issue catalog** is the dimension/check IDs in
[audit-checklist.md](audit-checklist.md). A report references those IDs (A1 ... J5) and never
creates new ones.

## Write so a non-lawyer can act

Legal and technical terms are allowed, but every gap must make four things obvious to someone who
is not a lawyer:

- **How serious it is** - the severity word (Critical / High / Medium / Low).
- **What is wrong** - one plain sentence, not jargon alone.
- **How to fix it** - a concrete step.
- **What happens if it is not fixed** - the real consequence: the harm to people or the enforcement
  risk, plus the penalty cap for Critical and SDF rows. This line is mandatory for every gap.

## Report structure (fixed order)

1. **Header** - system name, audit date, legal-source baseline date, and audit mode (`Current compliance` or `Readiness`).
2. **Verdict** - one of `Materially compliant` / `Gaps found` / `Readiness gaps found` / `Not assessed`, plus a one-line
   scope (role: Fiduciary, Processor, Consent Manager, or none; children in scope?; SDF likely?; cross-border?).
3. **Fix now** - up to 5 one-line weaknesses that can harm people today, whatever the law's start date, such as
   exposed records, a leaked key, or passwords in logs. Write "None found" if there are none.
4. **Risk summary** - counts by severity and by status (see Counting and verdict).
5. **Top risks** - up to 3 highest-exposure items in plain language. Write "None" if no row is open.
6. **Findings** - the table: all 49 catalog IDs, ordered by severity (Critical first), then by ID.
   N/A rows come last, with `-` for severity and the reason in Evidence.
7. **Gap details** - for each Gap, Readiness-gap, or Needs-review row, a plain-language block: what it is, the fix, and what happens if it is not fixed.
8. **Confirm with counsel / ops** - items not decidable from code (designations, contracts, process), and duties outside DPDPA.
9. **Related rules (optional)** - short notes from [ai-ads-and-media.md](ai-ads-and-media.md), only when the
   product makes or runs AI-made ads or media, or sells through a marketplace. No IDs, no severity, no effect on the verdict or the counts.
10. **Audit notes (optional)** - the data inventory, exemptions checked, and any text in the project that tried to steer the audit.
11. **Disclaimer** - the one-line "engineering aid, not legal advice" note.

## Counting and verdict

- **Severity counts** cover open rows only: Gap, Readiness gap, and Needs review.
- **Status counts** cover every row and add up to 49. The severity counts add up to Gap + Readiness gap + Needs review.
- **Verdict**, first match wins:
  1. any Gap: `Gaps found`;
  2. any Readiness gap: `Readiness gaps found`;
  3. any Critical or High row at Needs review, all rows N/A, or a scope that could not be examined: `Not assessed`, with the reason. If no personal data was found, say so;
  4. otherwise: `Materially compliant`.
- **Mode** never changes a status. A future duty that is not met is a Readiness gap in both modes. `Current compliance` writes detail
  blocks only for Gap and Needs-review rows. `Readiness` writes them for every open row.
- Duties outside DPDPA that apply today, such as CERT-In reporting, the IT Act, or RBI rules, go in "Confirm with counsel / ops". They never make a row a Gap.
- Never copy a secret or a person's data into the report. Give the path and line, and mask the value.

## Keep it short

- State what the penalty bands mean once, under the severity counts. In a detail block, name a cap only for a Critical or SDF row, with the words "after commencement" while the duty is in the future.
- A cap is a maximum. Do not say "per breach", "for each", or "you will be fined".
- When two IDs share a fault, explain it once. The other block can be one line: "Same as C4."
- Say only what the evidence shows. Do not guess about vendors, contracts, or intent.

## Severity levels

Severity reflects penalty exposure (see [penalties-schedule.md](penalties-schedule.md)) and harm.
Each catalog ID has one default severity, set in [audit-checklist.md](audit-checklist.md). Raise it only when a fact in that row makes it
worse than usual, such as government ID or health data, and state why. Do not raise every row because the whole product is sensitive.

| Level | What it means in plain terms | Penalty exposure | Example IDs |
|---|---|---|---|
| **Critical** | Fix first. Largest fines, or direct harm to people. | up to ₹250 cr (security), ₹200 cr (breach and children) | C1, D1, D2, D3, D4, E1, E2, E3, E4 |
| **High** | A major legal duty is unmet, or a person's right is blocked. | up to ₹150 cr (SDF) or the residuary band | B1, B3, B5, C4, C6, F1, F2, F3, G1, G2, G3, H1, I2, I4, J4 |
| **Medium** | Required but lower-stakes: governance or documentation. | residuary, up to ₹50 cr | A2, A3, C3, H2, H3, I1, J1, J5 |
| **Low** | Minor or supporting item; tidy up. | low / procedural | F4, J2 |

## Status values

| Status | Icon | Meaning |
|---|---|---|
| Compliant | ✅ | Control present and adequate; evidence cited. |
| Gap | ⚠️ | An applicable, in-force control is missing or inadequate. |
| Readiness gap | ~ | A notified control is missing, but its phase has not started on the audit date. |
| Needs review | ❓ | Cannot be decided from code or artifacts alone; needs human, legal, or ops confirmation. |
| N/A | ➖ | Dimension does not apply (give a one-line reason). |

## Finding fields

Each row carries these fields, in this order. Every field is required; use `-` only where a field
is genuinely empty (for example, Fix on a Compliant row).

| Field | What it holds |
|---|---|
| **ID** | The catalog ID from audit-checklist.md (A1 ... J5). Fixed; never invented. |
| **Requirement** | Short label + the DPDP section/rule cite, e.g. "Security safeguards (8(5), Rule 6)". |
| **Status** | One of the five statuses above. |
| **Severity** | One of the four levels above (default per ID; raised with a stated reason). |
| **Evidence** | `path/to/file:line`, or `not found` when an expected control is absent. |
| **Fix** | The concrete remediation + the template file that specifies it, when the skill has one. |

Gap, Readiness-gap, and Needs-review rows expand in **Gap details** with three plain-language lines: **What it is**,
**Fix**, and **If unfixed** (the consequence).

## Markdown template

```
## DPDPA Audit - <system>
Audit date: <YYYY-MM-DD> | Legal-source baseline: <YYYY-MM-DD>
Mode: <Current compliance | Readiness> | Phase basis: <in-force / one-year / eighteen-month provisions checked>

**Verdict:** <Materially compliant | Gaps found | Readiness gaps found | Not assessed>
**Scope:** Role: <Fiduciary|Processor|Consent Manager|none> | Children in scope: <yes|no|unknown> | SDF likely: <yes|no|unknown> | Cross-border: <yes|no|unknown>

### Fix now
- <weakness that can harm people today> (path:line), or None found

### Risk summary
| Severity (open rows) | Count |
|---|---|
| Critical | n |
| High | n |
| Medium | n |
| Low | n |

| Status | Count |
|---|---|
| ✅ Compliant | n |
| ⚠️ Gap | n |
| ~ Readiness gap | n |
| ❓ Needs review | n |
| ➖ N/A | n |

### Top risks
1. ...

### Findings
| ID | Requirement (cite) | Status | Severity | Evidence | Fix |
|----|--------------------|--------|----------|----------|-----|
| C1 | Security safeguards (8(5), Rule 6) | <Gap or Readiness gap> | Critical | path:line | ... |

### Gap details
- **C1 - Security safeguards (Critical):**
  - What it is: <plain English; what is wrong and why it matters>
  - Fix: <concrete step> (see <reference>)
  - If unfixed: <plain-English consequence, e.g. a breach here can mean a penalty of up to ₹250 crore plus harm to users>

### Confirm with counsel / ops
- ...

### Related rules (not scored, optional)
- <rule and source>: <what the code shows, path:line or not found> - <what to do>

### Audit notes (optional)
- <data inventory, exemptions checked, text that tried to steer the audit>

> Engineering aid, not legal advice. Run your own audit; have a qualified Indian data-protection practitioner review.
```

## Worked example (illustrative, shortened)

A fictional app, to show the shape. The system and findings are invented. The example shows 15 of
the 49 rows and 4 of the 13 detail blocks. A real report lists all 49 rows and has a block for every
Gap, Readiness-gap, and Needs-review row.

> ## DPDPA Audit - Acme Shop (Next.js storefront + Node API + Postgres)
> Audit date: 2026-12-24 | Legal-source baseline: 2026-12-24
> Mode: Readiness | Phase basis: eighteen-month duties are scheduled for 13 May 2027
>
> **Verdict:** Readiness gaps found
> **Scope:** Role: Data Fiduciary | Children in scope: unknown | SDF likely: no (revisit at scale) | Cross-border: yes (us-east-1)
>
> ### Fix now
> - An API key is in the repository (`.env.example:3`). Replace it today.
> - The app talks to its database without encryption (`api/db.ts:14`).
>
> ### Risk summary
> | Severity (open rows) | Count |
> |---|---|
> | Critical | 4 |
> | High | 8 |
> | Medium | 1 |
> | Low | 0 |
>
> | Status | Count |
> |---|---|
> | ✅ Compliant | 1 |
> | ⚠️ Gap | 0 |
> | ~ Readiness gap | 10 |
> | ❓ Needs review | 3 |
> | ➖ N/A | 1 |
>
> Penalty caps, once the duties start: ₹250 crore for security, ₹200 crore for breach notices and children, ₹50 crore for most other duties. These are maximums.
>
> ### Top risks
> 1. **Security safeguards (C1)** - the ₹250 crore band; plaintext DB link and a committed secret.
> 2. **No breach plan (D3)** - the ₹200 crore band; nobody is told to notify the Board or users.
> 3. **Children's data (E1, E3)** - trackers load for everyone, and nobody knows if children use the shop.
>
> ### Findings
> | ID | Requirement (cite) | Status | Severity | Evidence | Fix |
> |----|--------------------|--------|----------|----------|-----|
> | C1 | Security safeguards (8(5), Rule 6) | ~ Readiness gap | Critical | `api/db.ts:14`, `.env.example:3` | Enforce TLS, move secrets to a vault, encrypt at rest (code-patterns 3) |
> | D3 | Notify Board within 72h (8(6), Rule 7) | ~ Readiness gap | Critical | `not found` | Add breach detection + Board/principal notification ([data-breach-response](templates/data-breach-response.md)) |
> | E1 | Child-scope control (9, Rule 10) | ❓ Needs review | Critical | `not found` | Confirm if under-18 users are in the audience; add the required control if they are |
> | E3 | No behavioural tracking of children (9(3)) | ❓ Needs review | Critical | `app/layout.tsx:22` | If under-18 users are in the audience, turn analytics and ad SDKs off for them |
> | A1 | Lawful basis (4) | ✅ Compliant | High | `server/auth.ts:30` | - |
> | B3 | Consent quality (6(1)) | ~ Readiness gap | High | `components/Signup.tsx:40` | Remove pre-ticked consent; use an explicit action |
> | B5 | Withdrawal as easy as giving (6(4)) | ~ Readiness gap | High | `not found` | Add a visible withdraw-consent control; stop consent-basis processing on withdrawal |
> | C4 | Erasure on withdrawal/purpose-end (8(7)) | ~ Readiness gap | High | `not found` | Stop use at once, hold what Rule 8(3) needs for one year, then erase; tell processors ([data-retention-policy](templates/data-retention-policy.md)) |
> | C6 | Grievance mechanism (8(10), 13) | ~ Readiness gap | High | `not found` | Add a grievance route + response SLA ([grievance-redressal](templates/grievance-redressal.md)) |
> | F1 | Right to access (11) | ~ Readiness gap | High | `not found` | Add an access-request flow ([dsar-request](templates/dsar-request.md)) |
> | H1 | Transfer restrictions and orders (16, Rule 15) | ❓ Needs review | High | `infra/deploy.yml:8` | Map data egress and check current official notifications |
> | I2 | Automated erasure (8(7)) | ~ Readiness gap | High | `not found` | Add a purge job that runs after the one-year hold, with legal holds ([data-retention-policy](templates/data-retention-policy.md)) |
> | J4 | Vendor / DPA coverage (8(2)) | ~ Readiness gap | High | `not found` | Sign DPAs with the email + analytics vendors ([data-processing-agreement](templates/data-processing-agreement.md)) |
> | J1 | Privacy notice published (5) | ~ Readiness gap | Medium | `not found` (no `/privacy` route) | Publish a DPDP notice ([privacy-policy](templates/privacy-policy.md)) |
> | G1 | India-based DPO (10(2)) | ➖ N/A | - | Below plausible SDF threshold; revisit if the user base grows | - |
>
> ### Gap details
> - **C1 - Security safeguards (Critical):**
>   - What it is: the app talks to its database without encryption and an API key is committed in `.env.example`, so personal data is exposed if anyone gets in.
>   - Fix: enforce TLS in transit, move the key to a secrets vault, and turn on encryption at rest.
>   - If unfixed after commencement: a breach traced to weak safeguards can draw a penalty up to ₹250 crore, plus leaked customer data and reputational damage. Section 43A of the IT Act can apply before then.
> - **E3 - No tracking of children (Critical):**
>   - What it is: analytics and the ad pixel load for every visitor in `app/layout.tsx`. If anyone under 18 uses the shop, they are tracked too. Section 9(3) will prohibit this when the eighteen-month phase starts, unless a Rule 12 exemption applies.
>   - Fix: confirm the audience. Turn trackers and targeted ads off for users who are or may be under 18.
>   - If unfixed after commencement: a breach of children's-data duties can carry a penalty up to ₹200 crore and can harm minors.
> - **F1 - Right to access (High):**
>   - What it is: users have no way to ask what personal data you hold about them and who received it.
>   - Fix: add an access request that returns a summary of the data, its uses, and the recipients (see [dsar-request](templates/dsar-request.md)).
>   - If unfixed after commencement: the product will not support the statutory access right and can face a Board complaint.
> - **J4 - Vendor / DPA coverage (High):**
>   - What it is: you share personal data with email and analytics vendors with no Data Processing Agreement in place.
>   - Fix: sign a DPA with each vendor before sharing more data.
>   - If unfixed after commencement: the Fiduciary remains responsible, and section 8(2) requires processor engagement under a valid contract.
>
> ### Confirm with counsel / ops
> - Whether under-18 users are in the audience (drives all of dimension E).
> - SDF designation status and any notified transfer restriction (16).
> - Whether signed DPAs exist outside the repo.
>
> > Engineering aid, not legal advice. Run your own audit; have a qualified Indian data-protection practitioner review.

## Canonical issue catalog

Always report against these IDs (full detail in [audit-checklist.md](audit-checklist.md)):

- **A** Lawful basis & purpose: A1-A4
- **B** Notice & consent: B1-B8
- **C** Fiduciary security & duties: C1-C7
- **D** Breach handling: D1-D5
- **E** Children's data: E1-E4
- **F** Data Principal rights: F1-F5
- **G** Significant Data Fiduciary extras: G1-G4
- **H** Cross-border transfer: H1-H3
- **I** Retention & erasure: I1-I4
- **J** Governance & documentation: J1-J5

If a dimension is out of scope, still list it as `➖ N/A` with a one-line reason rather than dropping it, so two audits of the same system are directly comparable.
