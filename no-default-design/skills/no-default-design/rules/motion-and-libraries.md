# Motion and libraries

Two questions, and they are not the same one. Which primitive to reach for when
motion is warranted, and which sources to stay away from because using them is
the definition of a default.

## Primitives, safe to use

These are mechanisms without an aesthetic. They do not make a page look like
anything in particular, which is exactly why they are usable.

- **Motion** (motion.dev, formerly Framer Motion): declarative animation for
  React and vanilla JS. The default reach for component-level transitions.
- **GSAP**: timeline-based animation, and the right tool when one orchestrated
  sequence has to hold together across several elements. Heavier than Motion;
  use it when the timeline is the point, not for a hover state.
- **Lenis**: smooth scroll. One decision, not a look. It changes how the page
  feels under the hand and nothing about how it looks in a screenshot.

Rules for all three:

- Durations and easings come from the motion tokens, never per element.
  Importing a library does not suspend the token system.
- A dependency is added because a phase needs it, not on spec. Reaching for GSAP
  before the direction calls for a timeline is the same error as reaching for a
  component library before the layout exists.
- The floors still apply. Motion that survives `prefers-reduced-motion` off is
  not exempt from them.
- Where a project-local skill covers standard UI transitions (modal, dropdown,
  tabs, toast, accordion, skeleton), prefer it over inventing timing, and over
  pulling in a library for that alone. `transitions-dev` comes from
  transitions.dev by Jakub Antalik, a collection of the transitions web apps
  actually need. Solved patterns, deliberately unremarkable, which is the point:
  a toast is not where a page earns its distinctiveness.

A note on the same author's other work, because it makes the distinction
concrete. He also publishes animated border and liquid-metal components. The
craft is not in question; the exposure is. A transition nobody notices stays
useful however widely it spreads, while a visible effect stops distinguishing
anyone on the day it becomes copyable. Same maker, opposite sides of this
skill's line, and the deciding factor is whether the element is meant to be
noticed.

## Baseline transitions, on every site

Nothing pops in and nothing jumps. A rule that only asks for restraint produces
pages where everything switches abruptly, so these are required. They are quiet
and need no reason from the subject:

- **Page change:** a cross-fade the eye notices, `@view-transition { navigation:
  auto }`, over a motion token between 0.4 and 0.8s; plan one of the duration
  steps in that range. Browsers without it change pages normally. The new page is solid from the first moment and the old
  one fades off on top of it, with `::view-transition { background: var(--top) }`
  behind both; otherwise Safari can flash white at the edges. Under reduced motion set
  `@view-transition { navigation: none }`: a rule on `*` does not reach it.
  By default the new page is painted above the old one and would hide the fade, so
  the old one needs the `z-index`:

      @view-transition { navigation: auto }
      @keyframes fade-off { to { opacity: 0 } }
      ::view-transition { background: var(--top) }
      ::view-transition-image-pair(root) { isolation: auto }
      ::view-transition-old(root) { animation: fade-off .5s ease both; z-index: 1;
                                    mix-blend-mode: normal }
      ::view-transition-new(root) { animation: none; mix-blend-mode: normal }

- **Link to a place on the same page:** `scroll-behavior: smooth`, with
  `scroll-padding-top` for the header.
- **Menu:** fades in and out. Toggling `hidden` alone pops; when closing, the
  element stays until the fade is over. Until then it keeps its full layout: put
  `position`, direction and padding on `.menu` itself and only `display` and
  `opacity: 1` on `.menu:not([hidden])`; the full CSS is in `site-structure.md`
  section 4. Otherwise the links drop into the header as a row and fade
  there. When the menu is closed without leaving the page, it fades out first, then
  the same page fades in. When a link opens another page, the menu stays and the page
  change does the fade.
- **Whatever appears after an action** (form step, confirmation, error, opened
  answer, result of a tool): fades in. Reserve its space, swap it in the same area, or
  let it open below what was tapped, so nothing the visitor is reading moves away.
  What stands below may move down in one step; that is not a jump in this sense. No
  height transition: it forces layout on every frame.
