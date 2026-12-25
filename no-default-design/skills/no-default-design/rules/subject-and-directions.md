# Subject block, reference research, and Step 0

Read this before proposing any direction. Directions that ignore the subject
block are invalid.

## Per-project subject block, filled before Step 0

If information is missing, ask, or state explicit assumptions before proceeding.

    SUBJECT: [what the business or product concretely is: specific, not category]
    AUDIENCE: [who lands on this page, in what situation, on what device]
    PAGE JOB: [the single action or outcome this page exists for]
    SUBJECT'S WORLD: [3-5 concrete things from its physical or cultural world:
      materials, tools, colors of the actual environment, vocabulary, rituals]
    REFERENCE SITES: [2-3 real sites whose *specific qualities* to draw from:
      name the quality, e.g. "type rhythm of X", "restraint of Y", never clone]
    SIGNATURE CANDIDATE: [1-2 ideas for the one element this page will be
      remembered by. If the subject has a physical product or process worth
      watching, motion on real footage of it is a strong candidate: see
      motion-and-libraries.md]
    HARD BRIEF CONSTRAINTS: [anything the client fixed: colors, fonts, content]

SUBJECT'S WORLD is the row that decides whether the directions come out
distinctive or interchangeable. Push hardest there. "Local business" is
unusable: what exactly, for whom, where, what does the room look like?

When the block is filled through an interview, ask the questions one at a time,
never as a block. Collected questions get blanket answers, and a blanket
answer carries no design decision.

## Reference research before proposing directions

If web access is available, ground the four directions in current real-world
work instead of training-data memory. Before Step 0, spend a short research pass.
Which source depends on what you are looking for:

**Built sites**, for what wins now rather than what everyone already copies:
awwwards.com, godly.website, siteinspire.com. Plus one or two real sites from
the subject's own industry, to know what the audience is used to and where to
deliberately differ.

**Raw visual material**, which is where a direction actually comes from:
cosmos.so, savee.it, are.na. These hold the posters, spreads, treatments and
type specimens that finished sites are built out of, so they are the better
source when the direction is still open. A finished site shows you a solution;
these show you the ingredients.

**Component craft**: mobbin.com. **Motion**: motionsites.ai, when the direction
calls for a signature moment.

**Naming and dating an aesthetic**: cari.institute indexes aesthetics with an
earliest known example and an end of popularity. Useful twice over. It gives a
family a name that already exists instead of one you invented, and the dates
tell you whether a look is arriving, current, or in its revival phase, which is
a different design decision each time. Note their attribution policy: it is a
research index, not an asset library.

Rules for using references:

- Collect 3 to 5 references in total. For each, name the one specific quality
  you are taking: a type treatment, a rhythm, a way of handling imagery. Never
  clone a layout. When every reference has a named quality, research is done; do
  not keep browsing. Name what you took and from where in the rationale.
- References must serve the subject. Pick them for fit with this brief, not for
  general impressiveness. An award-winning crypto aesthetic on a beauty studio
  is still a costume.
- Research feeds the four directions; it does not replace them.
- With no web access, say so and proceed from the guidelines alone. Do not
  invent fake references.

## Step 0: four directions before building, mandatory

Before building the site, propose exactly 4 distinct visual directions tailored
to this brief. A throwaway page for testing hero photos is allowed and is not
the build. Each direction as one line, with its candidate photo shown as an
image:

    [Name] - bg: #HEX / accent: #HEX / display: [face] + body: [face] /
    hero: [photo: source, photographer, pixel size | type only] /
    LAYOUT: [the line from layout-options.md] + homepage sections in order /
    signature: [one element] - [one-line rationale tied to the subject]

Rules for the four:

- Genuinely different from each other: different mood, different era, different
  visual tradition, not four variations of one idea.
- At least one must feel risky or unexpected for the industry.
- None may use a pattern from `rules/banned-defaults.md`.
- For a business people can see, at least three of the four have a photograph in
  the first screen, each shown with its actual candidate photo. How to search
  and choose is in `rules/photos.md`.
- Before naming the faces, read the typeface row of the toolbox table in
  `rules/motion-and-libraries.md`. The faces are fixed with the pick.
- Each rationale must reference the subject's world, not design trends. If you
  cannot bind a direction to a concrete detail from the subject block in one
  sentence, it is generic; replace it.
- **The link must be visible, not only explained.** Imagine the first screen
  with every word covered, shown to a customer who has not read the rationale.
  Signature and colours still have to point to this kind of business. For a
  bakery, "crust brown, because the page is built around a cut loaf" passes:
  the loaf is there to see. "Pale blue, because flour dust looks blue at dawn"
  fails: it may be true, and nobody sees flour.
