# Craft: making the chosen direction actually look good

Everything else in this skill removes defaults. That is necessary and it is not
sufficient. A page with no gradient, no cream serif, no card grid, one radius
and a restrained accent can still be ugly, and it will be ugly in a specific
way: unresolved. The safe patterns were doing work, they got taken away, and
nothing replaced them.

This file is what replaces them. It is the positive half, and it is the half
that decides whether a build looks made or merely compliant.

The floors are pass/fail thresholds. These are decisions, and they are where the
difference between a competent page and a good one lives.

Several of these decisions leave countable traces, and the floor audit counts
them: the number of font sizes, whether gaps are multiples of the unit, the
number of image aspect ratios, whether elements in a row share a baseline,
and how many different gaps separate the sections. The rest only shows in the rendered page.

## Type scale: pick a ratio, then use it

Do not choose sizes one at a time. Choose a base and a ratio, generate the
scale, and take every size from it. Ad-hoc sizes are the single most common
reason a page looks unresolved: nothing lines up with anything, and the eye
cannot tell what is a heading and what is emphasis.

Base 16px or 17px for body. Ratios worth knowing, and what they do:

- **1.2, minor third.** Tight. Many steps close together. For dense interfaces
  and data. Weak hierarchy on a marketing page.
- **1.25, major third.** The safe default for a content site.
- **1.333, perfect fourth.** Clear separation, still calm. Good general choice.
- **1.5, perfect fifth.** Dramatic. Few steps, each obviously different. Pairs
  with sparse pages and large images.
- **1.618, golden.** Very dramatic. The display size gets big fast; use when the
  headline is the design. Choose it for that drama, not because the golden
  ratio is supposed to please the eye: no source read for this skill supports
  that claim, see `sources.md`.

Generate six steps and stop. If you need a seventh, the page has too many
levels, not the scale too few. Six is the ceiling for all text including
labels and captions; the visible hierarchy itself should use about three
clearly different sizes, as the NN/g hierarchy guidance recommends.

Mobile takes a shallower ratio than desktop, because the same ratio that reads
as confident at 1440px reads as broken at 390px. A common pairing is 1.2 on
mobile and 1.333 on desktop, interpolated with clamp().

**The display size is not on the scale.** The hero headline sits above it, and
its size is chosen by eye against the space it occupies. That is the one
exception; everything else comes from the ratio.

## Vertical rhythm: one unit, multiples only

Pick a spacing unit, 4px or 8px, and make every vertical gap a multiple of it.
Not approximately: exactly. A page where gaps are 24, 32, 48, 64 reads as
composed; the same page with 22, 30, 47, 61 reads as sloppy even though nobody
can say why.

Build a spacing set of about six values and use only those. 4, 8, 16, 24, 48,
96 covers most pages. Two adjacent values that are close (24 and 32) will be
used interchangeably and stop meaning anything; prefer a set where each step is
visibly different from its neighbours.

## Spacing is grouping, and it beats every other cue

The distance between two elements is the strongest statement about whether they
belong together, stronger than a border, a background, or a card. Most amateur
layouts fail here rather than in typography.

The rule: **space within a group is always smaller than space around it**, and
by an obvious margin, not by a few pixels. An eyebrow 8px above its headline
and 96px below the previous section is unambiguous. The same eyebrow at 32 and
48 is a puzzle.

Practical consequence: when a section looks wrong and you cannot say why,
measure the gaps before touching anything else. Nine times in ten the inside
gap and the outside gap are too close in size.

**A label column is as wide as its longest label.** In a list of label and value, a
fixed half for each side tears short labels away from their values. Use
`grid-template-columns: fit-content(56%) minmax(0, 1fr)` with `subgrid` rows and a gap of
24 to 40px.

**A row that is a link looks like one without a mouse.** It gets its own surface and a
last line with an arrow that names the target. A hover effect alone shows nothing on a
phone.