- **Links, buttons, tiles:** a short reaction to the mouse, and to the press on the
  phone.

On the phone nothing moves with the scroll, see "Touch devices" below; fades of
opacity or colour and the menu icon turning into an X are fine. Under
`prefers-reduced-motion` everything switches directly. On top of this comes the one
staged moment of the site (`principles.md`, "Motion is deliberate or absent"); leaving it
out needs the user's yes. Check all of it by clicking, not from screenshots,
and the closing of the menu frame by frame: open and closed can both be right while
the frames between are broken. No link moves before it is invisible, and the header
stays still.

## Scroll-driven motion on real material, one of the strongest options available

A page where the client's own product moves under the scroll, a video that
advances frame by frame, a physical object rotating to its next detail, a
sequence that reveals how something is made, is among the most distinctive
things this skill can produce. It is a signature-element candidate, not a risk.

Three reasons it is safe where ambient effects are not:

- **The subject is the object.** The rule everything here turns on is whether a
  visual comes from the subject's world. A scroll sequence of the client's
  actual product is the purest form of that, the same rank as a real photograph
  in the asset hierarchy, only in motion.
- **It cannot be copied in.** It needs footage or a model of that specific
  product. A prompt library can hand anyone a shader background; it cannot hand
  them the client's espresso machine opening.
- **AI output does not converge here.** The current slop clusters around
  gradients, glass, card grids and ambient shaders. Scroll-linked product motion
  takes real assets and real work, which is exactly why it still reads as made
  rather than generated.

Practical notes when building one: scrub a video or an image sequence against
scroll position rather than animating many elements at once, keep the sequence
to a single continuous idea so it stays one signature element instead of
becoming scattered effects, hold a static and legible first frame for the
`prefers-reduced-motion` path and for the moment before assets load, and check
the weight on a phone, since a frame sequence is the easiest way to ship a
five-megabyte hero without noticing. On touch it stays a static first frame
until verified; see the next section.

If no real material exists yet, reserve the slot at the final aspect ratio and
say so, rather than filling it with an abstract stand-in that then never gets
replaced. The reserved slot is a build-time state only: before the first juror
round it holds real material or the section is recomposed without it, see
"No empty image area" in `principles.md`.

## Touch devices: no scroll-coupled transforms by default

On phones and tablets, matched by `(hover: none) and (pointer: coarse)`, ship
no motion that moves elements while the page scrolls: no parallax, no
scroll-scrubbed transforms, and no viewport-entry reveals that translate, even
one-shot ones. Opacity-only fades are allowed. CSS motion goes off with an
`@media` block; JS motion (GSAP ScrollTrigger, Lenis, observers that set
transforms) checks `window.matchMedia(...)` or `gsap.matchMedia()` so the
handler is never registered on touch. Leave the static state in place. CSS
`animation-timeline: scroll()` falls under the same default: it is untested on
iOS here.

Why: iOS scrolls at 120 Hz while a transform driven by scroll events or
transitions updates slower, so the element visibly lags the finger. On the
maintainer's own site the stutter came from one-shot reveals with a 20px offset; five
tuning rounds did not fix it, and the result was no motion on phones. Hover effects, tap feedback and
transitions not tied to scroll are not affected.

Hover styles stand only inside `@media (hover: hover)`: a phone keeps them
after a tap, so every tapped link would stay underlined.

The scroll-driven product sequence above is the one case worth an exception,
because it can be the signature element. The user checks it on a real iPhone,
not in a desktop browser's device mode, and the check is recorded in
`DECISIONS.md` with device and date. No entry means touch shows the static
first frame.

## Ambient 3D, the thing that is actually banned

The distinction is not 3D versus no 3D. It is whether the rendered thing is the
subject or a mood.