- **Show a thing, not a metaphor.** The signature shows an object, a place, a
  person or finished work that the customer would recognise. An abstract idea
  (flow, growth, connection, clarity), or a play on the
  company name, may guide the motion or the copy, but it is not a signature.
  Type can be the signature when its setting is itself a thing the customer
  knows from this business: a price board, a delivery note, a scale with real
  values. Large type without such a form is still a valid hero anchor, but then
  something else on the page has to show the subject. A motif or colour fixed
  in HARD BRIEF CONSTRAINTS is exempt. Show the object in a photo; what may be
  drawn at all is in `type-and-assets.md`, "Pictures drawn in code".
- **When the business sells something that cannot be drawn**, such as websites,
  consulting or software, the visible material is the finished work, or the
  person at work or in their place; a neutral portrait could belong to any
  consultant. Ask the user for it before Step 0. If there is none, say so with
  the four directions and build them on a real object the customer handles with
  this business, such as the quote, the price list or the appointment card.
  Search for a photo of that object by `rules/photos.md`.

Above the four lines, show the `SITEMAP` from `rules/site-structure.md`: pages,
navigation and homepage jobs are the same for all four. How the homepage is
built is not: each direction brings its own page build and section order
(`site-structure.md`, "Page builds") and its own `LAYOUT` line
(`layout-options.md`). Four palettes on one skeleton are one direction.

**Stop and wait for the user to pick one. Then implement only that direction**
(more than one picked: "Several sites at once").
If the environment cannot pause, pick the direction that scores best on the
generic-default test, for a business people can see only among those with a
photograph. State which one and why, then build it.

For projects worth the extra time, offer to build four rendered variants (hero
plus first section per direction, in `variants/v1` to `v4`, comparable side by
side) instead of four written descriptions. Hex codes read differently than they
look.

## Several sites at once

Applies when one order asks for several sites, or when the user picks more than
one direction to be built as sites. For a real client, several picks are
variants of one company; name, facts and `SITEMAP` stay shared and this section
does not apply. Step 0 runs once for the order and each picked direction becomes
one site. Then write a subject block and `SITEMAP` per site, show them all in one
message and wait for the user's yes.

One shared `SITEMAP` is right for comparing four directions. Built out, it
produces one site in several colours: different names, typefaces and palettes on
one stylesheet, one page list and one form.

- **Each site starts from its own block.** Own company, specialisation, main
  visitor and `PAGE JOB`, then its own `SITEMAP` and its own page build from
  `site-structure.md`. Two companies with the same services for the same visitor end up as
  the same site.
- **Each is another kind of website**, meaning the visitor uses it differently:
  one service that ends in a call, a booking site, a list of jobs with prices,
  a guide that answers questions, a portfolio if real photos of work exist. `site-structure.md`
  still holds for each: the homepage jobs stay; their order, form and weight
  change.
- **No shared layout code.** Shared may be the reset, font loading, form logic
  and test scripts. Header, columns, section padding, buttons, form, contact
  page, closing block and footer are written per site. A common `base.css` or
  page template that sets them causes the sameness.
- **Compare before building.** Put a table into `DECISIONS.md`, one column per
  site, one row each for: kind of website, homepage section order, hero
  composition, header, buttons and links, form, contact page, footer. Any two
  sites differ in the first two rows and in at least four of the other six.
  Another colour, typeface, photo or wording is not a difference. A form counts
  as different when its questions and its position or neighbour differ; a header
  counts by what it contains and how it is arranged.
- **Compare after building.** Put the 1440px homepages side by side in greyscale
  with the heroes covered, then the contact pages. Give the sheet to a
  general-purpose agent with fresh context, not to the `design-juror`, which
  sees one site at a time. Ask only: "Leave out logo position, visible
  navigation and footer contents, which are required. Are these built on one
  template, yes or no? Name the shared parts." Save sheet and answer in
  `audit/`. On a yes, rebuild the named parts, not the colours; after two rounds
  show the user the sheet.

## Generative exploration tools, for widening only

Tools such as variant.com generate a continuous stream of rendered design
options from a one-line brief, and some can lift the visual DNA off one design
and apply it to another. The browsing feels like an inspiration board, and the
difference from one matters here: a board shows you what people made, a
generator shows you what a model produced from the same distribution that
produces the defaults this skill exists to avoid.

That makes it a good divergence tool and a bad selection tool.

- **Use it to widen the search.** Scrolling thirty rendered options in a few
  minutes surfaces layout and register combinations you would not have written
  down, and it beats staring at a blank canvas. Treat what it shows as a
  provocation, the same way a reference screenshot is one.
- **Do not pick a direction from it.** Picking the one that looks best means
  picking the most typical output, which is the mean of AI design. Every
  direction still has to bind to a concrete detail from the subject block in one
  sentence, and an option lifted whole from a generator will not.
- **Style transfer is only as good as its source.** Pointed at something you
  brought, a reference from your own library, it transfers a look you chose.
  Pointed at another generated design, it compounds the generator's own bias.
- **Never let it stand in for Step 0.** Four generated options are not four
  directions. A direction carries a rationale tied to the subject; an option
  carries a screenshot.
