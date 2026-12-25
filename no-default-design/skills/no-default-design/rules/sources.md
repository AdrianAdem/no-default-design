# Sources: where each rule comes from

Every rule in this skill is one of four kinds, and this file says which. Read
it when a rule is questioned, when a client asks why, or before changing a
rule: a rule backed by research is changed only with new evidence, a studio
decision can be changed by the user at will.

- **SOURCED**: a named source says this, and the source was read on the date
  given. The line states what the source actually says.
- **PARTLY**: a source supports the direction; the exact number or wording is
  this skill's.
- **STUDIO**: a decision of this studio with no outside source. It stands on
  its stated reason. Most come from the maintainer reviewing built pages; that
  evidence is private and not part of this repository.
- **UNCHECKED**: a common rule whose source could not be read when this file
  was written. Treat it as plausible, not proven, and do not quote it to a
  client as research.

Two more markers cover rules of thumb that designers commonly learn:
**REFUTED** where research contradicts them, **UNSUPPORTED** where no source
read for this skill backs them. Both are listed so they are not reintroduced
as reasons.

Sources read on 2026-12-20 unless dated otherwise. NN/g = Nielsen Norman
Group, nngroup.com/articles/.

## Refuted and unsupported rules of thumb

- **"Navigation menus at most 7 ± 2 items" (Miller's law).** REFUTED as a
  menu rule. NN/g (`short-term-memory-and-web-usability`, Nielsen 2009) calls
  it a common misconception: a visible menu is recognised, not recalled, so
  short-term memory does not cap its length. Longer menus are fine when
  needed; a menu made too short makes its labels abstract. What does limit a
  menu is in `site-structure.md`: the dropdown on mobile and label clarity.
- **"The golden ratio makes a layout pleasing or more usable."** UNSUPPORTED.
  NN/g (`golden-ratio-ui-design`, 2021) presents it as one aesthetic
  reference among proportion systems, makes no usability claim, notes that
  some designers consider it no more valid than others, and that it is hard to
  hold across responsive viewports. It stays usable as a type-scale ratio
  (1.618, `craft.md`), as Tim Brown uses it, chosen for fit with the content,
  never as a reason on its own.
- **"Nobody scrolls" / "everything must be above the fold."** REFUTED in its
  strong form. NN/g (`scrolling-and-attention`, 2018): 57 percent of viewing
  time is above the fold, 74 percent in the first two screenfuls, 81 percent in
  the first three. People scroll, but attention falls steeply, so priority
  content and the main CTA still belong at the top.

## Layout options (`layout-options.md`, read 2026-12-23)

| Rule | Kind | Source and what it says |
|---|---|---|
| Rank content by importance, then lay it out; order follows the visitor's question | PARTLY | NN/g `homepage-design-principles` (search summary): rank content first. The table of first questions is ours. No study of section order for small businesses found. |
| Hierarchical, modular or column grid by kind of content | SOURCED, guidance | NN/g `using-grids-in-interface-designs` (2022), no study cited. |
| Unequal and compound columns instead of twelve by habit | OPINION | A. Clarke, CSS-Tricks `beyond-12-columns` (2026): a fixed start leads to similar sites; twelve columns are not wrong. |
| Ratio columns; narrow extra column | OPINION | A List Apart `content-out-layout` (2014); Smashing `inspired-design-decisions-avaunt-magazine` (2019). |
| Few sizes, clearly different | PARTLY | NN/g `principles-visual-design`: no more than three sizes. The 1:1.5 step is ours. |
| Full width sparingly, close spacing groups pictures | OPINION | CSS-Tricks `getting-creative-with-images-in-long-form-content` (2025). "Once per page" is ours. |
| Decorative pictures do not alternate sides | SOURCED | NN/g `zigzag-page-layout` (2017): eye tracking on 4 sites, about 30 to 35 people per variant. With informative pictures both layouts worked. The author allows 2 to 3 rows. |
| Lists for comparing, cards for browsing | SOURCED, guidance | NN/g `cards-component` (2016), no sample size given. |
| No tiny thumbnails in lists | PARTLY | NN/g `image-vs-list-mobile-navigation` (2014): quick test on phones, no sample size. |
| Ways to show services, form arrangements | STUDIO | Maintainer's decision from reviewing built pages. |
| One question per step | PARTLY | GOV.UK `question-pages`: default for government services, no numbers. HubSpot reports 59 percent more conversions in one unnamed experiment (search summary). |
| Button aligned with the fields | SOURCED | Luke Wroblewski (2007): 23 people, six variants; buttons away from the fields were slower. Full width is ours. |
| No underlined fields | OPINION | A. Silver, Smashing `material-design-text-fields` (2021): full border, label outside. Google's own article could not be opened (403). |
| One form per page and request; two forms differ in arrangement; subpages differ in build, one style | STUDIO | Maintainer's decision from reviewing built pages. |
| Equal field widths | STUDIO | Maintainer's decision from reviewing built pages. |
| Drawings: one per page, two pages per site | STUDIO | Maintainer's decision from reviewing built pages. |

## Process and positioning

| Rule | Kind | Source and what it says |
|---|---|---|
| Ground choices in the subject, four directions before code | STUDIO | Maintainer's decision from reviewing built pages. |
| Distinctiveness as a goal | PARTLY | NN/g `aesthetic-usability-effect`: users rate attractive designs as more usable and forgive small problems, but not large ones. Supports investing in the look; also the reason distinctiveness never excuses missing basics (hero, navigation, contact). |
| Signature and colours point to the subject without explanation; no metaphor as signature; type effects stay readable | STUDIO | Maintainer's decision from reviewing built pages. |
| Toolbox: named sources opened when their trigger applies | STUDIO | Maintainer's decision from reviewing built pages. |
| Banned-defaults list | STUDIO | Maintainer's decision from reviewing built pages. |
| Juror threshold 7 | STUDIO | Maintainer's decision from reviewing built pages. |
| NOT GOOD from 5 down in Distinctiveness or Subject fit, or with three scores at 6 or lower; a single 6 is NEEDS WORK | STUDIO | Maintainer's decision from reviewing built pages. |

## Site structure and homepage (`site-structure.md`)

| Rule | Kind | Source and what it says |
|---|---|---|
| Homepage says at a glance who the business is and what it does | SOURCED | NN/g `homepage-design-principles` (2024, principle 2) and `top-ten-guidelines-for-homepage-usability` (2002, #1): failing to communicate purpose at a glance makes prospects leave. |
| A tagline that states what the business does, not "Willkommen" | SOURCED | Same two articles: one-sentence tagline that explicitly says what the site does; replace generic welcome greetings. |
| Logo and name top left, linking home; avoid a centred logo | SOURCED | NN/g `homepage-design-principles` 2.1 and 1.1. |
| Clear starting points for the 1 to 4 top tasks | SOURCED | NN/g top ten #4; 2024 article 4.2: visual hierarchy makes top tasks stand out. |
| Homepage carries little: top tasks only, detail one click deeper | PARTLY | NN/g `aesthetic-minimalist-design` (2021): every extra unit of information competes with the relevant ones; disclose detail progressively. `homepage-design-principles` 2.2 and principle 5: no walls of text, clutter damages homepage usability. `scrolling-and-attention`: 81 percent of viewing time falls in the first three screenfuls. `how-little-do-users-read` (2008): 20 to 28 percent of the words on an average visit, about 18 percent of any words added. `concise-scannable-and-objective-how-to-write-for-the-web` (1997): about half the words, 58 percent better measured usability. Read 2026-12-21. |
| Conventions fixed, layout free | PARTLY | Search summary of 2026-12-22, pages not opened: NN/g `consistency-and-standards` asks to follow web-wide conventions; logo top left and main navigation at the top are Nielsen's own examples. Which parts stay free is ours. |
| Seven page builds, three of them among the four directions | STUDIO | Maintainer's decision from reviewing built pages. |
| Homepage budget numbers: 6 sections, 550 words (aim 450), 3 list sections in a row | STUDIO | Maintainer's decision from reviewing built pages. |
| Primary navigation visible on desktop, no hamburger | SOURCED | NN/g `hamburger-menus` (179 participants): on desktop hidden navigation was used in 27 percent of cases against 48 visible, tasks at least 39 percent slower. `menu-design` item 1. |
| Mobile: always a dropdown menu behind a plain three-line icon, one header row, CTA once per screen | STUDIO | Maintainer's decision from reviewing built pages. |
| Mobile: the subject of the hero photo is visible without scrolling | STUDIO | Maintainer's decision from reviewing built pages. |
| Hero photo runs to the edges, header directly on it, no bar | STUDIO | Maintainer's decision from reviewing built pages. |
| Mark the current page in the navigation | SOURCED | NN/g `menu-design` item 5, named the most common mistake. |
| Plain, familiar labels; no invented names | SOURCED | NN/g `menu-design` item 7; `information-scent`: the label is the strongest cue, jargon and branded terms lower scent. |
| No "Mehr erfahren" / "Learn more" links | SOURCED | NN/g `homepage-design-principles` 4.1; `information-scent`: vague labels have low scent. |
| Headings front-load the informative word | SOURCED | NN/g `f-shaped-pattern-reading-web-content` and `menu-design` item 8. |
| Main CTA above the fold, priority content at the top | SOURCED | NN/g `scrolling-and-attention` recommendations. |
| No false floor: the first screen must signal that more follows | SOURCED | NN/g `page-fold-manifesto` and `scrolling-and-attention`; `common-region` adds that full-width colour blocks can create false floors. |
| Header stays visible while scrolling, phone and desktop | STUDIO | Maintainer's decision from reviewing built pages. |
| Sticky header small, opaque once scrolled, no drifting animation | SOURCED | NN/g `sticky-headers`. |
| Footer carries contact and legal links | SOURCED | NN/g `footers`: utility links (contact, privacy, terms) are the minimum. |
| No page links repeated in the footer; footer on its own ground | STUDIO | Maintainer's decision from reviewing built pages. |
| Phone number visible at most twice per page | STUDIO | Maintainer's decision from reviewing built pages. |
| iPhone Safari: one top colour per page, shared by strip, scrolled header and open menu; `html` coloured until the first paint; no delay on the `body` colour while scrolling | STUDIO | Maintainer's decision from reviewing built pages. |
| iPhone Safari: a sticky element gets its ground only in the upper part of the screen | STUDIO | Maintainer's decision from reviewing built pages. |
| Baseline transitions on every site | STUDIO | Maintainer's decision from reviewing built pages. |
| Buttons at least 12px from text beside, 8px above and below | STUDIO | Maintainer's decision from reviewing built pages. |
| Header ground fades in from about 24px and out again at the top | STUDIO | Maintainer's decision from reviewing built pages. |
| Every navigation item opens its own page | STUDIO | Maintainer's decision from reviewing built pages. |
| Footer at most two levels, no vague labels like "Ressourcen" | SOURCED | NN/g `footers`. |
| One page vs. subpages decided by content volume and search intent | PARTLY | NN/g articles on one-page sites could not be read (404). The decision rule in `site-structure.md` is the studio's, built on information scent and deep linking. |
| Contact: phone tappable (`tel:`), address, hours, reachable from every page | SOURCED | NN/g `contact-us-pages`, read 2026-12-21; the footer article lists contact info among the minimum utility links. The tappable link is common practice. |
| Impressum and Datenschutz linked from every page | UNCHECKED here | Impressum: § 5 DDG (formerly § 5 TMG). Privacy notice: Art. 13 GDPR. Neither re-read for this file; legal checks are out of scope. |
| Steve Krug, "Don't Make Me Think" (self-evident pages, conventions over novelty) | UNCHECKED | The book was not read for this file; NN/g `menu-design` item 17 ("avoid innovative or gimmicky navigation") covers the same point and is SOURCED. |

## Service, price and contact pages (`page-types.md`)

Read on 2026-12-21. The NN/g contact study had 20 business users on corporate
sites, so it supports local consumer pages by analogy, not directly.

| Rule | Kind | Source and what it says |
|---|---|---|
| Each subpage answers one question, has one element of its own; no photo leads two pages; closing call belongs to the page | STUDIO | Maintainer's decision from reviewing built pages. |
| Price and contact pages have their own first screen instead of a photo hero | STUDIO | Maintainer's decision from reviewing built pages. |
| Contact page without a fixed composition; number smaller than the H1; no drawn service area | STUDIO | Maintainer's decision from reviewing built pages. |
| Number and button stand together; on the contact page the number alone | STUDIO | Maintainer's decision from reviewing built pages. |
| Real photos of work and people instead of stock | SOURCED | NN/g `photos-as-web-content`: eyetracking, photos of real people and products are studied, stock photos of generic people ignored. `about-us-information-on-websites` (2019): realistic photography among the things that made companies appear authentic. |
| Show prices; for variable prices show typical cases, no calculator | SOURCED | NN/g `show-price` (2013): price is the first information need, users leave sites without it. `show-prices-for-common-scenarios` (2006): sample cases, with a gardening service as the consumer example. |
| Total price including VAT | SOURCED | § 3 PAngV, read at gesetze-im-internet.de. § 12 separately requires a price list for services at the place of business, with exceptions. Not legal advice. |
| Price list at most about 40rem wide or with row lines, first price in the first screen, right-aligned tabular figures | STUDIO | Maintainer's decision from reviewing built pages. |
| Questions come from customers, not invented | SOURCED | NN/g `faqs-deliver-value` (2014): made-up questions are a long-known mistake. The limit of four drafts is ours. |
| Contact page: phone and email as text, address linked to a map, availability and reply time | SOURCED | NN/g `contact-us-pages` (2019), guidelines 1, 3, 5, 12: at least phone number and email address, never only a form. |
| Entrance, bell, stairs, parking; entrance photo | STUDIO | Maintainer's decision from reviewing built pages. |
| Form only in addition to the phone, 3 to 5 fields | SOURCED | NN/g `contact-us-pages`, guidelines 7 and 8. |
| One column, no placeholder text, optional marked, few options shown openly, visible specific errors, input kept | SOURCED | NN/g `web-form-design` (2016), which names radio buttons for 2 to 3 options. Up to five, as tiles, is ours. |
| Boxed fields instead of a line underneath | PARTLY | Search summary of 2026-12-22, pages not opened: the Material components README for iOS says outlined and filled fields did best in Google's tests and the underline field tested poorly. Adam Silver (Smashing Magazine, 2021) criticises that conventional fields were not tested. |
| Choices as tiles, the whole box tappable, native radio underneath | PARTLY | Search summary of 2026-12-22: public design systems (NYC, EU) make the label part of the target. The tile look is a maintainer decision. |
| Field border 3:1 against the panel | SOURCED | WCAG 2.2, 1.4.11 Non-text Contrast, from the standard's known text, not reopened on 2026-12-22. |
| Fields of one width, own panel, 52 to 56px high, button as wide as the column | STUDIO | Maintainer's decision from reviewing built pages. |
| No fields inside a sentence | STUDIO | Maintainer's decision from reviewing built pages. |
| No flames, tools, hands and the like drawn in code | STUDIO | Maintainer's decision from reviewing built pages. |
| Several sites from one order: own sitemap, no shared layout code, greyscale comparison | STUDIO | Maintainer's decision from reviewing built pages. |
| Label above the field | SOURCED | NN/g `web-form-design`; Baymard `mobile-form-usability-label-position` (2013), 18 mobile shops. |
| Photo list for the client; a verdict counts only for the final state | STUDIO | Maintainer's decision from reviewing built pages. |

## Hero

| Rule | Kind | Source and what it says |
|---|---|---|
| Hero required: H1 says what the business does, one visual anchor, primary CTA in the first viewport; H1 at most 2 lines at 1440px, 3 at 390px | PARTLY | Homepage purpose, tagline and CTA-above-fold rules above are SOURCED; bundling them into one required hero is the studio's. |
| Hero at most 4 text elements, headline at most 2 lines | STUDIO | |
| Trust logos below the hero | STUDIO | |

## Typography (`craft.md`)

| Rule | Kind | Source and what it says |
|---|---|---|
| Running text 45 to 75 characters per line, 66 ideal | SOURCED | Bringhurst, *The Elements of Typographic Style*, via webtypography.net 2.1.2: 45 to 75 satisfactory for single-column text, 66 ideal. Baymard (`line-length-readability`): 50 to 75. WCAG 1.4.8 (AAA): at most 80. |
| Type scale from a base and a ratio | SOURCED | Tim Brown, "More Meaningful Typography", A List Apart: base from body size, ratio chosen for meaning, scale as tool not dogma. |
| Shallower ratio on mobile, e.g. 1.2 mobile / 1.333 desktop, interpolated | SOURCED | Utopia (`utopia.fyi/blog/designing-with-fluid-type-scales`): example 1.2 at 320px and 1.333 at 1500px; phone scales are more conservative. |
| At most 6 sizes plus display | PARTLY | NN/g `visual-hierarchy-ux-definition` recommends far fewer hierarchy levels (about 3 sizes, at most 2 large elements). The skill's 6 allows UI text; the hierarchy itself should use about 3 visibly different sizes. |
| Display-to-body ratio 4x desktop, 2.5x mobile | STUDIO | |
| Body line-height about 1.5 | SOURCED | WCAG 1.4.8 (AAA): line spacing at least 1.5 within paragraphs, paragraph spacing at least 1.5 times line spacing. |
| Display line-height 1.0 to 1.1, negative tracking on large type | UNCHECKED | Common typesetting practice; no source read. |
| German quotation marks (low opening, high closing) | SOURCED | Duden, Rechtschreibregeln, Anführungszeichen. |
| "z. B." with a space | SOURCED | Duden, Rechtschreibregeln, Abkürzungen. |
| Narrow no-break space in abbreviations and before units | STUDIO | Maintainer's decision from reviewing built pages. |
| Hanging punctuation, optical overshoot | UNCHECKED | Bringhurst and type-design practice; not read for this file. |
| Button text centred on the capitals, within 0.3px | STUDIO | Maintainer's decision from reviewing built pages. |

## Layout, spacing, hierarchy

| Rule | Kind | Source and what it says |
|---|---|---|
| Spacing is grouping; inner gap clearly smaller than outer | SOURCED | NN/g `gestalt-proximity`: proximity is among the strongest grouping cues and can override colour or shape similarity; whitespace is the main tool. |
| Prefer spacing over boxes and borders | SOURCED | NN/g `common-region`: containers are strong but to be used sparingly; overuse of borders and coloured boxes clutters. |
| Section separation by background value | PARTLY | Common region supports it; NN/g warns that full-width colour blocks can create false floors, so a background change must not look like the page end. |
| One focal point per screen; size beats colour | SOURCED | NN/g `visual-hierarchy-ux-definition`: scale, contrast and grouping build hierarchy, at most 2 large elements; squint test as the check. |
| Squint test | SOURCED | Same article. |
| Accent rare, at most 3 per viewport | PARTLY | NN/g visual hierarchy limits colours (2 primary, 2 secondary); the number 3 is the studio's. Von Restorff article not readable (404). |
| Spacing unit 4 or 8px, multiples only | UNCHECKED | Material Design's 4dp/8dp grid; pages did not render. Kept as studio practice. |
| At most 3 distinct section spacings | STUDIO | Maintainer's decision from reviewing built pages. |
| Elements in one row share a baseline | STUDIO | Maintainer's decision from reviewing built pages. |
| No dead area next to text in split sections | STUDIO | Maintainer's decision from reviewing built pages. |
| Rhythm variation, layout-family economy, image-ratio economy, negative space 30 percent | STUDIO | |
| Images align to grid edges | UNCHECKED | Grid-system practice; Müller-Brockmann not read. |

## Accessibility floors

| Rule | Kind | Source and what it says |
|---|---|---|
| Contrast 4.5:1 body, 3:1 large text | SOURCED | WCAG 2.2, SC 1.4.3 (AA). |
| Touch targets 44 x 44px at 390px | SOURCED, AAA level | WCAG 2.2 SC 2.5.5 (AAA): 44 x 44 CSS px. The AA minimum, SC 2.5.8, is 24 x 24 or equivalent spacing. The skill chooses the stricter AAA value on purpose, because its audiences include older users on phones. Apple's 44pt could not be read (page did not render). |
| Inline links exempt | SOURCED | WCAG 2.5.8 and 2.5.5 inline exception: target in a sentence or constrained by line-height of surrounding text. Under 2.5.5 a whole sentence used as a link is not exempt. |
| Reduced motion respected | UNCHECKED | WCAG 2.3.3 (AAA); not re-read. |
| No scroll-coupled transforms on touch | STUDIO | Maintainer's decision from reviewing built pages. |

## Images

| Rule | Kind | Source and what it says |
|---|---|---|
| Real client material first, treated rather than replaced | STUDIO | |
| Search for stock photos actively, hero first; at least three of four directions with a photo | STUDIO | Maintainer's decision from reviewing built pages. |
| Beauty before subject match when choosing a photo | STUDIO | Maintainer's decision from reviewing built pages. |
| Stock never passes for the client's own people, premises or work | PARTLY | § 5 UWG bans misleading advertising. No ruling on exactly this case found on 2026-12-21. |
| Photo sources and their licences in `photos.md` | SOURCED | Licence pages of Pexels and Unsplash and the Unsplash API guideline on hotlinking, read 2026-12-21. |
| No empty image area reaches the juror or the client | PARTLY | NN/g `homepage-design-principles` 3.2: show real examples of content. The ban itself is the studio's, after empty image slots dominated the reviewer's verdict in a test build. |
