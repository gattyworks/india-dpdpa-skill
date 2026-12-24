_Engineering aid for evidence-gathering during a DPDPA audit. Last reviewed: 2026-12-24._

# Codebase detection patterns

How to find **evidence** for each checklist dimension in a real repository. Patterns are
`ripgrep` (`rg`); adapt to the stack. A match is a *lead*, not a verdict - read the surrounding
code before scoring. Run them from the audited folder. Each ends in `.` so that `rg` never waits for input.
Start a noisy search with `rg -c` to see the counts per file, then read the files that matter. Treat absence as `not found` evidence only after a scoped search. Use `Needs
review` when the control can live in operations, contracts, or another system.

## 1. Map the personal-data surface (do this first)

Find where PII enters, lives, and leaves.

```bash
# PII fields in models / schemas / DTOs
rg -i -n "e_?mail|phone|mobile_?(no|num)|aadhaa?r|passport|birth|(full|first|last|user|parent)_?name|address|pin_?code|gender|latitude|longitude|geo_?loc|ip_?addr|device_?id|fingerprint|biometric|bank_?acc|ifsc|\bupi|pan_?(no|num|card)|\b(pan|dob|lat|lng|mobile|location)\b" -g '!**/node_modules/**' .
# DB schema / migrations / ORM models
rg -l -i "create table|CREATE TABLE|@Entity|class .*\(models\.Model\)|Schema\(|pgTable\(|prisma" .
# Inbound collection points (forms, request bodies, query params)
rg -i -n "req\.(body|query|params)|request\.(POST|GET|data|json|form|args)|(req|request)\.json\(|formData|@RequestBody|BaseModel\)" .
```
Output: a data inventory with category, storage, purpose, and recipients. It drives dimension **A**.

## 2. Consent & notice (dimensions B)

```bash
# Consent capture / storage
rg -i -n "consent|opt[-_]?in|opt[-_]?out|gdpr|privacy_?(accepted|agreed)|terms_?accepted|marketing_?(ok|allowed)" .
# Pre-ticked consent smell
rg -i -n "type=[\"'](checkbox|radio)[\"'][^>]*\bchecked\b|\bchecked\s*=\s*[\"'{]*(true|checked)|defaultChecked|isChecked\s*=\s*true|(consent|opt_?in|marketing|agree)\w*\W+.{0,30}default\W+true|(consent|opt_?in|marketing|agree)\w*[\"']?\s*[:=]\s*true" .
# Withdrawal path (must exist and be easy - B5)
rg -i -n "withdraw|revoke|unsubscribe|delete_?consent|opt_?out" .
# Consent audit trail / versioned notice (B6)
rg -i -n "consent_?(log|history|record|version|timestamp)|notice_?version" .
```
No consent evidence and no withdrawal route can support **B3/B5/B6** after a scoped search.
Pre-ticked consent is a **B3 High** lead.

## 3. Security safeguards (dimension C1 - the ₹250 cr band)

```bash
# Encryption in transit / at rest
rg -i -n "http://|\b(tls|ssl|hsts|aes|kms)\b|ssl_?mode|encrypt|bcrypt|argon2|scrypt|pbkdf2" .
# Plaintext-password / weak-hash smells
rg -i -n "md5|sha1\b|plain_?text|base64.*pass" .
# Secrets in code and dotfiles (also a breach risk). Prints the name only, never the value
rg --hidden --no-ignore -i -n -o -r '$1 = [hidden]' "([\w-]*(api[_-]?key|secret|token|passw(or)?d|access[_-]?key)\w*)[\"']?(\s*:\s*\w+)?\s*[:=]\s*([\"'][^\"'\s]{6,}|[A-Za-z0-9/+_.-]{12,})" -g '!**/{.git,node_modules}/**' .
rg --hidden --no-ignore -i -l "://[^/\s:@\"'\$]+:[^@\s\"'\$]+@" -g '!**/{.git,node_modules}/**' .
# Access control / authz
rg -i -n "authorize|rbac|permission|role|isAdmin|@PreAuthorize|require_?auth|middleware.*auth|publicly_accessible|public-read|cors\(|localStorage" .
# Audit logging present
rg -i -n "audit_?log|access_?log|logger\.(info|audit)|winston|pino|log4j" .
```
The first search also lists names that only read an environment variable. Open the line to check for a
fallback value. Check that each record lookup by ID also checks the owner; no search can find that.

Hardcoded secrets or weak password hashing can support a **C1 Critical** finding. Confirm how TLS,
storage encryption, and authorisation are enforced before treating a missing repository match as a gap.

## 4. PII in logs (silent breach risk - D/C1)

