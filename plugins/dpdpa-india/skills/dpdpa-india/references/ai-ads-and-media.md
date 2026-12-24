# AI in ads, synthetic media, and new e-commerce rules

**Primary sources:** [ASCI, Guidelines for Responsible Labelling of Synthetically Generated Content in Advertising](https://www.ascionline.in/wp-content/uploads/2026/09/Guidelines-for-Responsible-Labelling-of-Synthetically-Generated-Content-in-Advertising.pdf) and its [press release](https://www.ascionline.in/wp-content/uploads/2026/09/Press-Release_Guidelines-for-Responsible-Labelling-of-Synthetically-Generated-Content-in-Advertising.pdf); [MeitY FAQ on the IT Rules amendment, G.S.R. 120(E)](https://www.meity.gov.in/static/uploads/2025/10/065b6deb585441b5ccdf8be42502a49c.pdf); [Consumer Protection (E-Commerce) (Amendment) Rules, 2026](https://consumeraffairs.gov.in/public/upload/admin/cmsfiles/whatsnews/E_Commerce_Amendment_Rules_2026_2026-09-11_18-12-39.pdf) and its [PIB release](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2308759).

**Last reviewed:** 2026-12-24. Engineering aid, not legal advice.

These rules are not part of DPDPA. Use this page only when the product makes, hosts, or runs AI-made ads or media, shows reviews, or sells through a marketplace. Report the notes under "Related rules". Do not give them an ID or a severity, and do not count them in the verdict.

## Which rule is what

| Rule | Kind | Start | Who it addresses |
|---|---|---|---|
| ASCI synthetic content guidelines | Industry self-regulation, not a statute | Three months after publication. Signed 17 September 2026 and released 29 September 2026, so late December 2026. ASCI gives no calendar date | Advertisers |
| IT Rules amendment, G.S.R. 120(E) | Law | 20 February 2026 | Intermediaries, with extra duties for significant social media intermediaries |
| E-Commerce Amendment Rules, 2026 | Law | 1 January 2027 | E-commerce entities |

Do not merge these. The E-Commerce Amendment Rules have no clause on AI testimonials. The detailed AI wording comes from ASCI. The Government's 2022 guidelines on misleading advertisements separately say an endorsement must reflect the genuine, current opinion and real experience of the person ([PIB summary](https://www.pib.gov.in/PressReleasePage.aspx?PRID=1897389)).

## ASCI: AI in ads

Synthetically generated content means audio, visual, or audio-visual content made or materially altered by a computer so that it looks real.

**Not allowed, even with an AI label:**

- "using AI to create, alter or attribute an endorsement or testimonial in a manner that falsely represents that a real person has used, experienced, approved, recommended or endorsed a product or service when they have not";
- results or features exaggerated through claims or visuals, such as an AI-made before-and-after picture without substantiated results;
- a place that does not exist, shown as real; and
- unauthorised copyrighted work, deepfakes, or a person's likeness without consent.

**Label needed when the content influences a buyer and silence would mislead.** Examples: synthetic influencers and ambassadors, a real person's face or voice used with consent for personalised messages, invented events that affect how the product is understood, a product that does not exist yet, and sound effects that show a core feature. A paid suggestion from an AI chatbot must say "Sponsored by [Brand]".

**No label needed:** routine editing, decorative backgrounds, obvious fantasy, AI-written ad copy, subtitles, and translations.

**Wording:** "Audio/Video created using AI", "Audio/Video enhanced using AI", a label from the ad platform, or another accurate label.

The text turns on a false claim about a real person. It does not say that every AI presenter is banned. It lists synthetic influencers under labelling.

## IT Rules: synthetic media

The definition covers audio and visual content that looks real and shows a person or an event. The FAQ says pure text is not covered. An intermediary that enables such content must:

- show a prominent label, or a spoken notice at the start of audio;
- embed permanent metadata or a provenance identifier where technically feasible; and
- not offer a way to remove or hide the label or metadata.

A significant social media intermediary must also ask the uploader whether the content is synthetic, take reasonable technical steps to verify the answer, and show the label before publication.

## E-commerce: what touches data and design

From 1 January 2027, the amended rules include these points. Read the rules for the full list.

- A marketplace must not use the consumer information it collects to sell goods under its own shared brand, or to promote a seller as associated with it, without express and affirmative consent.
- Sponsored listings need a clear and prominent disclosure. Search results must not be manipulated to mislead.
- A price reduction must show the prior price, meaning the lowest price in the thirty days before.
- Every e-commerce entity must follow the 2023 dark patterns guidelines, audit itself every year, and show a certificate.

## What to look for in the code

| Look for | Why |
|---|---|
| Image, video, voice, or avatar generation that feeds ads or product pages | ASCI labelling; IT Rules if the product offers it to users |
| Generated names, faces, star ratings, or quotes in review and testimonial data, seed files, and prompts | ASCI ban on made-up testimonials |
| A testimonial record with no link to a real customer or order | Same. Missing evidence is a question to ask, not proof |
| Before-and-after or demo visuals with no linked proof | ASCI ban on exaggerated results |
| Labels lost in crops, exports, thumbnails, or re-uploads | ASCI labelling; IT Rules label and metadata duty |
| A "remove watermark" or "export without metadata" feature | IT Rules, as the FAQ describes |
| Real faces or voices with no consent record for that use | ASCI. A face or voice that identifies a person is also personal data, so check A1, B3, B5, and B6 |
| Purchase or browsing data reused to push own-brand goods | E-Commerce Amendment Rules; also check A4 and B3 |

## Say this in the report

Name the rule and its kind, for example "ASCI guideline, self-regulatory". State what the code shows with `path:line` or `not found`. Send the final wording of an ad, label, or contract to a qualified adviser.

## Not covered here

Securities ads, health ads, election ads, and film or broadcast rules have their own regulators. Check the current instrument.
