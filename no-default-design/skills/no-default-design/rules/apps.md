# App UI: which rules change, and which do not

This skill is written for sites. An app is a tool rather than a pitch, so some
rules translate and a few stop applying. Read this when the deliverable is app
UI, and say so when invoking the juror, because it judges against these rules
and not the site ones.

## What stops applying, and why

These are deliberate exemptions, not slack. Each is void for a site.

- **Hero thesis, hero discipline, the 30 percent negative-space floor.** An app
  has no marketing hero. A screen is composed around a task, not around scroll
  drama, and the opening view is usually the densest thing in the product.
- **Site structure, the homepage budget, the hero lower bound, section spacing and dead area.**
  `rules/site-structure.md` describes a website's pages and homepage. An
  app's structure is its task flow. Row alignment still applies, like the
  other alignment rules.
- **Form build.** It describes enquiry forms on a website. App forms follow their
  task, with the same field contrast and touch targets.
- **Section rhythm and layout-family economy.** Those govern a long landing
  page. A tab screen has one job and repeating a pattern down it is correct,
  not monotonous.
- **SEO, answer-engine and citation checks, legal pages.** Site concerns. The
  `seo-checker` agent has nothing to do here.

Negative space is not the goal on a data screen. Legibility and hierarchy still
are, and `craft.md` is where they come from: the type ratio, the spacing unit,
spacing as grouping and optical alignment all apply unchanged. Density without
those is not dense, it is cramped.

## What applies unchanged

Subject grounding, the banned defaults, the token system, one signature element,
and copy as design material all carry over exactly. The aesthetic still comes
from the subject's own world rather than from dashboard templates, and the most
common failure here is a screen that could belong to any app in any category,
which is the same failure this skill exists to prevent.

Two banned patterns deserve naming again because app work walks into them:
pages of identical rounded cards with a soft shadow, and emoji standing in for
icons. Both read as unfinished regardless of how good the rest is.

## What an app owes that a site does not

- **Touch first.** Interactive targets at least 44 by 44px with at least 8px
  between them. No hover-only affordance. No instant state change without
  feedback: every action gets a visible response.
- **Safe areas.** Notch, dynamic island, home indicator and status bar are
  respected. Content does not slide under them.
- **Consistency across screens.** The same element looks and is named the same
  everywhere, navigation is predictable, and back does what back should do.
  Inconsistency across screens is the app equivalent of an unresolved layout.
- **Platform conventions.** Know what iOS and Android users expect of
  navigation, gestures and system type, and do not fight the platform to be
  distinctive. Distinctiveness comes from the subject, not from reinventing the
  back gesture.
- **States are design work.** Loading, empty and error are three designs, not
  three afterthoughts. An empty screen is an invitation to act; an empty screen
  that says "No data" is a dead end.

## Verification differs too

The floor audit measures contrast, touch targets, type ratio, row alignment
and the token floors as usual. Every floor named in "What stops applying"
above is reported as not applicable rather than as a pass, so nobody later reads a pass as evidence
the screen was checked against them.

The juror scores distinctiveness, subject fit, hierarchy, slop and trust as
usual, and must be told it is judging an app. Without that it marks down a
screen for having no hero and for filling the viewport, which are correct
choices here. Hierarchy in an app means one clear primary action per screen, the
same principle as one focal point per viewport in `craft.md`.
