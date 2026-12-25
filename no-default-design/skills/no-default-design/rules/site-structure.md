# Site structure: pages, navigation, section order

Read this in Step 0, before the four directions are presented. The structure
is decided by the content and the visitor's tasks, so pages, navigation and the
jobs of the homepage are fixed first. How a page is built up from them belongs
to the direction (section 3, "Page builds"). A distinctive look
does not replace any part of this file: a page without a clear hero, visible
navigation or a reachable contact fails its visitors however well it is drawn.

For app UI this file does not apply; see `apps.md`. What service, price and
contact pages contain, and how their first screen differs, is in
`page-types.md`.

Sources for every rule here are in `sources.md`, section "Site structure and
homepage". Changing a rule in this file: STUDIO rules whenever the user
decides, SOURCED ones only with new evidence. That is separate from breaking
a rule on one project, which section 6 governs.

## 1. Decide the page set

List what the visitor comes to do; then decide which of these get their own
page. If a file in `industries/` matches the business, it lists the usual visitor
tasks and homepage jobs. Otherwise derive them from the brief.

**A topic gets its own page when** it answers a search a customer would type
on its own ("gel nails Springfield", "pedicure prices") and has enough
content of its own to fill at least one screen at 390px (prices, process,
photos, questions), or when its content fills more than about two screens at
390px regardless. Reason: a separate page can be
linked, found by search and named in the navigation, and its label carries
information scent; a section halfway down one long page can do none of that.

**A one-page site is right only when** the business has at most three
offerings, each with little text, the whole page fits the homepage budget in
section 3, and the user confirms it. It then has no menu and no menu icon, because
every navigation item opens a page of its own (section 2). If the content seems to
need menu items, it needs pages. Its header holds the name and, at desktop width,
the primary CTA. Write `Navigation: none (one-page site)` in the `SITEMAP`; the
rules in this skill about navigation items, the menu and the current-page mark then
do not apply, the others about the header do.

Every site, one page or many, has the legal pages its country requires (for
example Impressum and Datenschutz in Germany, or a privacy policy), linked from
every page. Whether they are legally sufficient is a question for the client's
adviser.

