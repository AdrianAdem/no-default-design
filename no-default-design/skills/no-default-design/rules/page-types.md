# Page types: service, prices, contact

For every page except the homepage and the legal pages. Read it when planning
the `SITEMAP` and again before building a subpage. `site-structure.md` still
holds: navigation, footer and structural breaks are the same on every page.

Reason: when rules describe the homepage only, the subpages repeat its hero, its
closing band and its layout with new text.

A visitor often lands on a subpage straight from a search and never sees the
homepage. Each page therefore answers one question completely.

| Type | The visitor's question |
|---|---|
| Service | Is this right for me, what does it cost, what happens? |
| Prices | What does it cost? |
| Contact | How do I reach you, and how do I get there? |

Other pages (about, gallery, overview of services) follow "Every subpage"
below and take their first screen from `site-structure.md` section 4. A
one-page site applies the parts on prices, contact and forms to its sections.

## Every subpage

- **One element of its own.** Each page has one thing no other page on the site
  has, taken from the content of that page: the entrance on the contact page,
  the sequence of a treatment on its service page. Name it in the `SITEMAP`
  line of the page as `Own element: <what>`. On that page it takes the
  role of the signature element; there is no second one beside it.
- **No photo leads two pages.** A hero photo appears as a hero once per site.
  The second time it tells the visitor nothing and makes the page look like a
  copy. For a service page without a second good photo, search again by
  `photos.md`; if nothing qualifies, ask the user, because a service page without
  a photo is a structural break. Price and contact pages have their own anchor.
- **Number and button stand together.** A phone number and a button that dials
  it are one action. Set them directly beside or below each other, never at two
  ends of a screen: on a desktop the button alone does not tell the number. On
  the contact page the number stands alone as a link, without the button.
  The button in the desktop header does not count here.