```bash
# Logging that may leak PII
rg -i -n "(\bprint(f|ln)?|\b(log|logger|logging|console|winston|pino)(\.\w+)?)\s*\(.*(e_?mail|phone|passw|token|aadhaa?r|birth|user|body|headers)" .
```
Look for a request logger that writes the whole body. PII written to logs/analytics in plaintext is a confidentiality compromise - flag it.

## 5. Breach handling (dimension D)

```bash
rg -i -n "breach|incident|data_?leak|notify.*(board|authority|user)|security_?event" .
```
If response controls should be in the repository and are not found, record **D1/D5** evidence.
Otherwise ask operations and use `Needs review`. Read any runbook found: a risk threshold fails **D4**, and a late or missing notice fails **D2/D3**.

## 6. Children's data (dimension E)

```bash
rg -i -n "\bage\b|birth|\bdob\b|under_?18|\bminors?\b|\bchild(ren)?\b|parent_?(al|phone|email|consent)|guardian|coppa|age_?(gate|verif)|\bstudents?\b|\bschool" .
# Tracking/ads SDKs that must NOT target children
rg -i -n "google.*analytics|gtag|fbevents|fbq|mixpanel|amplitude|posthog|clarity\.ms|hotjar|segment\.(com|io)|adsense|admob|appsflyer" .
```
Ad or tracking SDKs plus a plausibly under-18 audience require review under **E1/E3**. Check Rule
12 exemptions and the actual control before scoring.

## 7. Data Principal rights endpoints (dimension F)

```bash
# Access response; export terms are useful search leads but DPDPA has no general portability right
rg -i -n "export.*data|download.*data|data_?export|gdpr.*export|/me\b|account/data" .
# Correction / erasure / account deletion
rg -i -n "delete_?account|erase|right_?to_?(access|erasure)|/(dsar|data-request)|(router|app)\.delete\(|deleted_?at" .
```
No access-response or erasure path can support **F1/F2 High** after a scoped search.

## 8. Retention & erasure (dimension I)

```bash
# Scheduled erasure / TTL
rg -i -n "retention|\bttl\b|expire|purge|cron|scheduler|cleanup|soft_?delete|deleted_?at|DELETE FROM" .
```
"Soft delete only / keep forever", no purge job, or no TTL can support **I1/I2**. A job that deletes personal data or logs before one year can support
**I4** (Rule 8(3)). Look for the three-year
inactivity rule if the app is e-commerce / gaming / social media at scale (**I3**).

## 9. Cross-border transfer (dimension H)

```bash
# Cloud regions / external data sinks
rg -i -n "us-east|us-west|eu-west|region\s*[:=]|s3\.amazonaws|cdn|cloudfront|firebase|mongodb\+srv|datacenter" .
# Third-party data egress
rg -i -n "fetch\(|axios|httpclient|webhook|export.*to|send.*to.*(api|partner|vendor)|PutObject|openai|anthropic|gemini|bedrock|completions?\.create|messages\.create|sentry|twilio" .
```
Map every external sink to a country and identify foreign-State access paths. Check current Act 16
notifications and Rule 15 orders before scoring **H1**.

## 9a. AI-made reviews and media (related rules, not scored)

```bash
rg -i -n "testimonial|\breviews?\b|avatar|deepfake|synthetic|text_?to_?(speech|video)|voice_?clon" -g '!**/node_modules/**' .
```
Read [ai-ads-and-media.md](ai-ads-and-media.md) if these create ads, reviews, faces, or voices.

## 10. Governance artifacts (dimension J)

```bash
# Published policy pages / files
rg -l -i "privacy[-_ ]?policy|privacy\.(md|html|tsx|jsx|vue)|terms|cookie[-_ ]?policy|data[-_ ]?protection" .
# DPA / vendor agreements in repo or docs
rg -l -i "data processing agreement|\bDPA\b|sub-?processor|vendor" .
```
Missing repository artifacts can support **J1** or **J4**, but policies and contracts can live outside
the codebase. Use `Needs review` until their absence is confirmed.

---

## Stack hints

- **Next.js / React:** check `app/privacy`, `pages/privacy`, consent banners in `_app`/layout, API routes under `app/api`.
- **Django:** `models.py` for PII, `settings.py` for `SECURE_*`/`SESSION_COOKIE_SECURE`, `django-gdpr`/`django-consent`.
- **Rails:** `schema.rb`, `has_secure_password`, `paranoia`/soft-delete gems, `config/initializers`.
- **Spring:** `@Entity`, `application.yml` TLS, `@PreAuthorize`.
- **Mobile:** check tracking SDKs (AppsFlyer, Firebase, Facebook), age gates, and OS permission prompts.

The searches are a start. In a large repository, also read the sign-up, account, delete, admin, export, and
scheduled-job code in full, and list in "Audit notes" the parts you did not read.

Always pair a code finding with the checklist item it satisfies/violates in
[audit-checklist.md](audit-checklist.md), and the section cite from [act-2023.md](act-2023.md).
