---
name: no-default-design
description: Design or redesign a website, landing page or app screen so it does not look AI-generated. Shows four directions to choose from before writing code, then checks the rendered page with scripted measurements and a screenshot-only review. Use for new pages, redesigns and design reviews, or when asked why a design looks generic. Not for small fixes inside an existing design, backend work or charts.
license: MIT. Includes material adapted from Apache-2.0 works, see NOTICE.md.
---

# No Default Design

A model asked for a website gives the same answer to very different businesses.
This skill stops the first plausible design from shipping: the user chooses
between four directions before any code exists, and the finished page is
measured by script and then judged by a reviewer that sees only screenshots.

If a choice would look identical on an unrelated project, it is a default, not a
decision. Replace it.

Where the brief fixes a visual direction, follow it exactly: the brief wins,
even if it asks for something on the banned list. Where the brief leaves an axis
free, do not spend that freedom on a known default.

## Before you start

Set the effort or reasoning level high where the platform has one.

Read these, and only these, at the start:

- `rules/review-checks.md`, and the project's `FEEDBACK.md` if it exists
- `rules/subject-and-directions.md`
- `rules/site-structure.md` for a site, `rules/apps.md` for app UI,
  `rules/redesign.md` first if the project starts from an existing site
- the file in `industries/` that matches the business, if one does
- the file names in `styles/`; open those that could fit the subject

## Process

**0. Subject, sitemap, four directions.** Fill the subject block: subject,
audience, the page's one job, and concrete things from the subject's own world.
Fix the page set, navigation and homepage jobs. Present exactly four directions,
genuinely different, each with its own page build, and wait for a pick. The pick
approves the sitemap too. If nobody can answer, state your assumptions, choose
by the rule in `rules/subject-and-directions.md` and say which and why. Files in
`styles/` are starting points; at least one direction comes from none of them.

**1. Token system, before code.** Write `TOKENS.md`: 4 to 6 named hex colours
with the accent marked; typefaces for display and body (optional mono); one
border radius; the single component type that may carry shadows, or none; two or
three motion durations (one between 0.4 and 0.8s for page changes) with easing,
and the one staged moment or "no staged motion" with the user's yes; a one
sentence layout concept with its `LAYOUT` line (`rules/layout-options.md`) and
`CONTACT LAYOUT` line (`rules/page-types.md`); the signature element; a
`HERO ANCHOR /path: photo, <file>` or `type, <reason>` line per page with a hero;
the `SITEMAP`; a `TOOLBOX` line (`rules/motion-and-libraries.md`). Then write
the client's photo list (`rules/photos.md`).

**2. Generic-default test, twice.** Would a similar brief produce the same plan?
Then that part is a default. Could someone guess your look from "category, but
not the obvious thing"? Then the escape is a reflex too. Revise until neither.

**3. Build exactly to the plan.** Read `rules/craft.md` first. No ad-hoc values.
`rules/type-and-assets.md`, `rules/photos.md`, `rules/page-types.md` and
`rules/motion-and-libraries.md` when the build reaches those parts.

**4. Verify, measuring before judging.** `rules/verification.md`: the floor audit
(`floor-auditor` agent, floors in `rules/floors.md`), then the `design-juror`
agent on screenshots only. A check that could not run is reported as not
checked, never as passed.

## Principles

Long form, and which optional tools to open when: `rules/principles.md`.

**The hero is required.** The first screen carries an H1 that says what the
business does, its name, one visual anchor and the primary call to action.
Avoiding the hero template means drawing these differently, never dropping one.

**Real material before ambience.** In this order: the client's own photos; a
searched stock photo that never passes for the client's people, premises or
work; a generated image of something specific, only if a tool exists; large type
as a deliberate choice. Never gradient blobs, particle fields, abstract 3D or a
block from a component catalogue as the anchor. No empty image area reaches the
reviewer or the client.

**One signature element.** Spend the boldness there, keep the rest quiet, and
remove one accessory before shipping.

**Motion is deliberate or absent**, but state changes always transition.

**Copy is design material.** Plain verbs, specific claims, buttons that say what
happens. Every invented fact (price, duration, reply time) is listed in
`NOTES.md` as `UNCONFIRMED` until the client confirms it.

## Files this skill keeps in the project

| File | Holds |
|---|---|
| `SUBJECT.md` | subject block and reference qualities |
| `TOKENS.md` | the token system and sitemap |
| `DECISIONS.md` | every deliberate break of a floor or banned pattern, same commit (`templates/DECISIONS.md`) |
| `FEEDBACK.md` | the user's criticism, as yes/no checks |
| `NOTES.md` | unconfirmed facts, open points |
| `IMAGES.md`, `PHOTO-LIST.md` | photo sources and licences; photos the client should take |
| `audit/` | floor tables, reviewer answers, screenshots |

## Missing tools

Never substitute silently. Say what is missing: no browser means a static review
and no juror; no subagents means a fresh conversation for the juror or no
aesthetic review; no photo search means asking the user, not switching to a
typographic hero.

## Before delivering

- Floor audit run on the final state and passing, or every break in `DECISIONS.md`
- Juror answer saved in `audit/`, or the reason it was skipped
- `rules/review-checks.md` and `FEEDBACK.md` checked against final screenshots
- `scripts/edge_check.py` exit code 0 on the final build
- No empty image area, no `UNCONFIRMED` line left before going live
- Could this design belong to a business in another industry? Then it is not done

Responsive layout, visible focus, reduced motion and readable contrast are
baseline: build them in without listing them as features.