Write the result as a `SITEMAP` section in the project's `TOKENS.md`:

    SITEMAP
    Business name: <as it appears on the page>
    - / Home: job in one sentence; the jobs from section 3 it carries
      (sections in order are added with the picked direction's page build)
    - /services/<name> (service): job; sections in order; Own element: <what>
    - /prices (prices): job; sections in order; Own element: <what>
    - /contact (contact): job; sections in order; Own element: <what>
    - <legal pages>
    The word in brackets is the page type: service, prices, contact or other.
    Navigation (in order): <labels>
    Primary CTA: <label>, <target>

Present it to the user together with the four directions. His pick of a
direction is also their approval of the sitemap and of that direction's section
order; if they change it, update the
file before building.

## 2. Navigation

- **Every item opens its own page**, never a place on the homepage (`#...`). An item
  that only scrolls promises a page and does not deliver one. The primary CTA and
  the phone number are not items in this sense: the CTA may lead to the form on
  whichever page holds it, also as `/#...`.
- **Visible on desktop.** All top-level items shown as text in the header. No
  hamburger at 1440px: hidden navigation was used far less and made tasks
  slower on desktop.
- **Mobile: always a dropdown menu**, except on a one-page site (section 1). The header is one row: business name on
  the left, a plain three-line icon on the right that turns into an X when
  open. No box, no border, no fill, no visible word "Menu"; the icon is thin,
  in the text colour, about 24px wide inside a 48px touch target, and carries
  `aria-label="Menu"` in the page language. No links are shown in the header, however few there
  are, and never a second header row. The button opens a panel below the header with all links in large
  type, each at least 44px high, plus the phone number. It is a real `button`
  with `aria-expanded`, and closes on a second tap and on Escape. A link to another
  page leaves it open until the new page replaces it, otherwise the old page flashes
  up in between; a link to the current page or a `tel:` link closes it. On `pageshow`
  with `persisted` it is closed, so the back button never returns to an open menu.
  While it is open, nothing of the page is visible, behind the clock and
  the browser's toolbar either, and name and button stay where they are. A gap
  that shows the page reads as broken. How to colour it: section 4.
- **Mobile: the CTA appears once per screen.** The hero carries it, so the
  header does not repeat it, and no second sticky bar is added for it.
- **No item limit from memory rules.** "7 ± 2" does not apply to menus; see
  the refuted list in `sources.md`. The real limit is that every item must be
  a page a customer would ask for by that name.
- **Plain labels in the customer's words.** "Prices", "Booking", "Directions",
  not "Experience", "World", "Philosophy". Front-load the informative word.
  The same holds for every link on the page: the label says where it goes
  ("Pedicure prices"), never "Learn more", "Click here" or
  "Discover".
- **Mark the current page** visibly, not by colour alone, and with
  `aria-current="page"`. On the homepage, where no navigation item stands for
  it, the logo link carries `aria-current` and no visible mark is needed.
- **Logo and name top left, linking to the homepage.** A centred logo is a
  structural break (section 6).
- **The header stays visible while scrolling**, on phone and desktop, on every
  page longer than two screens. Otherwise a visitor halfway down has to scroll
  back to the top to go anywhere. It is one low row. At the top of the page it is
  fully transparent; from about 24px of scrolling its ground fades in to
  the page's top colour (section 4) over the motion token closest to 0.35s, and back
  at the top it fades out completely. Under `prefers-reduced-motion` it switches
  without a fade; otherwise it never pops in. It never slides or drifts. Anchor targets get a `scroll-padding-top`
  of at least its height, so it never covers the heading that was jumped to.
- **Primary CTA in the header** on every page at desktop width, with the one label
  used for that intent across the site.

## 3. Homepage: jobs are fixed, the build varies

Professional sites agree on conventions and differ in layout. Fixed, because
visitors expect it: logo top left, visible navigation, H1 with the offer, CTA in
the first screen, the jobs below, contact and legal links in the footer. Free,
and to be decided per project: order, grid, how many jobs share a section, size
and position of pictures, where text sits, how services are shown. The options
for each, and what decides between them, are in `layout-options.md`.

The jobs a homepage has to do come from the matching file in `industries/`
(for a shop, a restaurant or a local service business the list differs). If no
file matches, write the list into the `SITEMAP`: a hero that says what is
offered, the offer at a glance with links, proof from real work, who is behind
it, how to act, and a footer. Hero first and footer last; the order between them
comes from the page build. Dropping one of these jobs is a structural break.

### Page builds

Seven ways real businesses put these jobs together. Look at the named sites
before choosing: take the principle, not the page. They were seen in December
2026 and may have changed.

| Build | How the page runs | Fits when | See |
|---|---|---|---|
| Place first | wide photo of the room, one line, then text beside portrait and loosely set photos; booking is the only filled button | customers come to the place | stjohnrestaurant.com |
| Directory | menu as a large list, address and phone beside it, people, then services as a wall of photo tiles | many services, trust in persons | neusicht.com |
| Staggered works | pictures in different sizes, offset left and right, one line each, no bands of colour | finished work is the argument | laurencemcintosh.co.uk, holzrausch.de |
| Catalogue | one strong object, then a grid in which every item has its own photo, name and price | separate products or fixed packages | oefferl.bio, duell-brot.de |
| Story in turns | object, one statement, then picture and text in at most two turns, shifted against each other, then another kind of section | the way of working is the difference | joseph.co.at, odyssee.com.au |
| Offer first | short hero, right after it two to four offers with prices, then who they are for | fixed prices, quick decision | horn-tanz.at |
| Side column | menu stands still at the left, the content runs beside it like a printed card | little content, one list matters most | cafececilia.com |

- **Each of the four directions names its build**, and at least three different
  builds appear among the four. How it is noted and compared with earlier
  projects: `layout-options.md`.
- **Side column and the header:** at desktop width the column is the header, with
  name, menu and CTA. It stands directly on the hero photo, which still touches
  all three edges. On the phone the normal one-row header applies.
- **Directory and the header:** the header stays normal. The large list links the
  services and stands on the calm area of the hero photo, as one text element,
  or in the second section.
- **The table is not closed.** Another build is welcome if a real site shows it;
  name the site. Mixing two is allowed, a stack of equal bands is not a build.
- A build changes neither the budget nor the hero rules below. If a referenced
  site breaks one of them, follow the rule, not the site.

### Homepage budget

The homepage answers the visitor's one to four top tasks and hands everything
else to the subpages. Every extra block takes attention from the ones that
matter, and little of what sits far down is read at all.

- **At most 6 content sections**, hero included, header and footer not
  counted. The five jobs above need five; the sixth is for one thing this
  subject really needs. Two jobs may share a section when they share one
  heading and one layout, such as place and opening hours. Two blocks with
  their own headings inside one wrapper count as two sections.
- **At most 550 words in `main`**, aim for 450. Text inside SVG graphics does
  not count, table cells do.
- **At most 3 list sections in a row.** A list section is one where rows,
  table cells, label-and-value pairs or a grid of short text blocks fill more
  than half of the content area. The hero never counts as one. Different
  columns or backgrounds do not make them different. What ends the run is
  another kind of section: a photograph, a chart or map, running text, or one
  statement in large type, which appears at most once on the whole site.
- **Detail goes one click deeper.** Full comparison tables, glossaries, parts
  lists, size charts, terms and delivery conditions belong on the page the
  sitemap gives them. The homepage carries the one line that answers the
  question, and the link.

Plan the budget in the `SITEMAP`, before the user approves it. If the build
still runs over, first shorten the text inside the sections, then move detail
to a page the `SITEMAP` already has. The five jobs stay: shortening one is
fine, dropping one is a structural break (section 6). Removing the sixth
section or adding a page changes the approved sitemap, so ask the user. Do not
shrink type or gaps to make the same content fit.

Missing photographs are not a reason to drop "Real work", and one more table
is not a substitute for a picture: ask the user for material, treat weak photos
as `principles.md`, "Assets before ambience" describes, and until then keep the
section short.

A shop or a page set with more offerings has the same budget. More content
means more pages, not a longer homepage. Subpages have no word limit, because
whoever opened one asked for the detail. A one-page site keeps the budget too:
if its content does not fit, it is not a one-page site.

## 4. The hero is required

Service pages follow this section in full. On price and contact pages H1,
anchor and CTA follow the table in `page-types.md` instead; the business name
stays required, and the condition at the end of this section that a list must
be the focal point by size does not apply to them.

The first viewport at 1440px and at 390px contains, all four:

- an **H1 that says what the business does**, in the customer's words; a
  slogan without the offer does not count, a generic "Willkommen bei" does
  not count. The place, if local, goes in the H1 or directly beside it
  (eyebrow or subline). The H1 may take 2 lines at 1440px and 3 at 390px.
- the **business name**, in the header or the hero
- **one visual anchor**: a client photo, treated or not, a stock photo chosen
  by `photos.md`, a generated image that meets option 3 of "Assets before
  ambience" in `principles.md`, or, if `HERO ANCHOR` in `TOKENS.md` says `type`,
  display type that is the clear focal point by size
- the **primary CTA**, with the site-wide label

A hero photo runs to the edges, on desktop and phone: it touches the top, left
and right edge of the window, and name and menu sit directly on it. No bar,
box, tint or gradient behind the header, no margin around the photo. If the
menu is not readable on it at 4.5:1, move the crop or choose another photo; do
not bring the bar back. Check the menu at 1024, 1280, 1440 and 1920px, because
the crop shifts with the window. This holds for the hero photo, not for photos
further down, and it does not turn a type-only direction into a photo one. The
header gets its opaque ground only once the page is scrolled (section 2), and an
open phone menu stands on a plain colour.

**No strip of the wrong colour at the top or bottom on an iPhone.** Safari paints
the area behind the clock, and the area past the end of the page, in flat colours of
its own choosing; behind its toolbar the page shows through. Observed in the iOS 26
Simulator in December 2026:

- On load it takes the `body` background. `theme-color` changes nothing.
- As soon as a fixed or sticky element touches an edge, it takes that element's
  colour and often keeps it, even after the element is gone or has changed colour.
  Putting a new element in by script held in the Simulator, but got stuck on
  the user's phone.

So the colour at the top edge never changes within a page; then nothing can get
stuck. Points 1 to 4 were confirmed on a real iPhone in December 2026. Point 5 is
NOT CONFIRMED on a real device: if a page needs it, say that it needs a look on a
phone.

1. Each page has exactly one top colour, `--top`: the colour of the photo's top edge,
   or, if the page opens without a photo, the ground of its first section. The strip
   at the edge, the scrolled header and the open menu all use it. There is no second
   header colour, and the header text keeps its colour.
2. `--top` is set on `html`, inline, because the page change needs it there. The same
   inline style gives `html` that colour as background, against a white flash while
   the page loads. The script removes this background after the first paint (two
   nested `requestAnimationFrame`); if it stays, the colours of `body` never reach the
   edges: `<html style="--top:#4F1006; background:#4F1006">`.
3. `main` carries the page ground, `--footer` is the ground of the footer. The script
   sets three classes on `body`: `past` above 24px of scrolling, `open` while the menu
   is open, `closing` for 400ms after it closes. It sets `hidden` on the menu in the
   same step as it removes `open`; the CSS keeps the menu displayed until its fade is
   over. Never wait for `transitionend`: it does not fire under reduced motion. When
   the window gets wide enough for the full navigation, the script closes the menu,
   or `main` stays hidden.
4. The menu element has no background of its own and ends about 48px above the lower
   edge, so it never touches it; `body` shows through.

       body { background: var(--top) }
       body.past { background: var(--footer);       /* past the end of the page */
                   transition: background-color 0s .35s } /* after the header has its
                   colour, or --footer flashes behind the clock */
       body.closing { transition: background-color 0s .36s }  /* no flash of --footer */
       body.open { background: var(--top); overflow: hidden; transition: none }
       main, footer { transition: opacity .24s ease .12s, visibility 0s .12s }
       .open :is(main, footer) { visibility: hidden; opacity: 0;
                                 transition: opacity .2s ease, visibility 0s .2s }
       .head { transition: background-color .35s ease }
       .past .head { background-color: var(--top) }
       .menu { display: none }
       @media (max-width: 760px) {                  /* where the menu icon shows */
         .menu { position: absolute; inset: 100% 0 auto; /* below the bar, so links never
                 scroll through name and button on a small or landscape phone */
                 max-height: calc(100svh - 132px); /* header height plus 48px */
                 overflow: auto; flex-direction: column; opacity: 0;
                 padding: 20px 20px 32px; /* gap below the bar; page margin */
                 transition: opacity .14s ease, display .14s allow-discrete }
         .menu:not([hidden]) { display: flex; opacity: 1 }
         .menu[hidden] { pointer-events: none }
         @starting-style { .menu:not([hidden]) { opacity: 0 } }
       }
       @media (max-width: 760px), (pointer: coarse) {
         body::before { content: ""; position: fixed; inset: 0 0 auto; height: 4px;
                        z-index: 6; /* one above the header */
                        background: var(--top); pointer-events: none }
       }
       @media (prefers-reduced-motion: reduce) {
         *, *::before, *::after { transition: none !important; animation: none !important }
         html { scroll-behavior: auto }
         @view-transition { navigation: none }
       }

   When you put in the project's motion tokens, keep the relation: the `closing` delay
   is the delay plus the duration of the fade on `main` (.12 + .24 = .36s), and the
   script removes `closing` a little later (400ms).

   Apart from `closing`, `body` never has a transition on its background: with a
   delay of 0.36s while scrolling, Safari kept the footer colour behind the clock on
   23 of 27 pages.
5. A sticky element with a visible ground across nearly the full width must not pass
   the lower edge of the screen: Safari takes its colour for the area below the page
   and keeps it to the end. Moving the colour to a pseudo-element, a child, a gradient
   or a shadow did not help. Give it its ground only while it is in the upper part of
   the screen: an `IntersectionObserver` with `rootMargin: "0px 0px -60% 0px"` toggles
   a class, `classList.toggle("up", entry.isIntersecting)`. Its text must be readable
   with and without the ground.

Build the five points into the first page, not as a fix at the end, and run
`scripts/edge_check.py <built site folder>` after the build and after every change
to header, menu, footer or a page background. It covers points 1 to 5 in Chromium;
only an iPhone or the simulator shows what Safari really paints.

Measure the contrast of header and menu text on every page, at the top and scrolled,
on phone and desktop.

Wherever the strip is shown (same media query), the photo runs softly into `--top` at
the very top, so the strip does not show as a line. Strip and gradient are the only
exceptions to the ban on anything behind the header.

A 390px window in Chrome shows none of this. In Safari, in the iOS Simulator or on
a real iPhone, look at both edges on every page in these nine states: fresh load,
scrolled, back at the top, menu open at the top, menu open halfway down, menu
closed again, end of the page, after a page change from the open menu, after a fast
scroll to the end and back. Judge both edges each time:

- **Top:** `--top`, in every state.
- **Bottom, menu open:** `--top`, at any scroll position.
- **Bottom, end of the page:** the footer colour.
- **Bottom, otherwise:** the page itself shows through the toolbar, slightly tinted.

A fail is any flat band, white included, in a colour other than the one expected
above. White is correct where `--top` or the footer is white, or where a white part of
the page shows through the toolbar. If
Safari is not available, say that it was not checked.

**The phone number is visible at most twice per page**, once in the first
screen and once in the footer. A button that shows the number counts, the closed
menu does not. Further calls to act use the site-wide button without the number
or go to the form. Contact pages follow the same limit. The one addition is a
warning that must not wait, such as gas, fire or water running now, where the
number stands beside the warning.

On a phone the hero photo belongs to the first screen, not below the text. At
390 x 664, the visible height with browser bars, its subject must be clearly
visible without scrolling. The strongest form is the photo filling the whole
screen with the text on its calm area; that usually needs its own portrait
crop. If the photo has no calm area for that, it runs edge to edge from the top of
the screen, with the text below it on the same screen.
The H1, the CTA and the photo's subject must not cover each other.

It must also signal that the page continues: no full-height flat block that
reads as the end of the page. A photo filling the phone screen is not such a block.

The hero is the first section of the page. The hero discipline floor in
`floors.md` sets the upper limits (at most four text elements); this section
sets the lower one. "The list is the hero" or "the prices are the hero" is
allowed only if the list or prices sit under an H1 that meets the first point
and are the focal point by size; the whole list then counts as one text
element.

## 5. Footer

On every page: business name, address or service area, phone as a `tel:` link,
opening hours, Impressum, Datenschutz. At most two levels, no vague group labels
such as "Ressourcen" or "Mehr".

- **No second list of the page links.** The header stays visible, so the footer
  would only repeat it. Pages that are not in the header, such as the legal ones,
  are linked here.
- **It looks like a footer.** It stands on its own ground, clearly different from
  the section directly above it on every page, with its facts in labelled groups.
  If the last section has the same ground, change the order or the ground of
  that section.

## 6. Structural breaks need the user's approval

The measurable floors in `floors.md` may be broken with a reason in
`DECISIONS.md`. The following may not be decided that way; each needs the user's
explicit approval in chat before the build, recorded in `DECISIONS.md` in
this exact form, quoting their message word for word:

    - STRUCTURAL | <item from the list below> | <what is done instead> |
      user, <YYYY-MM-DD>: "<their words>"

Never write a STRUCTURAL line without a quotation from the user in this
session. A paraphrase, an inferred approval or an approval for a different
item does not count; without the line, the item is built as this file says.
The items:

- no hero meeting section 4, or a hero without an H1 that names the offer
  (price and contact pages: a first screen as in `page-types.md`)
- a one-page site where section 1 calls for subpages
- dropping one of the homepage jobs in section 3
- hidden navigation on desktop, a centred logo, or visible header
  links on mobile instead of the dropdown menu
- a homepage or service page hero without a photograph, for a business people
  can see (defined in `photos.md`), unless the user picked a direction whose hero
  is type only
- no photograph anywhere on the site of such a business; a drawing or SVG does
  not replace it. Search by `photos.md` first, missing client photos alone are
  no reason

Reason: these are the decisions a client notices first and a visitor cannot
work around, and a model will otherwise approve them for itself in one line of
`DECISIONS.md`.
