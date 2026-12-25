# Measurable floors

Numeric smoke tests for the chosen direction, not laws. A design may break one,
but only with a stated, subject-specific reason. If you cannot state the reason,
fix the number. Which of these rest on research and which are studio
decisions is listed in `sources.md`.

Structural decisions are not floors and cannot be broken this way. The full
list is in `site-structure.md` section 6; it covers the hero, the page set, the
homepage jobs, navigation and logo placement, and images on a visual subject.
Each needs the user's explicit approval in chat before the build, recorded as a
`STRUCTURAL` line with their words quoted, in the form section 6 gives. A line
in `DECISIONS.md` without that quoted approval does not count.

**Every deliberate break gets written to `DECISIONS.md` in the project folder,
in the same commit as the break.** A reason stated only in chat is lost by the
next session, which then sees a failing audit line, assumes a regression, and
reverts the decision. Template in `../templates/DECISIONS.md`.

- **Type contrast:** display-to-body size ratio somewhere above the fold (hero
  H1 against body) at least 4x at 1440px and at least 2.5x at 390px. Body
  means the computed size of running paragraph text, not a larger hero lead. Mobile
  takes the shallower scale from `craft.md`; 4x on a phone breaks a
  German headline word by word. Headline line-height at most 1.1.
- **Negative space:** at least 30 percent of the viewport above the fold is
  empty. Under a full-bleed photo, its calm area without text or subject counts
  as empty.
- **Hero photo on the phone:** if `HERO ANCHOR` for this page says `photo`, resize to
  390 x 664 and measure again without scrolling: at least 200px of the photo's
  height lies above y=664. Report it as its own row. Whether the subject itself
  is visible is judged on the screenshot.
- **Font economy:** at most 2 families, plus optional mono for data. A display
  face reused from the last project needs a fresh reason.
- **Token discipline:** border-radius and shadows come from the token system.
  One radius value; shadows on at most one component type per page. Radius plus
  shadow on every card is a slop tell.
- **Accent economy:** the accent color appears at most 3 times per viewport.
  Everywhere means nowhere.
- **Rhythm variation:** no three consecutive sections with identical layout
  structure. At least one section must break the pattern through asymmetry,
  full-bleed, or overlap, as fits the direction.
- **Homepage budget:** at most 6 content sections including the hero, and at
  most 550 words in `main` (SVG text excluded). At most 3 list sections in a
  row; no script measures that one, so check it on the 1440px screenshot
  before the juror round. Homepage only; subpages and app screens are not
  limited. What to cut and where it goes:
  `site-structure.md` section 3.
- **Layout-family economy:** each layout family (3-col cards, split text and
  image, full-width quote, bento) appears at most once per page; a page with 8
  sections uses at least 4 families. One exception: text beside a picture may
  appear in two consecutive sections, on the same side or alternating, never in
  three. **Every section element carries `data-layout-family="<name>"`** so this
  is counted by script rather than estimated by eye. A section without the
  attribute fails the audit.
- **Type craft:** running paragraphs (`p` in main content) 45 to 75ch at
  1440px, measured as column width divided by the width of "0" in the computed
  font. Table cells, captions and FAQ answers are excluded, because they are
  short by nature; 65 to 75ch is the craft target for long paragraphs, not a
  checked threshold. At 390px the column is set by the viewport and stays
  unchecked. Hero clamp() max at most 6rem;
  display letter-spacing no tighter than -0.04em; `text-wrap: balance` on h1 to h3.
- **Hero discipline:** the hero is the first section. At most 4 text
  elements (eyebrow or brand strip, headline at most 2 lines at 1440px and 3
  at 390px, subtext at most about 20 words, CTAs 1+1; a price list or service
  list in the hero counts as one); hero including primary CTA fits the
  initial viewport; trust-logo walls live below the hero, never inside it.
  Lower bound, at both audit viewports: the first viewport contains an `h1`,
  the business name, a link or button with the primary CTA label, and a
  visual anchor, as `site-structure.md` section 4 defines them; the
  floor-auditor file holds the measuring method. On price and contact pages
  the list, a map, a photo or the form can be the anchor, as in
  `page-types.md`. A missing item is a structural break, not a floor
  break.
