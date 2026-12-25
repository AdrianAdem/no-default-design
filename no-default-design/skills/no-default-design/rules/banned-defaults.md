Read this before proposing directions, and paste the pattern lists into the
juror prompt. The juror runs in a fresh context and cannot check for patterns it
was never shown.

# Banned defaults: known AI-slop patterns

These are the looks AI-generated design currently clusters around. They are not ugly;
they are *unchosen*. They appear regardless of subject, which is exactly why they read
as machine output:

**Palette & atmosphere**
- Warm cream background with high-contrast serif display and a terracotta/clay accent
  (near #D97757: Anthropic's own UI accent, an immediate tell)
- Near-black background with one acid-green or vermilion accent
- Purple-to-blue gradients, glassmorphism cards, glow effects as ambience
- Broadsheet look: hairline rules, zero border-radius, dense newspaper columns -
  legitimate for editorial subjects, a costume everywhere else
- The whole warm-neutral body-bg band (cream/sand/bone/parchment: light, low-chroma,
  warm-hued) as the translation of "warm/traditional/editorial" briefs. Warmth belongs
  in accent, type, and imagery: not the body background
- The premium-consumer reflex palette: beige/cream bg + brass/clay/oxblood accent +
  espresso near-black text. If the last project used this family, this one must not

**Layout & components**
- Hero = big headline + subline + two buttons + gradient blob, followed by three
  feature cards with icon-title-text, followed by a testimonial slider
- The hero-metric template: big number, small label, supporting stats, gradient accent
- Numbered markers (01 / 02 / 03) on content that is not actually a sequence -
  structure must encode something true about the content, not decorate it
- The uppercase tracked eyebrow above every section ("ABOUT" / "PROCESS" / "PRICING"
  in small caps with wide tracking). Mechanical cap: at most 1 eyebrow per 3 sections,
  countable before delivery; one deliberate kicker is voice, one per section is AI grammar
- Side-stripe accents: border-left/right > 1px as a colored accent on cards, callouts,
  or alerts: rewrite with full borders, background tints, or nothing
- Hairlines as the default separator: a rule under every row, list item, FAQ entry
  and footer band. Group by spacing instead (`craft.md`, "Backgrounds")
- Gradient text (background-clip: text on a gradient): decorative, never meaningful;
  emphasize via weight or size instead
- Nested cards (a form panel with its fields and choice tiles is not one); emoji as icons; identical rounded-2xl cards with soft shadows repeated
  down the page
- Div-built fake screenshots (fake dashboards, fake task lists, fake terminals made of
  rectangles): use a real screenshot, a generated asset, a real mini-component, or
  nothing
- Every section centered, every section the same rhythm
- Flames, water, tools, machines, hands or signs drawn in SVG or CSS in place of
  a photo. Icons, true maps, charts of real values, a flat label with real
  text, one plain labelled diagram and one clean geometric control or gauge are
  not on this list
- The contact template: phone number as the largest text, and the service area
  as a drawn circle, outline or grid with dots for towns
- Forms as leftovers: stacks of bare radio circles, fields of random width, half
  the area empty. Equally the form in costume: fields inside a sentence or a
  letter
- The flat-band page: a stack of full-width colour bands with the heading at the
  left, combined with at least two of these: a paragraph set in large type as
  its own section; rows of one big word at the left and one sentence at the
  right; the pair of filled button and underlined text link in several sections

**Typography**
- Inter/Poppins/Montserrat everywhere as the reflex choice
- Space Grotesk as the reflex "distinctive" escape hatch: convergence on the same
  "creative" choice across projects is still convergence
- Fraunces and Instrument Serif as the reflex "editorial" serifs: the two current
  LLM-favorite display serifs; same convergence one tier deeper
- Serif as the automatic answer to "creative/premium/editorial" briefs. Serif needs an
  articulated, subject-specific reason; otherwise default to a characterful sans display
- Mixed-family emphasis (a serif word dropped into a sans headline for "interest") -
  emphasize with italic/bold of the same family
- Same face at same weight carrying display, body, and UI with no deliberate pairing
- Pairing two similar faces (two geometric sans, two humanist sans): pair on a
  contrast axis (serif+sans, geometric+humanist) or use one family in multiple weights

**Copy**
- "Unlock / Elevate / Empower / Seamless / Effortless" marketing filler
- Vague benefit claims instead of concrete, specific statements about what the
  business actually does, for whom, where

**Stock clichés**
- People smiling into the camera, handshakes, folded arms with a hard hat,
  headsets, thumbs up, stacked stones with an orchid, floating icons, a laptop
  on a wooden table. A photo of the trade's own objects, materials or hand
  movements is not on this list, whatever its source

**Catalogue aesthetics**
Not individual patterns but a whole source class, banned for the parts of a page
that are supposed to distinguish the client: the hero, the signature element,
the layout concept.
- Anything lifted from a component catalogue or a prompt library: animated hero
  blocks, shimmer buttons, shader and gradient sections, ready-made "cinematic"
  scroll templates
- The premium-cinematic register itself: dark background, thin light type, a
  slow abstract WebGL form turning behind it. It reads as expensive and is one
  prompt away for everyone, which makes it the fastest-moving default here
- **Not banned, and often the opposite:** motion built on the client's own
  material, a product scrubbed against scroll, a real object revealing a detail,
  a process shown step by step. That needs assets nobody else has and does not
  arrive in a prompt. It is a signature-element candidate. The line is whether
  the moving thing is the subject or a mood; see `motion-and-libraries.md`
- Ambient backgrounds with no material behind them, whether from a fixed library
  or from a studio that generates a unique one each time. Uniqueness is not the
  property that matters, subject relation is. The same tools used with the
  client's own photograph, or one chosen by `photos.md`, as the base layer are
  not on this list at all; see `motion-and-libraries.md` for that distinction

The mechanism is distribution, not quality. A hand-crafted block copied into
thousands of projects stops being distinctive on the day it ships, however good
it was. See `motion-and-libraries.md` for which sources these are and for the
two uses of them that remain legitimate.

If any of these fits the brief genuinely, you may use it: but you must be able to say
why it is right for *this* subject, not just available.

**Maintenance rule: this list decays.** It is a snapshot of where AI output currently
converges; in months, models will converge somewhere else, and yesterday's "distinctive
escape" becomes tomorrow's default (Space Grotesk and Fraunces are already on the list
for exactly this reason). Remove pattern entries only when they stop appearing in AI
output, not when they become fashionable again.

Second source for the same rule, and a faster one: look at what currently sits
in the top categories of the public component and prompt catalogues. Those are
leading indicators. What is popular there today is what arrives in AI output in
the next few months, so a pattern trending there is a candidate for this list
before it has shown up in a single project.

## Your own repetitions

Repeating your own choices is the fastest way back to generic work. Keep a list
`OWN-REPETITIONS.md` in your workspace, not in this file: an installed skill is
replaced on every update. After a delivery, compare the project with the earlier
ones in three respects: palette family (ground light or dark and warm, cool or
neutral, plus accent hue), display typeface, and type of signature element. For
each repeat, add one line: `- <choice> - used in <project A>, <project B>`. A new
project takes a listed choice only with a subject-specific reason or a client
mandate. Do not paste this list into the juror prompt.
