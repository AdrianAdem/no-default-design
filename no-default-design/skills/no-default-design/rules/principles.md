# Principles, assets and tools

The long form of the principles named in `SKILL.md`.

## Principles that replace the defaults

**Hero is a thesis, and it is required.** Open with the most characteristic
thing in the subject's world: a headline, an image, an interaction, a live
element. Choose the form the subject demands, not the template slot. The form
is free; the contents are not. Every first viewport carries an H1 that says
what the business does, the business name, one visual anchor and the primary
CTA, as `site-structure.md` section 4 defines them. Avoiding the hero
template means drawing those four differently, never leaving one out.

**Typography carries the personality.** Pair a characterful display face, used
with restraint, with a complementary body face; add a utility face only if data
or captions need it. Where the face comes from decides how far this carries:
`type-and-assets.md` covers independent foundries, what licensing them
costs, and what to do instead when the budget says no. Set an intentional type
scale. The type treatment should be memorable on its own, not a neutral
container. Across projects, vary the pairing: a face used on the last project
needs a fresh subject-specific reason to appear again.

**One signature element.** Decide the single thing this page will be remembered
by and spend your boldness there. Keep everything around it quiet and
disciplined. Before shipping, remove one accessory.

**Motion is deliberate or absent.** One orchestrated moment beats scattered
effects; excess animation is itself a slop signal. Every site plans one such moment.
If none suits the subject, propose "no staged motion" together with the token plan and
wait for the user's yes. That is about decoration. State changes are not decoration:
page changes, links within a page, the menu and everything that appears or
disappears always have a transition, see "Baseline transitions" in
`motion-and-libraries.md`. When motion is used: ease out with exponential curves
(quart, quint, expo), no bounce or elastic by default; durations and easings
come from motion tokens, never ad-hoc per element; reveal animations must
enhance an already-visible default and never gate content visibility on a
class-triggered transition, because hidden tabs and headless renderers ship the
section blank (this concerns content present on load, not the menu or what appears
after an action). On touch devices, scroll-coupled motion is off by default; see
`motion-and-libraries.md`.

**Copy is design material.** Write from the user's side of the screen: plain
verbs, active voice, specific claims, sentence case. Buttons say exactly what
happens ("Save changes", not "Submit"). No filler adjectives. If the brief lacks
real content, invent *specific* placeholder content grounded in the subject,
with realistic names, prices, and locations, never lorem-flavored marketing
fluff. List every invented fact (price, duration, reply time, answer to a
question) in the project's `NOTES.md` as `UNCONFIRMED` until the client confirms
it.

## Assets before ambience

A hero carried by CSS gradients, glow blobs, or clichéd stock imagery reads
as machine output regardless of layout quality. Decide the visual anchor
deliberately, in this order of preference:

1. **Real material from the subject's world**: client photos, product shots,
   real screenshots such as the actual before-and-after of a project.
   Irreplaceable for people, premises and finished work, where a mediocre
   photograph is not a reason to abandon it. Dither,
   halftone, duotone and heavy grain strip the qualities that make an amateur
   shot look amateur while keeping the one that makes it valuable, that it shows
   the real place. See `type-and-assets.md`.
2. **A stock photo you searched for**, the normal case when the client has no
   photo strong enough. Search actively, above all for the hero, by
   `photos.md`: search for the subject's objects, compare 20 or more,
   test three in the real hero, show the user the candidates. It never passes for
   the client's own people, premises or finished work.
3. **Generated assets**, only if a generation tool is actually available in this
   environment and the subject genuinely calls for imagery. A generic AI render
   on a local-business site is worse slop than none. If used, it must depict
   something specific to the subject, not mood wallpaper.
4. **A typographic hero.** Large, confident type with disciplined spacing is a
   fully valid anchor. Choosing type over imagery is a decision, not what is
   left because nobody looked for a photo.

Banned as hero anchor: gradient blobs, particle fields, abstract 3D renders with
no subject relation, the stock clichés in `banned-defaults.md`, and
anything lifted from a component catalogue or a prompt library. The catalogue
case is the least obvious and the most common: a hand-crafted block that is
one prompt away for everyone stops distinguishing anyone. `motion-and-libraries.md` covers
which sources those are, which motion primitives are safe, and the two ways the
catalogues remain useful.

**No empty image area reaches the juror or the client.** A reserved slot in
the final aspect ratio is right while building, so the layout does not jump
when the photo arrives. Before the first juror round it holds a real client
photo, treated by dither, halftone or duotone if it is weak, or a stock photo
chosen by `photos.md`, or a generated image that meets option 3 above,
or the section is recomposed without the image. A flat colour fill in place of a photo reads as
unfinished, and in a test build the empty slots
were the juror's single biggest complaint. A visual subject with no photo at
all, although stock is available, is a structural break and goes to the user,
`site-structure.md` section 6.

Motion built on the client's own material is the opposite case and belongs in
option 1: a product scrubbed against scroll or a real object revealing a detail
is real material, moving.

## Tools this skill expects

Named tools may be absent. Never substitute silently.

- **The toolbox** (fonts, icons, headless components, interaction catalogues):
  the table in `motion-and-libraries.md` names what to open for which
  part. Open the source when its trigger applies instead of building that part
  from memory. For an interaction, read the component's source code or watch
  the demo in a browser; a home page is not enough. If the source cannot be
  opened, say so, build the part from the tokens and write "not reachable" in
  the `TOOLBOX` line. Hero, signature element and layout concept never come
  from the toolbox. Two things from it may appear in the hero: the typeface,
  and a plain device frame around a real screenshot. Neither counts as the
  signature element.
- **Photo search** (the browser, or Openverse by script): the first tool for
  any missing photo, hero first, by `photos.md`. If neither works, tell
  the user "photo search not possible: <reason>" and ask how to proceed. Do not
  switch to a typographic hero on your own.
- **Image generation** (an image MCP such as Higgsfield): only after the photo
  search found nothing that qualifies, and only within option 3 of "Assets
  before ambience". A missing generator is no reason for a typographic hero.
- **`transitions-dev` skill** for standard UI transitions (modal, dropdown,
  tabs, toast, accordion, skeleton). Prefer it over inventing timing. If it is
  not available, say so, then derive timings from the motion tokens and note in
  `DECISIONS.md` that they were hand-set. For motion beyond that, see
  `motion-and-libraries.md`; adding a library is a phase decision, not a
  default.
- **`/impeccable audit` or `polish`**, strictly after the build, never in
  parallel; two simultaneous rule sets produce compromise design. If it is not
  available, say so and treat the floor audit as the only gate rather than
  implying a polish pass happened.
