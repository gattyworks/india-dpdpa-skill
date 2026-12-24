# Data Breach Response / Notice

_Purpose: standardized process and notice for intimating a personal data breach to the Data Protection Board of India and to affected Data Principals. DPDP mapping: S.8(6) (duty to give intimation of breach); Rule 7 (intimation of personal data breach, content and timelines). Source: https://www.dpdpa.com/templates/noticeofdatabreachtemplate.html. Paraphrased structure. Third-party structure and statutory mapping reviewed 2026-08-15._

**When required**
Future-phase readiness artifact as of 2026-12-24. Once S.8(6) and Rule 7 commence, a Data
Fiduciary must intimate each affected Data Principal and the Board without delay. The detailed
Board submission is due within 72 hours of becoming aware of the breach, unless the Board allows
a longer period on a written request.

**Applies today:** the CERT-In directions require covered entities to report listed cyber incidents within
six hours of noticing them. Put that step first in the runbook. See [legal-context.md](../legal-context.md).

> Caution: dpdpa.com pages sometimes summarize this as a flat "72-hour" rule. The precise obligation is: immediate intimation to principals + initial Board intimation without delay + a detailed report within 72 hours. Verify wording against Rule 7 before relying on it.

**Required clauses checklist** (paraphrased)
- To the Board, without delay (Rule 7(2)(a)): nature, extent, timing, location, and likely impact.
- To the Board, within 72 hours (Rule 7(2)(b)): updated details; the facts and reasons that led to the breach; measures taken or proposed; any findings about the person who caused it; steps to prevent recurrence; and a report on the notices given to affected people.
- To each affected person, without delay (Rule 7(1)): nature, extent, and timing; likely consequences; measures taken; safety steps; and a business contact who can answer.
- Description of the breach: nature, timing, and circumstances; when/how detected.
- Categories of personal data and approximate number of principals affected.
- Likely consequences / risk to affected principals.
- Remedial and containment measures taken or planned.
- Recommended protective actions for affected individuals (e.g., reset credentials, monitor accounts).
- Contact point for affected individuals to seek information.
- Assurance of compliance and steps to prevent recurrence.
- Internal fields: incident reference, severity, Board reporting timestamp.

**Audit signals**
- A documented breach-response runbook with named owner and escalation tree.
- Defined timelines aligned to Rule 7 (intimation without delay plus the detailed Board submission within 72 hours of awareness).
- Templates/drafts ready for both Board notification and principal notification.
- Incident logging/monitoring that can detect a breach (alerting, audit logs, SIEM).
- Evidence of breach drills or a real incident handled to spec.
- A register of past breaches with reporting timestamps.
