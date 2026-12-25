# Verification: measure first, then judge

Screenshots cannot verify contrast ratios, ch-widths, or pixel sizes. Never
delegate floor checks to visual judgment, and never ask a juror to do arithmetic
on a PNG.

## 4a: programmatic floor audit

Render the page with Playwright and run a script against the live DOM. Measure
every floor in `floors.md` at 1440px and 390px. The method
for each is in the `floor-auditor` agent file. The list is not repeated here,
because a copy goes stale. Output a pass/fail table.

Two floors resist exact measurement and stay best-effort: negative-space share
and one-label-per-intent. They appear in the same table with the method named. A
soft floor marked "pass" without a stated method is itself a failure.

Fix every failure, or record the subject-specific reason in `DECISIONS.md`,
before the juror sees anything. After the last fix run 4a again, so the saved
table belongs to the same state as the screenshots. A failed hero lower bound and the other
structural items in `site-structure.md` section 6 cannot be recorded away:
they need the user's approval, recorded as a `STRUCTURAL` line with their words
quoted, in the form `site-structure.md` section 6 gives. An empty image area is fixed before the juror round, never judged.

If several sites were built from one order, also run the greyscale comparison from
`subject-and-directions.md`, "Several sites at once".

## 4b: fresh-eyes juror, aesthetics only