- **The end of the page belongs to the page.** The closing call says what helps
  with this request (for a nail studio: "Tell us on the phone whether old gel is still on your
  nails"), not the same band with the same sentence on every page.
- **Subpages of one site differ in build, not in style.** Header, footer, type,
  colours and the look of fields and buttons stay the same, because visitors
  expect one site to behave as one. The body does not: write the kinds of
  section of all subpages below each other in the `SITEMAP`, such as
  photo strip, three columns, steps, questions, form. No two service pages share
  the same first two kinds after the hero, and no block stands at the same place
  on every page. A block that says nearly the same on several pages, such as
  "What happens after you call", stands on one page and the others link to it.
  Questions that belong to one service may stay on its page.
- **Same fact, same value.** Prices, durations, address and hours that appear
  on several pages are compared before delivery. One changed price in one file
  is the usual mistake on a static site.

### First screen, by page type

`site-structure.md` section 4 applies with these differences. They are part of
the rule and need no approval:

| Type | H1 | Visual anchor | Primary CTA |
|---|---|---|---|
| Service | service and place | photo, by the full hero rules; display type if this page's `HERO ANCHOR` says `type` | button with the site-wide label |
| Prices | "Prices" in the page language, with service and place in the H1 or directly beside it | the price list with the first price readable; a photo may stand beside it, not above it | button, or the phone number as a `tel:` link |
| Contact | says how to get in touch, and is the largest text on the page | what helps this visitor, see "Contact page": entrance photo or true map, another photo that belongs to this page, or the form itself. A picture is at least 30 percent of the window wide at 1440px and 50 percent at 390px, with 200px of its height visible | the phone number as a `tel:` link, at least 1.25 times the body size and smaller than the H1; no second button beside it in `main` |

A mood photo above a price list or a phone number pushes the answer down and
answers nothing. A photo beside the list is not a hero photo, so the
edge-to-edge rule does not apply to it. If a contact or price page does open
with a full-width photo, the rules for hero photos apply as usual.

## Service page

The parts a service page needs. The numbers are for reference; apart from the
hero, the order follows what this service's customer asks first:

1. **Hero** with service and place in the H1, and starting price and duration
   in the subline.
2. **The result.** Three to six of the client's own photos of finished work.
   Without them leave this part out, put the photos on the client's photo list
   (`templates/PHOTO-LIST.md`) and tell the user that the page lacks its strongest
   argument. Stock never fills it (`photos.md`).
3. **What happens**, in the order the customer experiences it, with the time it
   takes and what the customer has to do or bring.
4. **Price** of this service, with the same names and values as on the price
   page.
5. **Limits**: what is not offered and when someone else is the right address.
   This saves both sides a call and is something only this business can say.
6. **Questions** customers really ask. Ask the client for the five they hear
   most. Do not invent questions to fill the section. If no answer from the
   client exists yet, at most four drafts, each listed in the project's
   `NOTES.md` as `UNCONFIRMED`.
7. **Way to act.**

Parts 3, 5 and 6 are easily three text lists in a row. Lay out at least one of
them differently, for example steps beside photos, or limits as a short
paragraph next to the price. A sentence in large type is the worn way out: at
most one on the whole site.

## Price page

- **The first price is readable without scrolling**, at 1440px and at
  390 x 664. No introduction before the list.
- **Grouped by service**, with the same names as the service pages, the most
  requested first.
- **Each row**: name, what is included or how long it takes, price. On the
  phone the price stays on the line of the name; no sideways scrolling.
- **Name and price stay together for the eye.** A list as wide as the page
  leaves a gap in which the row is lost. Limit the list to about 40rem, or draw
  a line per row.
- Prices right-aligned with tabular figures, so amounts can be compared.
- **When the price depends on the job**, show two or three typical cases with
  their price ("Zimmer 20 m², zwei Anstriche: 480 €") instead of "Preis auf
  Anfrage". "ab" always comes with what raises the price. Cases the client
  has not confirmed are listed as `UNCONFIRMED`.
- **Total prices.** For consumers a price includes VAT and everything that is
  always charged with it (§ 3 PAngV). A call-out fee or material belongs in the
  list, not in a footnote. Whether a special case is allowed is a legal
  question for the client's adviser.

## Contact page

Contents, in any order: how to reach the business, how to get there if customers
come, what to have ready.

**No fixed composition.** A fixed recipe such as "huge phone number plus a map"
gives every project the same contact page in other colours. So decide by how
customers meet the business:

- **They come to you:** entrance photo or true map leads.
- **You come to them:** no map at all. Name the towns in one sentence. The form
  leads, or a photo that shows something about the visit.
- **They want to know who answers:** the client's own portrait leads, with name,
  number and hours beside it.

What leads may repeat from project to project, the arrangement may not. It has
four parts, written into `TOKENS.md`:

    CONTACT LAYOUT: leads [what] / number and hours [where] / form [arrangement
      from layout-options.md | none] / blocks after the first screen [order]

It differs in at least two parts from the newest other project in your workspace
that has a contact page, and from every other site of the same order. If there
is a form, its arrangement is always one of the parts that differ.

- **Phone number and email address, both as text and as links.** Add WhatsApp
  or a form only if the client answers there. A form never replaces them.
- **When someone answers**, next to the number, and when a missed call or a
  message is answered. No reply time the client has not promised.
- **The place, for someone standing in front of it.** Address as text, a link
  that opens the route, and what one cannot guess: which bell, which entrance,
  stairs or step-free, where to park, the nearest stop.
- **For a business customers visit, the entrance photo is the own element of
  this page** as soon as it exists; otherwise it is what leads the page.
  It is the one picture that helps the visitor find the door. Until then a map
  with true streets takes its position, for a business customers visit. No stock
  photo of a house or street that could pass for the entrance.
- **No embedded map that contacts a third party before a click.** Use a
  static map with the true streets, with the attribution its licence requires and a
  link to the map service.
- **What to have ready**: the one or two facts that make the call short.

### If there is a form

- Three to five fields: only what is needed to answer. One column, each field
  on its own row, also at 1440px. At most one group of choices among them, or
  two in the arrangement "Question first", one per step. A
  booking form may have more, split into steps of at most five fields.
- **One form, one page.** The same form never stands on two pages. The other
  pages link to it with the site-wide button. At most two pages of a site carry
  a form, and only for two different requests, such as a tune-up and a
  replacement quote. The two then have different arrangements and stand at
  different places: not both at the right, not both over a photo.
- The label stands above the field and stays visible. No placeholder text as a
  label or as an example.
- Mark optional fields with the word "optional"; better, remove them.
- Two to five choices are all shown, as tiles (below), not in a dropdown.
- An error stands at the field, in words, not by colour alone, and what was
  typed is kept.
- The button says what happens ("Anfrage senden"). After sending, the page says
  that it arrived and when an answer comes.
- Fields, focus and button come from the token system. A form in browser
  default style inside a designed page reads as unfinished.

**What it looks like.** The points above keep a form usable and say little about
its looks. So build this, in the site's own type and colours:

- **One surface.** The form stands on its own panel, set off from the section
  by its background value, with at least 32px padding (24px on the phone). The
  column is at most 32rem wide. The space beside it holds something useful, such
  as a photo or what happens after sending; otherwise centre the panel. Never
  spread the fields over the page to fill it.
- **One edge on each side.** Heading, labels, fields, choices and button start on
  the same left edge, one below the other, and fields and button end on the same
  right edge. Never questions at the left and fields at the right with a gap
  between them; A box of 180px above one of 340px looks accidental. Only a short fixed
  code, such as a postcode, may take half the column.
- **Boxed fields.** A border on all four sides, 3:1 against the panel, 52 to
  56px high, 16px side padding, text at least 16px. A message field is higher.
  Label 8px above its field, 24px between one field and the next.
- **Choices are tiles.** Each choice is a box as high as a field, the words
  inside, the whole box tappable, two per row, or one per row where the words
  need it. The chosen tile changes fill and border and shows a check mark. With an
  odd number, use one per row. Under it sits a native radio input, or a checkbox
  if several may apply, visually hidden, so keyboard and screen reader
  work; the tile shows the focus ring. A column of small circles with text
  beside them looks like a form from 2010.
- **The button closes the column**: as high as a field and as wide.
- **A form is a form.** No sentence with blanks, letter, ticket or other costume
  around the fields. The page's idea may colour the heading and the
  confirmation, never the way fields are filled in.

**The construction is fixed, the form is not.** So choose one of the
arrangements in `layout-options.md`, "Form arrangements", another one than in
the last project and in every other site of the same order. Also decide per site which questions are asked and in
which order, whether there are choices at all and what the confirmation shows.
Do not add choices only because tiles are described here.

Crop the form at 1440px and at 390px and look at nothing else. If the crop shows
bare circles, ragged field edges or an empty half, it is not done.

Code: validate on the server, add a honeypot and a rate limit, never put user
input into mail headers. Privacy text: a data protection question for the
client's country.
