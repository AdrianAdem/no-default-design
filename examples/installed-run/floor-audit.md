## Floor audit, page.html (with fonts inlined), 1440x900 and 390x844

Treated as a `site`. There is no TOKENS.md or DECISIONS.md. Scripts ran from stdin because I am read-only, so nothing was saved under /tmp/work/audit/.

| Floor | Measured (1440 / 390) | Threshold | Verdict | Method |
|---|---|---|---|---|
| Contrast | lowest 6.44 / 6.44; no placeholders or fields | 4.5, large 3 | PASS | script, resting state |
| Line length | `p.lead` 35.7ch; other non-empty `p` 46.1–61.9 | 45–75ch | FAIL / N/A | column width ÷ "0" |
| Display/body | 4.71 (80/17) / 2.54 (43.2/17) | ≥4 / ≥2.5 | PASS | script |
| Headline line-height, tracking | h1 1.04, -0.03 / -0.035em; h2 is 1.2 | ≤1.1, ≥-0.04em | PASS (h1) | script |
| h1 size, balance | 80px max; h1, h2 balanced | ≤6rem | PASS | script |
| Fonts | 1 family + mono | ≤2 + mono | PASS | script |
| Accent | 3 / 3 (`mark`) | ≤3 | PASS | script, #FFD43B |
| Radius; shadows | 6px only; none | 1; ≤1 type | PASS | script |
| Hero text elements | 7: h1, lead, command, button, facts, listing, caption | ≤4 | FAIL | script; listing counted as one |
| Hero lines, subtext | h1 2 / 3 lines; 16 words | 2 / 3; ~20 | PASS | script |
| Hero fits viewport | bottom 834 / 1088px (CTA ends 418 at 390) | ≤900 / ≤844 | PASS / FAIL | script, whole hero |
| Hero lower bound | h1 present; name, CTA label, anchor unchecked | all 4 | NOT MEASURABLE | no TOKENS.md |
| Hero photo, phone | no `HERO ANCHOR` | 200px | NOT MEASURABLE | none |
| Touch targets | 390: all ≥44px, gaps >8px; 0 exempt | 44x44, 8px | PASS | script |
| Layout families | 5 sections, 5 names | ≤1 each | PASS | attributes |
| Rhythm variation | sections 2–4 are all 480 + 672px two-column splits at 1440 | no 3 identical | FAIL | heuristic, column widths |
| Homepage budget | (computed anyway: 5 sections, 349 words; per section 119/55/92/65/18; h2 0/1/1/1/1) | ≤6, ≤550 | NOT MEASURABLE | no SITEMAP |
| Font sizes | 4 + display / 5 + display | ≤6 + display | PASS | script |
| Spacing unit | 0 offenders of 69 values | 4px | PASS | script |
| Image ratios | no images | ≤2 | PASS | script |
| Row alignment | 4 rows off / no rows | ≤2px | FAIL / N/A | probe span |
| Section spacing | one cluster: mean 96.5 / 64.5 | ≤3 | PASS | script |
| Dead area | ratios 0.43, 0.26, 0.69 / stacked | ≥0.5 | FAIL / N/A | script |
| Form build | no form | | NOT APPLICABLE | script |
| Drawing economy | no svg, canvas or `data-drawing` | ≤1 | PASS | script, grep |
| iPhone edges | 1 of 1 pass | exit 0 | PASS | edge_check.py, Chromium only |
| Negative space | 57.3% / 36.5% | ≥30% | PASS | union of text-line and painted boxes |
| CTA line, one label | one line; "Copy install command" everywhere | one | PASS | button heights, label list |

**Failures:**
- `p.lead`: 35.7ch at 1440.
- `section.hero`: 7 text elements.
- `section.hero`: taller than the 390 viewport.
- Rows at 1440 (baselines):
  - `div.hero-grid`: 333.4 / 356.4
  - report section: 957.8 / 972.8
  - split-code section: 1312.4 / 1324.4
  - limits section: 1768.4 / 1759.4
- Dead area: report section 110 vs 259px; text-column section (`.limits`) 37 vs 142px. Split-code passes (0.69).
- Rhythm: report, split-code and text-column repeat the same split.

**Deliberate breaks:** none (no DECISIONS.md).

**Not measurable:**
- Hero lower bound: TOKENS.md is missing, so there is no `Business name:`, `Primary CTA:` or `HERO ANCHOR`.
- Hero photo on phone: no `HERO ANCHOR`.
- Homepage budget: no `SITEMAP`.

## Problems in the auditor instructions
1. floors.md has checks that the procedure gives no method or row for: rhythm, h1 clamp, balance, hero fit, hero lines and subtext, CTA on one line.
2. "Text element" in the hero is undefined (command box, small facts line, code figure, caption).
3. "Headline line-height" does not say whether h2 and h3 count.
4. Line length: unclear whether the hero lead is a "running paragraph" (the type-contrast floor separates it from body). Empty and one-line `p` are not covered.
5. "Hero including primary CTA fits" could mean the whole hero or only through the CTA. This changes the 390 verdict.
6. Homepage budget: missing SITEMAP forces NOT MEASURABLE although `index.html` is identified as the homepage and both numbers can be computed. "Print both numbers" then conflicts.
7. Hero photo on phone: no verdict is given for a missing `HERO ANCHOR`.
8. The accent colour has no identification rule when there are no tokens.
9. Row alignment with no rows: PASS or N/A is not stated.
10. Step 5 calls `python3` without saying it needs Playwright, or that `CHROME` can point to the browser. I used the venv and set `CHROME`.