**A button never touches its neighbours.** At least 12px to text or another button
beside it, at least 8px to text above and below. Measure it on every page, at 390px
too, where rows wrap.

This is also the answer to "should this be a card". Usually not. If the spacing
does the grouping, the card is decoration, and a page of cards is the most
recognisable default there is.

## Optical over metric

Measured alignment and perceived alignment are different, and the eye is right.

- Large type needs negative letter-spacing; the bigger it gets, the more.
  Around -0.02em at 48px, approaching -0.04em above 72px, which is also the
  limit the floors set. Body text at 16px needs
  none, and adding it makes text harder to read.
- Round shapes must overshoot flat ones to look the same size. A circle beside
  a square of equal measured height looks smaller.
- Text in a button is centred on its capital letters, not on the line box. How far
  the two differ depends on the typeface, so measure instead of guessing. After
  `document.fonts.ready`, set a canvas `font` to the computed font of the element that holds the text and take
  the cap height from `measureText("H").actualBoundingBoxAscent`. For the baseline,
  wrap the label's text in a temporary inline `span`, put an empty `inline-block` of
  zero size in it as first child, read the bottom edge of that, then undo both. Without
  the wrapper the probe is an item of its own in a flex button and reads wrong. The middle of the capitals (baseline minus half the cap
  height) lies within 0.3px of the middle of the button. If the label sits x px too
  high, which is the usual case, padding-top becomes x larger and padding-bottom x
  smaller, so the height stays. In four typefaces measured this way, the two
  paddings differed by 0.5 to 4.5px. With two lines, use the span from the top of
  the first line's capitals to the last baseline.
  Check every kind of button and tile.
- A line of text left-aligned to an image edge looks indented, because the
  glyph's side bearing adds space the image does not have. Pull it left by a
  hair, or align to the glyph rather than the box.
- Punctuation at the start of a line (quotes, bullets) hangs into the margin in
  good typography. Flush with the text looks like an accident.

None of these are visible individually. All of them together are the difference
between typeset and typed.

## Line length and measure

Running paragraphs between 65 and 75ch. Below 45ch the eye jumps back too
often; above about 85 characters it loses the line return, and 75ch keeps a
margin to that. The floor is the wider band of 45 to 75ch for running
paragraphs; table cells, captions and FAQ answers are short by nature and not
measured. The craft part is what to do when the layout fights it.

A full-width section does not mean full-width text. Constrain the text column
and let the background, image or rule run wide. A 1440px viewport with text
edge to edge is unreadable no matter how good the typeface is.

Line-height moves inversely with size. Body around 1.5 to 1.6, subheads 1.3,
display 1.0 to 1.1. Display type at 1.5 looks like a paragraph that lost its
paragraph. And line-height tightens as measure narrows: a 45-character column
wants less than a 75-character one.

## Composition: the page needs one focal point per screen

At any scroll position, one thing should be clearly first. Not two. If two
elements compete, the eye ping-pongs and the section feels chaotic even when
every element is well made.

Ways to make something first, in order of strength: size, then position, then
contrast, then colour. Colour is the weakest and the most overused. If the only
thing making your CTA primary is that it is the accent colour, it is not
primary.

**Asymmetry is a tool, not a virtue.** A centred layout is a decision when the
content is one idea; it is a default when it is applied to everything. The test
is the same as everywhere else: could the section be centred for a reason you
can state?

**Lettering stays readable.** An effect on type (cut into lines, distorted,
dissolved, cropped) may change how a word looks, never whether it can be read
at first glance. Words that have to be guessed look like a display error, and
at headline size they also compete with the headline.

## Images sit in the grid, not next to it

An image that does not align to something is the fastest way to make a page
look assembled rather than designed. Every image edge should align with a text
edge, a column boundary, or the viewport edge (full-bleed). An image inset by
an arbitrary margin from everything is the problem.

Aspect ratios: pick two for the whole page and reuse them. Four different
ratios in one layout reads as accidental.

