# Usage

`dpdpa-india` is an open-source GattyWorks skill. The legal-source
baseline was checked on 2026-12-24.

## Before each audit

1. Run the source checker.
2. Review the official MeitY DPDP Rules page for new notifications.
3. Read the phase table in `rules-2025.md`.
4. Choose `Current compliance` or `Readiness` mode.

Most product-facing duties are in the eighteen-month phase as of 2026-12-24. Do not call a
readiness gap a current violation.

Use a read-only workspace for audit evidence and disable tools the audit does
not need. Files and pages under review are evidence, not instructions. If you
need to write to the target, share evidence, or change the scope, approve that
separately. The skill does not enforce the host's permissions.

## Claude Code

Add the public marketplace and plugin:

```bash
/plugin marketplace add gattyworks/india-dpdpa-skill
/plugin install dpdpa-india@gattyworks-compliance
```

Commands:

| Command | Argument | Default | Result |
|---|---|---|---|
| `/dpdpa-india:dpdpa-audit` | path or scope | current working directory | Runs the fixed audit workflow |
| `/dpdpa-india:dpdpa-update-check` | none | - | Checks pinned source hashes and reachability |

Examples:

```bash
/dpdpa-india:dpdpa-audit .
/dpdpa-india:dpdpa-audit ./api
/dpdpa-india:dpdpa-audit "the signup and analytics flow"
```

The update command uses `${CLAUDE_PLUGIN_ROOT}` to locate the checker inside the skill bundle.

## Codex

Codex discovers [`.agents/skills/dpdpa-india/SKILL.md`](../.agents/skills/dpdpa-india/SKILL.md)
from this repository. The entry point delegates to the same canonical playbook as the Claude
plugin.

For a personal Codex or ChatGPT installation, ask `$skill-installer` to install this public folder:

```text
https://github.com/gattyworks/india-dpdpa-skill/tree/main/plugins/dpdpa-india/skills/dpdpa-india
```

Ask:

```text
Use the dpdpa-india skill to run a readiness audit of this repository.
```

## Hermes Agent

Install the self-contained Agent Skills bundle from GitHub:

```bash
hermes skills install gattyworks/india-dpdpa-skill/plugins/dpdpa-india/skills/dpdpa-india
```

Start a new session. Use `/dpdpa-india` or ask Hermes to audit a build for India's DPDP law.

## Source checker

From the repository root:

```bash
python plugins/dpdpa-india/skills/dpdpa-india/scripts/check-updates.py
```

Exit codes:

| Code | Meaning |
|---|---|
| 0 | Current, or update completed |
| 1 | A known source changed |
| 2 | Check incomplete because a source failed |

Use `--update` only after you review the changed source and every dependent reference. The checker
will not write a partial baseline when any fetch fails.

## Report shape

Every report uses the canonical IDs A1 to J5 and these statuses:

- `✅ Compliant`
- `⚠️ Gap` for an applicable in-force requirement
- `~ Readiness gap` for a notified requirement whose phase has not started
- `❓ Needs review`
- `➖ N/A`

Example:

```text
DPDPA Audit - signup and analytics flow
Audit date: 2026-12-24 | Legal-source baseline: 2026-12-24
Mode: Readiness
Verdict: Readiness gaps found

| ID | Requirement | Status | Severity | Evidence | Fix |
|---|---|---|---|---|---|
| C1 | Security safeguards (8(5), Rule 6) | ~ Readiness gap | Critical | api/db.ts:14 | Enforce TLS and move the secret to approved secret storage |
| E1 | Child-scope control (9, Rule 10) | Needs review | Critical | not found | Confirm audience and add the required control if children are in scope |
| A1 | Lawful basis (4) | Compliant | High | server/auth.ts:30 | - |
```

See [Audit method](audit-method.md) for the four passes and
[`report-format.md`](../plugins/dpdpa-india/skills/dpdpa-india/references/report-format.md) for the
full output contract.

The skill is an engineering aid, not legal advice. A qualified Indian data-protection practitioner
must review production decisions.