- **CTA discipline:** button labels fit one line at desktop; one label per
  intent across the page, not "Get in touch" plus "Contact us" plus "Let's
  talk".
- **Contrast, verified not assumed:** body and placeholder text at least 4.5:1,
  large text at least 3:1, including button text on button backgrounds and form
  fields on section backgrounds. Muted gray body on tinted near-white is the
  most common failure.
- **Touch targets:** at 390px, interactive elements at least 44 by 44px with
  at least 8px edge-to-edge gap between neighbouring targets. Exempt are links
  inside running text, as in WCAG 2.2 (2.5.8): an `a` whose nearest block
  ancestor also contains text outside the link. Forcing those to 44px tears the
  line apart. A radio or checkbox is measured as the box of its label together
  with the input. A link that is the only content of its list item, nav entry or
  footer line is not exempt.
- **Scale discipline:** at most 6 distinct font sizes per page, plus the
  display size. A seventh size means a level too many or an ad-hoc value.
- **Spacing discipline:** every vertical gap, margin, padding or row gap on a
  section and its direct children, is a multiple of the spacing unit. A fluid
  value must resolve to a multiple at both audit viewports. Padding inside buttons
  and choice tiles is exempt; it follows the capital letters (`craft.md`).
- **Form build** (enquiry and contact forms on a site; not search, a single field
  with its button, or app screens): at 1440px and 390px, text fields and submit button of a form
  share one left and one right edge within 2px (a postcode may take half),
  every text field is at least 52px high, no input sits inside running text,
  the field border holds 3:1 against the panel, and in a group of choices each
  one is a box of its own at least 52px high, never a bare circle or checkbox
  with text beside it. A single consent checkbox is exempt. The look is described in
  `page-types.md`.
- **Drawing economy:** at most one counted `data-drawing` per page, on at most
  two pages of the site, none inside or on top of a photo, and a larger photo on
  the same page. Any `svg` or `canvas` over 160px in both directions carries the
  attribute. The values `map`, `chart`, `photo` (a canvas that renders a real
  photo or video), `client` (supplied artwork) and `frame` (device frame around
  a real screenshot) do not count.
- **Image-ratio economy:** content images use at most 2 distinct aspect
  ratios per page. Icons and logos under 64px do not count.
- **Row alignment:** text elements that sit side by side in one row (cells
  of a table row, children of the same flex row or grid row, overlapping
  vertically) share their
  first-line baseline within 2px; elements without text share their top edge
  within 2px. A price set larger than its service name still sits on the same
  baseline. Deliberate vertical centring of unequal blocks is not a row. Nor is
  a deliberate stagger: a vertical offset of at least 48px between two pictures,
  or between a picture and its text.
- **Section spacing:** the visible gap between consecutive sections, from the
  last content box of one to the first content box of the next, takes at most
  3 distinct values per viewport, within 4px, and two distinct values differ
  by at least a factor of 1.5. More values means the gaps were set section by
  section; two values close together (192 and 235) read as a mistake rather
  than a step, the same reason `craft.md` gives for the spacing set.
  A section with its own background counts from its background edge.
  Sections that touch or overlap (gap 0 or less) are not counted, so the
  rhythm-variation floor stays reachable.
- **No dead area:** in a section outside the hero whose content sits in two
  side-by-side columns, the shorter column's content is at least half as tall
  as the taller one. A short text beside a tall image leaves an empty band
  that reads as floating text.
- **iPhone edges, every page of a site:** `scripts/edge_check.py <built site
  folder or URL>` (in this skill's folder) ends with exit code 0. It checks the conditions of
  `site-structure.md` section 4 in every state a visitor reaches. No
  stated reason breaks this one: only the user can, with a `STRUCTURAL` line in
  `DECISIONS.md`. Exit code 2 means not checked, never passed.

These floors serve the chosen direction; they do not force one aesthetic.
Forcing every project into brutalism or Swiss would itself be a default.