Full-bleed is a strong move and works best when it is rare. One full-bleed image
in a page of constrained ones is a moment; five is a slideshow.

## Colour: build the palette as a system, not as a list

Four to six hex values is the floor requirement. The craft part is their
relationship.

Choose one background, one foreground, and one accent, then derive the rest by
adjusting lightness of those three rather than picking new hues. A palette built
from three hues with lightness variants holds together; a palette of six
unrelated hues does not, regardless of how nice each one is.

Hues need a source the visitor can see: the material, the product, the place,
a condition the page visibly shows, or the client's existing brand. A hue that only makes sense once its name in
`TOKENS.md` is read is arbitrary to everyone else. The test is in
`subject-and-directions.md`, "The link must be visible".

Neutrals are not grey. Tint every neutral slightly toward the background hue.
Pure #888 next to a warm background looks dirty, and this is a very common tell.

The accent earns its use by being rare. Three appearances per viewport is the
cap the floors set; two is often better. The strongest pages use the accent once above the
fold.

## Backgrounds: change value, not decoration

To separate sections, change the background value rather than adding borders,
shadows or cards. Two or three background values across a page, alternating
with intent, is more effective and quieter than dividing lines. Not every
section gets its own band; see the flat-band page in `banned-defaults.md`.

The same holds inside a section. Rows, list items, columns, FAQ entries and
footer bands are separated by space, not by a hairline each. Where a row only
reads with a rule under it, the layout is the problem: usually label and value
stand too far apart, so move them together. A line stays where it marks
something to use (field, outline button, the ring around a plus that opens an
answer) or an edge that would vanish
(a light screenshot on a light ground).

If two adjacent sections have the same background, they read as one section.
That is either the point or a mistake; decide which.

A full-width block of flat colour can also read as the end of the page, a
false floor, and visitors stop scrolling there. Let content cross or touch
the change of background, or make the next section start inside the
viewport.

## Micro-typography follows the content language

Text set by the rules of the wrong language looks typed, not typeset, and
readers of that language notice before they can say why. Set the `lang`
attribute on the page to the language of the content, then apply that
language's conventions. The browser only hyphenates and picks quote glyphs
correctly when `lang` is right.

For German content, as a worked example of what to check in any language:

- `lang="de"` and `hyphens: auto` on body text. German compounds overflow
  narrow columns on a phone without it. Keep hyphenation off headlines; break
  those by hand or with `text-wrap: balance`.
- German quotation marks, opening low and closing high: U+201E and U+201C,
  with U+201A and U+2018 inside a quotation. Straight quotes in running text
  are the most visible sign of unset copy.
- A typographic apostrophe, U+2019, not the straight one.
- A narrow no-break space, U+202F, inside abbreviations such as "z. B." and
  "d. h.", and between a number and its unit or percent sign, so the pair
  never splits across a line.
- Thousands with a point and decimals with a comma: 1.250,00 with the euro
  sign after the amount, separated by a no-break space.
- Ranges written with "bis" (9 bis 18 Uhr). The house rule for copy bans em
  and en dashes, so the typographic range dash is not an option here.

For any language: `text-wrap: pretty` on paragraphs to avoid a single word on
the last line, and no double spaces. Where the content is English, use curly
quotes and the same apostrophe.

## Sources

Where each rule in this file comes from, and which ones are studio decisions,
is in `sources.md`.

## Before you call it done

Three checks that catch most of what the floors miss:

**Squint at it.** Blur your eyes or drop the screenshot to 10 percent opacity.
What remains visible is the actual hierarchy. If the thing that should be first
is not the thing that survives the squint, the hierarchy is wrong, and no amount
of colour adjustment fixes it.

**Measure two gaps.** Pick a group and the space around it. If the inside gap is
more than about half the outside gap, the grouping is not reading.

**Look at it on the phone first, not last.** Most of these pages are seen at
390px. A layout designed at 1440px and squeezed down loses its hierarchy in the
squeeze, because the size relationships that carried it no longer fit.