Banned: an abstract mesh, blob, particle field or shader turning behind the
headline on a page whose business has nothing three-dimensional about it. That
is the premium-cinematic register, it is one prompt away for everyone, and it
costs loading time and battery on the phone the client's customers actually use.

The test is one sentence: name the thing being rendered, in the subject's own
vocabulary. "The 14-inch pan we sell, rotating to show the base" passes. "A
flowing metallic form suggesting innovation" does not; that sentence is about an
effect, and an effect has no subject.

Generic animated background libraries fail the test by construction, because
generating ambience is what they are for.

## Catalogues, and why they are not a source

There is a large ecosystem of component and prompt catalogues aimed at exactly
the problem this skill addresses: 21st.dev, React Bits, Kokonut UI, Aceternity
UI, Magic UI, Cult UI, Spell UI, SmoothUI, Planes, and the paid prompt
libraries GetLayers and Vividsites. The paid ones market themselves in
this skill's own words, promising output that does not look AI-made.

They cannot deliver that, and the reason is structural rather than a matter of
quality. Their mechanism is distribution: one hand-crafted artefact, copied into
thousands of projects. 21st reports over twelve thousand components and millions
of users; the two prompt libraries hold a few hundred prompts each and ship them
as one-click MCP endpoints. An "animated hero" that is one prompt away for
everyone is, within a season, what everything looks like. The craft of the
original is not in question. Its exclusivity is gone the moment it ships.

So: do not source from them for the part of a page that is supposed to
distinguish the client. That is the signature element, the hero, the layout
concept.

Two uses that are legitimate:

- **As an observation post.** What sits in the top categories of these
  catalogues today is a candidate for the banned-defaults list in six months.
  Checking them is how the list stays current, which is the opposite of copying
  from them.
- **For the parts nobody remembers.** A date picker, a toast, a command palette.
  Solved interaction patterns where deviation costs usability and buys nothing.
  Even here, restyle to the token system rather than importing the catalogue's
  aesthetic along with its behaviour.

## The toolbox: open these, do not just know them

These sources are meant to be opened, not only listed. Three moments:

1. Before the four directions are written, read the typeface row. Each
   direction names its faces, and after the pick they are fixed.
2. When the token system is planned, decide which other rows this project
   triggers and write the `TOOLBOX` line in `TOKENS.md`: what is used and for
   which part, or "none" with the reason.
3. When a triggered part is built, open the source before building it by hand.
   After the build, correct the line to what was actually used.

| When the project has | Open | Take from it |
|---|---|---|
| A warm, approachable subject and no budget for a licensed face | Allo, allo.joshpuckett.me | A candidate for the display face, compared with at least two other less-used open faces. Free under the SIL Open Font License, variable in weight and roundness, covers German. It needs a reason from SUBJECT'S WORLD; "warm" alone is not one. Set the roundness on purpose. |
| Icons that carry a function: phone, map, menu, close, or a set of categories the visitor scans | Kubai Icons, icons.kubai.design | The few static SVG files needed, in one style, recoloured to the tokens. The icon files are MIT. |
| A date picker, combobox, multi-select or another control the native element cannot do, in a React project | Ark UI, ark-ui.com; Park UI, park-ui.com, to see it styled | Behaviour and keyboard handling, styled with the tokens. Park UI's own styling needs Panda CSS, so it does not drop into a Tailwind project. |
| A single chart, data table or filter control in an app or admin area | BoardUI, boardui.com | How that one component works: axes, sorting, filtering, empty state. Which components a screen has and how they are arranged comes from the task, see `apps.md`. |
| Tabs, toast, tooltip, accordion or input states whose behaviour is not settled yet | `transitions-dev` if installed; otherwise one of SmoothUI, Planes, Cult UI, Spell UI, Magic UI, Aceternity UI | The behaviour: what moves, when, and how it ends. Never the look. Timing comes from the motion tokens and is noted in `DECISIONS.md`, as `SKILL.md` says. |
| A subject from gaming or retro computing | 8bitcn, 8bitcn.com | Pixel components, only when the subject itself is that world. |
| A real screenshot that needs a device frame, or a wider look at typefaces | Craftwork, craftwork.design | Single assets, after checking the licence of that asset. No templates and no UI kits. |

