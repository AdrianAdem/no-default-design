# Where type and assets come from

The skill says the display face should be characterful and the hero should be
real material from the subject's world. This file is about where those actually
come from, because "pick a characterful face" and "use real material" both
quietly fail at the same point: the default source.

## Type

The default source is Google Fonts, and its most-used families are the fastest
route back to generic. Not because they are bad, several are excellent, but
because a face that appears on millions of pages carries no signal.

**Independent foundries are the lever here.** A small foundry sells a face that
a few hundred projects use rather than a few million. notyourtypefoundry in
Rotterdam is one example: a one-person operation focused on unconventional type,
the sort of face that makes a page recognisable on its own. There are many
others; the point is the category, not the name.

To find them, fontsinuse.com is the better entry point than a foundry list. It
shows typefaces in real published work, indexed by foundry and by project, so
you can start from a specimen you like and follow it to its source. It also
shows the face doing a job rather than sitting in a specimen sheet, which is
what you actually need to judge, and it doubles as evidence when a client asks
why this face and not a free one.

What that costs, stated honestly because it decides whether it is usable:

- A licence is per project and priced per foundry. Budget it into the quote
  rather than discovering it after the direction is picked.
- Web licences and desktop licences are separate. Buy the one the deliverable
  needs.
- Many small foundries no longer offer trial fonts, notyourtypefoundry among
  them. You choose from specimens, not from a test drive.
- A licence is bought for a named client project. Do not carry a face from one
  client's project into the next one on the same licence, and do not build a
  personal library of licensed faces to reuse.

Where the budget does not allow a licensed face, the fallback is not "any Google
font". It is a less-used open-source face, and the display slot then does less
work while the layout concept or the signature element does more. Say that
trade-off out loud in the direction rather than letting it happen silently.
For a warm, approachable subject, Allo (allo.joshpuckett.me, SIL Open Font
License) is one candidate; compare it with at least two other less-used open
faces before choosing. The limits on reusing it are in the toolbox section of
`motion-and-libraries.md`.

Across projects, vary the pairing. A face used on the last project needs a fresh
subject-specific reason to appear again, and repeated pairings belong on the
banned-defaults list like any other self-repetition.

## Loading the face

A licensed display face that arrives late and shoves the headline sideways
reads as cheap, whatever it cost. How the font loads is part of how it looks.

- **Self-host, as WOFF2.** No request to a font CDN. That is faster, and for
  German clients a remote Google Fonts request before consent is a known
  warning-letter risk, so the compliance check wants the same thing.
- **Ship only what the page uses.** Subset to the character set of the content
  language and load only the weights in the token system. Where three or more
  weights of one family are needed, one variable file usually weighs less.
- **Preload the display face and nothing else.** It carries the first screen.
  Preloading every file competes with the hero image for the same bandwidth.
- **Match the fallback to the face.** Declare a fallback `@font-face` on a
  system font with `size-adjust`, `ascent-override` and `descent-override`
  tuned to the real face, so the swap does not move a single line. Without it
  the headline reflows when the font arrives, which is the jump people see.
- **`font-display: swap` for the display face, `optional` or `swap` for
  body.** Invisible text while a font loads is worse than a brief fallback
  that occupies the same space.

Check it the way a visitor meets it: throttle the connection, reload, and
watch the first two seconds on a phone-sized viewport. A headline that changes
width is a failure of this section, even when every floor passes.

## Pictures drawn in code

SVG, CSS or canvas never stands in for a missing photo. Drawing is the cheapest
picture a model can make, so it appears wherever a photo is missing and is then
repeated through the site as a "signature", with shapes that overlap messily and
read as machine output.

- **A little is fine, a lot is not.** At most one drawing per page and at most
  two pages of a site with one. The second is another drawing with its own
  content, never the first one again, cropped or recoloured. No drawing lies on
  a photo. A page with a drawing also has a photo that is larger. Icons, logos,
  true maps and charts of real values do not count.
- **Mark each one:** every drawn object carries its own `data-drawing="<what>"`,
  not a wrapper around several, so the count is measured. Two objects that show
  one comparison, such as air in and air out, share one. A round dial may return
  on the second page if it shows other values.
- **If the drawing is the signature,** what returns in other sections is its
  colour, its type or its way of ordering content, never the drawing.
- **Never drawn:** flames, water, burners, tools, machines, hands, people,
  vehicles, food, and signs or tags that carry a headline. Nor a service area
  as a circle, outline, grid or dots (`page-types.md`, "Contact page").
- **Allowed:** plain icons, a map with true streets, a chart of real values, a
  plain device frame around a real screenshot, a flat label whose text is the
  content (a rating plate explained line by line, never carrying the headline),
  one clean geometric object that the visitor operates or reads a value from, and
  one plain labelled diagram that explains what no photo can show, such as where
  the power company's line ends; a house may appear in it as an outline. A round dial the visitor operates or
  reads is fine. Labels, objects and diagrams count as drawings under the limit
  above.
- **Not affected:** artwork the client supplies or orders from an illustrator.

When a section seems to need a picture, search by `photos.md`, also for a small
section. If nothing qualifies, carry it with type and space or merge it into its
neighbour. A section that only exists for its drawing goes.

## Treating real material

The asset hierarchy puts the client's own photos first, and the usual objection
is that they are mediocre: a phone snapshot of a treatment room, a product on a
cluttered desk. That objection is why so many projects end up on clichéd stock
imagery or on ambience.

When the client's photo cannot carry the hero, search for one by `photos.md`.
For people, premises and finished work the client's photo stays, and treatment
is how it gets good enough. Dither, halftone, ASCII, duotone, posterisation and
heavy grain all do the same thing: they remove the qualities that make an
amateur photograph look amateur, sharpness, colour accuracy, incidental
background detail, and keep the thing that makes it valuable, which is that it
shows the real place, product or person.

Ditther (ditther.com) is a browser tool for exactly this, with a large effect
set and local processing, so client photos never leave the machine. That last
part matters for the client conversation and for the DSGVO check.

Two rules for using it:

- **The treatment is a direction decision, not a rescue.** Halftone belongs in a
  project whose direction has a print lineage. Applying it to save a bad photo,
  in a direction that has nothing to do with print, produces a page wearing a
  costume. Decide it at Step 0 and record it in the token system.
- **One treatment, applied consistently.** Two different effects across a page
  reads as indecision. This is the same discipline as the font-economy floor.

The subject relation survives treatment, which is the whole point: a dithered
photograph of the actual studio is still the actual studio. A generated
background is not, no matter how it is processed.

## Judge the use, not the tool

Ditther is a treatment tool by construction: you bring an image and it operates
on it. Layer-based background studios such as Pryzm are both, depending on how
they are driven. Fed a photograph as the base layer, with effects
over it, they do the same job. Run on gradient and glass alone, they produce
ambience, and a unique result is still ambience.

So the question to ask of any of these tools, including the ones that do not
exist yet, is not what it is called but what sits in the base layer:

- **Material the client gave you, or a photo chosen by `photos.md`**, treated:
  extends the subject. Allowed, and often the strongest hero available.
- **Nothing, or a generated fill**: ambience. It has no subject, and the final
  check asks whether the design could belong to a different business in a
  different industry. Ambience always could.

Two things worth knowing about the layer-based studios where they are used
correctly. They export a live component rather than a frame sequence, so a hero
does not cost several megabytes and stays sharp at any viewport, and rendering
happens locally, so a client photograph never leaves the machine.