Take desktop 1440px and mobile 390px full-page screenshots, plus one crop per
top-level section at each viewport. `scripts/shots.py` (in this skill's folder)
makes both from a file path or a dev-server URL:
`python3 scripts/shots.py <url or path> <project>/audit <YYYY-MM-DD>-<page>-r<N>`.
It finds sections by `section` and `data-layout-family`, the same elements the
floor audit counts. A full page shrunk to fit hides uneven gaps, misaligned rows
and floating text; the crops show them at real size. Spawn the `design-juror`
agent with only the screenshots and the items listed below: no code, no build
context, no knowledge of the effort invested. Self-review in the same context is
unreliable; you will approve your own work. If the platform has no subagents, open
a new conversation with only those inputs, or say that the review was skipped.

The juror judges only what numbers cannot capture. Threshold: every score at
least 7, which is its verdict GOOD. On NEEDS WORK, fix the named problems,
re-render, re-audit at 4a, re-judge, at most 3 rounds, then deliver with the
remaining critique noted honestly. If Distinctiveness or Subject fit is still
a 6 after that, do not call the page finished: show the user the page with the
score and the reason, and they decide. For a 6 there, repair the one thing the
juror names (carry the idea into a second section, or show where the colour
comes from) and keep the rest. On NOT GOOD, do not polish and do not
deliver: tell the user the design does not carry and propose what to rebuild,
the direction, or, if no score is below 6, a rework of all named flaws with
the direction kept, for an overloaded page the homepage by the budget in
`site-structure.md` section 3, or, for a subpage, its own element
(`page-types.md`). If a missing client photo is the only cause, no rebuild
helps: name the picture, point to the client's photo list, and let the user
decide whether the page goes live without it.

**Recalibrate after any model change behind the juror.** If the juror's model
alias now resolves to a newer version, run it once on a build it has already
judged before trusting new scores. Model changes move these scores more than
design changes do: in a controlled comparison, one unchanged page went from
first place to third on a judge-model swap alone. The threshold of 7 is
calibrated to a specific judge, and a new judge may read a 7 differently.

The juror checks subject fit and the slop list. It does not enforce asymmetry or
any single aesthetic as dogma.

## The juror rubric lives with the agent

The rubric is not duplicated here. It is the body of the `design-juror` agent
file `agents/design-juror.md` of this plugin, which is the version that actually
runs. Two copies would drift, and the one that drifts silently is the one
nobody executes.

Your job when invoking it is to supply the things the agent cannot know, four
required and one optional:

1. SUBJECT, one line from the subject block. If HARD BRIEF CONSTRAINTS fixes
   colours or a motif, add `Fixed by the client: <colours, motif>`
2. AUDIENCE, one line from the subject block
3. the banned-defaults list from `rules/banned-defaults.md`, without its
   "Own repetitions" section
4. DELIVERABLE, `site`, `site, subpage` or `app`. Use `site, subpage` for
   every page except the homepage, or the juror marks it down for the detail
   the homepage budget moved there. For an app the juror judges against
   `rules/apps.md`: no hero is expected and a filled viewport is correct.
5. REFERENCE QUALITIES, optional: the 3 to 5 qualities named in the reference
   pass, one line each, with the source. Phrase each as something visible in a
   screenshot ("tight display type against wide margins, as on X"), never as
   a goal or a rationale. The juror reports per quality whether it arrived.
   Without this item nothing checks that the reference pass reached the page.

Send screenshot paths and those items. Nothing else: no code, no diff, no
token system, no account of the design intent. The agent refuses input beyond
this scope, because seeing the intent makes it score the intent rather than the
result.

## Save both results in the project

After every round, write both viewport tables of the floor audit and the
juror's answer, verbatim, to `audit/<YYYY-MM-DD>-<page>.md` in the project
folder. One file per page and day, starting with `## Round 1`; later rounds on
the same day are appended as `## Round 2`, `## Round 3`, each with one line on
what was changed since the last round. The caller saves everything; neither
agent writes files.

Why: a result that only lives in the chat is gone with the session. Without
these files nobody can see which floor breaks or which juror complaint keeps
coming back across projects, and that pattern is the only evidence for
changing this skill. The screenshots the juror saw go into the same `audit/`
folder as `<YYYY-MM-DD>-<page>-r<N>-<viewport>.png`, section crops as
`<YYYY-MM-DD>-<page>-r<N>-<viewport>-s<NN>.png`.

## The final state is the one that counts

A verdict belongs to the page the juror saw, not to the page after the next
edit. Pages changed after the last juror round, or audited before the last
rebuild, have no valid result.

Before a page is shown as finished or delivered:

1. Take its screenshots again with the function from 4b, but into a temporary
   folder outside `audit/`. Writing into `audit/` would overwrite the reference
   and compare a file with itself.
2. Compare 1440px and 390px with those of the last round:
   `cmp <project>/audit/<date>-<page>-r<N>-1440.png <new file>`.
3. **Identical:** the juror's verdict holds. The floor table holds only if no
   HTML, CSS or script changed since it was measured, because target sizes and
   attributes do not show in a picture; otherwise repeat 4a alone.
4. **Different, or no screenshots of the last round in `audit/`:** run 4a and
   4b once on the page as it is now. Append the result as `## Final` and save
   its screenshots as `<date>-<page>-final-<viewport>.png`. The latest Final is
   the reference for the next comparison.
5. If the Final run finds something, at most one fix and one more run. After
   that: NOT GOOD is not delivered, as in 4b; NEEDS WORK is delivered only with
   the open points named to the user, and with a 6 in Distinctiveness or Subject
   fit only after they agreed.

A change in a shared file (stylesheet, header, footer, tokens) concerns every
page, so compare every page. Pages with motion or live data may differ without
an edit; then compare the two pictures by eye and say so in the audit file.

Until this is done, a changed page is reported as "changed after the last
review, not judged again", never with its old score.

## Fallback when rendering is unavailable

Say so explicitly. Run the floor audit as a static review of stylesheet and
markup, skip the juror, and deliver with the limitation noted. Save the static
table to `audit/` like a measured one, labelled static. Never silently skip
verification.

## Final check before delivering

- Was `review-checks.md` and the project's `FEEDBACK.md` checked against
  screenshots of this final state, with no row left at "no" that the user was
  not told about?
- Could this design belong to a different business in a different industry? Then
  it is not done.
- Does it contain a pattern from the banned-defaults list without either a
  stated subject-specific reason or an explicit client-brief mandate? Then it is
  not done. Both count as reasons; a mandate from the brief is recorded in
  `DECISIONS.md` like any other break.
- Do the screenshots of every page still match those of its last round in
  `audit/`, or was the page measured and judged again
  (`verification.md`, "The final state is the one that counts")?
- Does every subpage except the legal ones have its own element and a first
  screen that answers its question, does no photo lead two pages, and are
  prices, durations, address and hours the same on every page
  (`page-types.md`)?
- Is `FOTOLISTE.md` up to date, and is no line in `NOTES.md` still marked
  `UNCONFIRMED`? With open lines the site may be shown to the user, not go live.
- Is there exactly one signature element, with restraint everywhere else? Bold
  everywhere and bold nowhere both fail.
- Was it built from a picked or stated direction out of four? If Step 0 was
  skipped, start over.
- Did the floor audit run and pass, or are all breaks stated with reasons in
  `DECISIONS.md`? If verification was silently skipped, it is not done.
- Are the floor tables and the juror's answer saved in the project's `audit/`
  folder? In the static fallback: the static table plus one line saying the
  juror was skipped and why. A result that exists only in the chat counts as
  not run.
- Does every page meet `site-structure.md`: hero contents, visible
  navigation with the current page marked (not on an approved one-page site), footer with contact and legal
  links? Did the user approve every structural break in chat? If not, it is not
  done.
- Is any image area still empty or a flat fill? Then it is not done.
- Is anything drawn in code that `type-and-assets.md` never allows? Then it
  is not done.
- Do all pages of the site, side by side, differ in the build of their body, and
  does no form appear twice or at the same place (`page-types.md`)?
- Did `scripts/edge_check.py` end with exit code 0 on the final build? It runs
  anywhere Chromium runs, so "no iPhone here" is no reason to skip it.
- Was every page opened in Safari on an iPhone or in the iOS Simulator, in all
  nine states listed in `site-structure.md` section 4: both edges in the
  colour expected there, menu without gaps, header fading in and out? If not possible, was
  the user told?
- Was the site clicked through and watched in motion, on desktop and phone: no page
  change, link, menu or message that jumps or pops in ("Baseline transitions" in
  `motion-and-libraries.md`)? A screenshot does not answer this.
- Does every navigation item open its own page, and is the label in every button
  measured as centred (`craft.md`)?
- Was every form cropped and checked alone, and does the contact page differ from
  that of the last project (`page-types.md`)? If several sites were
  built, was the greyscale sheet compared?
- Is every photo listed in the project's `IMAGES.md`, with no line still marked
  `PREVIEW`? Does no image URL point to a photo site, and does no stock photo
  pass for the client's own people, premises or work (`photos.md`)?
- Does each hero show what its `HERO ANCHOR` line in `TOKENS.md` says?
- Does the `TOOLBOX` line in `TOKENS.md` match what is in the code?
- Does it survive the squint test in `craft.md`? If the element that
  should be first is not what remains visible at 10 percent opacity, the
  hierarchy is wrong and no colour adjustment will fix it.