What keeps active use from becoming the next default:

- **The trigger decides, not the table.** A row without its trigger is skipped.
  "None" is a valid outcome for a small site. A contact form uses native
  elements, and a plain hover or focus state needs no source.
- **Allo is not the house face.** It appears in at most one of the four
  directions, and in none if an earlier project already used it, unless the
  subject gives a specific reason.
- **Kubai is not the house icon set.** A text label is the first choice. No
  icon per service, card or heading; that is the icon-title-text pattern from
  the banned list. If the last project used one Kubai style, take another or
  draw the few icons needed.
- **The hero CTA takes no effect from a catalogue.** Shimmer buttons are on
  the banned list.
- **Most of these ship React components.** On a static site, rebuild the
  behaviour in CSS and a little JavaScript. A tooltip is no reason to move a
  project to React.
- **Fonts and icons are self-hosted.** No CDN link; the reason is in
  `type-and-assets.md`.
- **A new package is asked for first.** Copy a single file where that is
  possible, and check its licence. The Kubai repository also contains an agent
  skill under a separate, more restrictive licence; use the icons, do not
  install the skill without the user's yes.

## Background studios: judge the use, not the tool

A class of browser tools composes backgrounds from layers rather than shipping
fixed ones. Pryzm is the current example: a gradient base, an **optional photo
layer** with the gradient blended over it, an optional pattern step, then a
stack of effects including glass, light, waves, pixelate, dither, halftone,
ASCII and grain. Output goes out as a live component rather than a video file.

The same tool lands on both sides of the line, and which side depends entirely
on whether the photo layer is used.

**With a photograph as the base**, the client's own or one chosen by
`photos.md`, it is a treatment tool, the same category as anything in
`type-and-assets.md`. The studio interior behind
glass distortion and grain is still the studio interior. That extends the
subject and it is a legitimate hero.

**Without a photograph**, gradient plus glass plus grain is ambience, and the marketing
claim of a unique result does not change that. Uniqueness is not what the final
check tests for. A one-of-a-kind gradient still passes for any business in any
industry, which is what failing that check means.

Two practical points in its favour where it is used correctly. Exporting a live
component rather than a frame sequence avoids the multi-megabyte hero that a
scrubbed video costs, and it stays sharp at any viewport. And rendering happens
in the browser, so a client photograph does not leave the machine, which matters
for the conversation and for the compliance check.

The general rule, since new tools keep arriving: **do not ban tools, ban uses.**
Ask what is in the base layer. Material the client gave you, or a photo chosen by
`photos.md`, extends the subject. Nothing extends nothing.

## Other skills, and which of them to actually run

Two different relationships here, and confusing them is how a build ends up with
two rule sets fighting.

**Complementary, safe to run alongside.** `emilkowalski/skills` covers motion
craft: which easing curve, which duration, which property, and above all when
not to animate at all. It is the deepest treatment of that question available,
and its premise is this skill's own restraint applied one layer down, that
sometimes the best animation is no animation. It says nothing about visual
direction, palette, type or layout, so there is no overlap to fight over. Where
this skill says motion is deliberate or absent, that skill is how you decide
which, and its `animation-vocabulary` turns a vague description of a motion
effect into the term for it, which is exactly what a direction needs before it
can be built.

**Competing, do not run alongside.** `taste-skill` (tasteskill.dev) makes the
same argument this skill does, under the name anti-slop, with a family of
variants. `impeccable.style` is a post-build pass. Both are worth reading for
what they cover that this skill does not. Neither should be applied during a
build here: two rule sets over the same decisions produce compromise design,
which is a default arrived at by a different route.

The test for any new skill: does it decide the same things this one decides? If
yes, pick one. If it decides a different layer, run both.
