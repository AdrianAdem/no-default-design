## Notes

**Status:** not rendered or measured. I skipped verification as instructed; layout, contrast and iPhone edges are unchecked.

**Subject block**
- Subject: Sam Okafor's one-person bicycle repair workshop, 14 Ridge Lane, Leeds.
- Audience: someone whose bike broke, needs it to get to work, on a phone.
- Page job: call, or book a drop-off.
- Subject's world: flat tyres, frame enamel, pedal reflectors, the morning drop-off before 10, same-day collection.
- References: none; no web research.
- Constraints: one file, no photos, no external requests.

**Sitemap:** one page, no menu (`Navigation: none`). The skill wants subpages for four services and user approval otherwise; the brief asked for one file.

**Four directions** (all type only)
1. **Before Ten**: bg #123F9C / accent #FFB31C / Big Shoulders Display + Atkinson Hyperlegible / Offer first: hero, prices, booking, place / signature: a 9 to 6 scale with the drop-off hour marked.
2. **Shop Board**: #1F3D33 / #F2C14E / Alfa Slab One + Karla / Side column / a painted price board like the one by a workshop door.
3. **Patch Kit** (risky): #FF6A13 / #111111 / Anybody + Work Sans / Directory: "What broke?" index first / symptoms in the words a stranded rider uses.
4. **Tyre Wall**: #191A1C / #D2A06A / Saira Extra Condensed + Source Sans 3 / Story in turns / the name set like moulded sidewall lettering on a tan-wall tyre.

**Pick: 1.** Its signature comes from a fact only this brief has, and it answers "can I get it back today?".

**Tokens:** enamel #123F9C, night #0B1F4D, ink #0E1A2B, zinc #EFF2F5, white, amber #FFB31C (call button and drop-off hour). Radius 6px, no shadows, motion .2/.35/.5s, one staged moment (drop-off hour fills). `LAYOUT: Offer first / cost / unequal / own column / price list`. Form: quiet column. `HERO ANCHOR /: type, no photos`.

**Unconfirmed / open**
- The booking form sends nothing; it makes a note to read out on the phone. A real form needs an endpoint or email.
- Symptom lines beside services are my wording. Whether prices include parts is unknown.
- Bank holiday handling covers only 1 Jan, 25 and 26 Dec.
- No privacy or legal page; no photos of real work (ask Sam).

```html
<!-- fontsource: big-shoulders-display, atkinson-hyperlegible -->
<!doctype html>
<html lang="en-GB" style="--top:#123F9C; background:#123F9C">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Bike repairs in Leeds | Ridge Lane Cycles</title>
<meta name="description" content="One-person bike repair workshop at 14 Ridge Lane, Leeds. Puncture repair £12. Tuesday to Saturday, 9 to 6.">
<style>
:root{--blue:#123F9C;--night:#0B1F4D;--ink:#0E1A2B;--zinc:#EFF2F5;--white:#fff;--amber:#FFB31C;
  --pale:#D5E0FA;--track:#829CDB;--edge:#66728A;--r:6px;--pad:24px;--gap:64px;
  --s1:1.333rem;--s2:2.369rem;--display:"Big Shoulders Display","Arial Narrow",sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
[hidden]{display:none!important}
html{scroll-behavior:smooth;scroll-padding-top:80px;-webkit-text-size-adjust:100%}
body{background:var(--top);color:var(--ink);font:400 1.0625rem/1.5 "Atkinson Hyperlegible",Verdana,sans-serif}
body.past{background:var(--night);transition:background-color 0s .35s}
h1,h2,.price,.brand{font-family:var(--display);font-weight:800;line-height:1.05;text-wrap:balance}
h2{font-size:var(--s2)}
h3{font-size:var(--s1);line-height:1.3}
p{text-wrap:pretty}
a{color:inherit}
.wrap{width:100%;max-width:1120px;margin:0 auto;padding-inline:var(--pad)}
header{position:sticky;top:0;z-index:5;color:var(--white);transition:background-color .35s ease}
.past header{background:var(--top)}
header .wrap{display:flex;align-items:center;justify-content:space-between;min-height:64px}
.brand{font-size:var(--s2);text-decoration:none;display:flex;align-items:center;min-height:48px}
header .btn{display:none}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:0 24px;
  border:2px solid currentColor;border-radius:var(--r);background:transparent;color:inherit;
  font:700 1.0625rem/1.2 "Atkinson Hyperlegible",Verdana,sans-serif;text-decoration:none;white-space:nowrap;cursor:pointer;
  transition:transform .2s ease,background-color .2s ease}
.btn:active{transform:scale(.98)}
.btn.call{background:var(--amber);border-color:var(--amber);color:var(--ink)}
.btn.solid{background:var(--blue);border-color:var(--blue);color:var(--white)}
:focus-visible{outline:3px solid var(--amber);outline-offset:3px}
main{background:var(--zinc)}
main :focus-visible{outline-color:var(--blue)}
.hero :focus-visible{outline-color:var(--amber)}

/* hero */
.hero{background:var(--blue);color:var(--white);padding:8px 0 40px}
.status{color:var(--pale);font-weight:700}
h1{font-size:clamp(3.5rem,9vw,6rem);line-height:1;margin:8px 0 24px;max-width:13ch;letter-spacing:-.01em}
.actions{display:grid;gap:12px}
.day{margin-top:32px}
.day p{margin-bottom:16px;max-width:36ch}
.scale{position:relative;height:24px;border-radius:var(--r);
  background:repeating-linear-gradient(90deg,transparent 0 calc(11.111% - 2px),var(--blue) 0 11.111%),var(--track)}
.window{position:absolute;inset:0 auto 0 0;width:11.111%;background:var(--amber);border-radius:var(--r) 0 0 var(--r);
  transform-origin:left;animation:fill .5s .2s ease both}
.now{position:absolute;top:-6px;bottom:-6px;width:4px;margin-left:-2px;background:var(--white);border-radius:2px}
@keyframes fill{from{transform:scaleX(0)}}
.hours{position:relative;height:32px;margin-top:8px}
.hours span{position:absolute;top:0}
.hours span:nth-child(2){left:11.111%}
.hours span:last-child{right:0}

/* prices */
.prices{padding-block:var(--gap) 0}
.prices ul{list-style:none;margin-top:32px;max-width:40rem}
.prices li{display:flex;align-items:baseline;justify-content:space-between;gap:24px}
.prices li+li{margin-top:32px}
.price{font-size:var(--s2);font-variant-numeric:tabular-nums}

/* booking */
.book{padding-block:var(--gap) 0}
.column{max-width:32rem;margin:0 auto}
.column>p{margin-top:8px}
.panel{background:var(--white);border-radius:var(--r);padding:var(--pad);margin-top:24px}
fieldset{border:0}
legend,.lab{display:block;font-weight:700;margin-bottom:8px}
.tile{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:56px;padding:8px 16px;
  border:1px solid var(--edge);border-radius:var(--r);cursor:pointer;transition:background-color .2s ease}
.tile+.tile{margin-top:8px}
.tile input{position:absolute;opacity:0;width:1px;height:1px}
.tile:has(:checked){background:var(--blue);border-color:var(--blue);color:var(--white)}
.tile:has(:checked) .n::before{content:"✓ "}
.tile:has(:focus-visible){outline:3px solid var(--blue);outline-offset:2px}
.field{margin-top:24px}
select,input[type=text]{width:100%;height:56px;padding:0 16px;border:1px solid var(--edge);border-radius:var(--r);
  background:var(--white);color:var(--ink);font:inherit}
.err{color:#A3160C;font-weight:700;margin-top:8px}
.panel>.btn,.note .btn{width:100%;margin-top:24px}
.note{animation:in .35s ease both}
.note dl{margin-top:16px}
.note dt{color:#46536B;margin-top:16px}
.note dd{font-size:var(--s1);font-weight:700;line-height:1.3;overflow-wrap:anywhere}
.note p{margin-top:24px}
.note .btn+.btn{margin-top:12px}
@keyframes in{from{opacity:0}}

/* place */
.place{padding-block:var(--gap)}
.place p{margin-top:16px;max-width:34ch}
.route{display:inline-flex;align-items:center;min-height:48px;margin-top:8px;color:var(--blue);font-weight:700}
.week{list-style:none;display:grid;grid-template-columns:repeat(7,1fr);gap:4px;margin-top:32px}
.week li{text-align:center;padding:16px 0;border-radius:var(--r);background:var(--blue);color:var(--white);font-weight:700;border:3px solid var(--blue)}
.week li.shut{background:transparent;border-color:#B7C0CF;color:#46536B;font-weight:400}
.week li.today{border-color:var(--ink);text-decoration:underline;text-underline-offset:6px}

footer{background:var(--night);color:var(--white);padding:48px 0}
footer .wrap{display:grid;gap:24px}
footer h2{font:700 1.0625rem/1.5 "Atkinson Hyperlegible",Verdana,sans-serif;color:var(--pale)}
footer a{display:inline-flex;align-items:center;min-height:48px}
footer small{font-size:1.0625rem;color:var(--pale)}

@media (hover:hover){.btn:hover{background:rgba(127,150,210,.25)}.btn.call:hover{background:#FFC24D}.btn.solid:hover{background:var(--night)}}
@media (max-width:760px),(pointer:coarse){
  body::before{content:"";position:fixed;inset:0 0 auto;height:4px;z-index:6;background:var(--top);pointer-events:none}
}
@media (min-width:761px){
  :root{--pad:40px;--gap:96px}
  header .btn{display:inline-flex;min-height:48px}
  .hero{padding:48px 0 64px}
  .actions{display:flex;gap:16px}
  .day{margin-top:64px}
  .prices .wrap,.place .wrap{display:grid;grid-template-columns:1fr 1.6fr;gap:48px;align-items:start}
  .prices ul{margin-top:0}
  .week{margin-top:0}
  footer .wrap{grid-template-columns:repeat(3,1fr)}
  footer small{grid-column:1/-1}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{transition:none!important;animation:none!important}
  html{scroll-behavior:auto}
}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <a class="brand" href="#" aria-current="page">Ridge Lane Cycles</a>
    <a class="btn" href="#book">Book a drop-off</a>
  </div>
</header>

<main>
<section class="hero" data-layout-family="hero-scale">
  <div class="wrap">
    <p class="status" id="status">Open Tuesday to Saturday, 9 to 6</p>
    <h1>Bike repairs on Ridge Lane, Leeds</h1>
    <div class="actions">
      <a class="btn call" href="tel:+441134960182">Call 0113 496 0182</a>
      <a class="btn" href="#book">Book a drop-off</a>
    </div>
    <div class="day">
      <p><strong>Get your bike in before 10.</strong> Most jobs are done the same day.</p>
      <div class="scale" role="img" aria-label="Opening day from 9am to 6pm. Drop off between 9 and 10.">
        <div class="window"></div>
        <div class="now" id="now" hidden></div>
      </div>
      <div class="hours" aria-hidden="true"><span>9</span><span>10am</span><span>6pm</span></div>
    </div>
  </div>
</section>

<section class="prices" data-layout-family="price-list">
  <div class="wrap">
    <h2>What’s wrong with it?</h2>
    <ul>
      <li><div><h3>Puncture repair</h3><p>You’ve got a flat.</p></div><span class="price">£12</span></li>
      <li><div><h3>Safety check</h3><p>You’re not sure it’s safe to ride.</p></div><span class="price">£25</span></li>
      <li><div><h3>Full service</h3><p>It’s due a proper going-over.</p></div><span class="price">£75</span></li>
      <li><div><h3>E-bike diagnostics</h3><p>The electric side is playing up.</p></div><span class="price">£40</span></li>
    </ul>
  </div>
</section>

<section class="book" id="book" data-layout-family="quiet-column">
  <div class="wrap">
    <div class="column">
      <h2>Book a drop-off</h2>
      <p>Pick the job and the day, then call to confirm. Nothing is sent from this page.</p>
      <noscript><p><a href="tel:+441134960182">Call Sam to book your drop-off.</a></p></noscript>

      <form class="panel" id="form" novalidate hidden>
        <fieldset aria-describedby="jobErr">
          <legend>What does it need?</legend>
          <label class="tile"><input type="radio" name="job" value="Puncture repair" data-price="£12"><span class="n">Puncture repair</span><span>£12</span></label>
          <label class="tile"><input type="radio" name="job" value="Safety check" data-price="£25"><span class="n">Safety check</span><span>£25</span></label>
          <label class="tile"><input type="radio" name="job" value="Full service" data-price="£75"><span class="n">Full service</span><span>£75</span></label>
          <label class="tile"><input type="radio" name="job" value="E-bike diagnostics" data-price="£40"><span class="n">E-bike diagnostics</span><span>£40</span></label>
          <label class="tile"><input type="radio" name="job" value="Not sure yet" data-price="Ask when you call"><span class="n">Not sure yet</span></label>
        </fieldset>
        <p class="err" id="jobErr" role="alert" hidden>Choose a job. “Not sure yet” is fine.</p>
        <div class="field">
          <label class="lab" for="date">Drop-off day</label>
          <select id="date"></select>
        </div>
        <div class="field">
          <label class="lab" for="name">Your name</label>
          <input type="text" id="name" autocomplete="name" aria-describedby="nameErr">
          <p class="err" id="nameErr" role="alert" hidden>Add your name.</p>
        </div>
        <button class="btn solid" type="submit">Make my drop-off note</button>
      </form>

      <div class="panel note" id="note" hidden>
        <h3 id="noteTitle" tabindex="-1">Not booked yet: call to confirm</h3>
        <dl>
          <dt>Job</dt><dd id="nJob"></dd>
          <dt>Price</dt><dd id="nPrice"></dd>
          <dt>Drop-off</dt><dd id="nDate"></dd>
          <dt>Name</dt><dd id="nName"></dd>
        </dl>
        <p>Read this out when you ring. Aim to arrive before 10.</p>
        <a class="btn call" href="tel:+441134960182">Call Sam</a>
        <button class="btn" type="button" id="edit">Change the note</button>
      </div>
    </div>
  </div>
</section>

<section class="place" data-layout-family="split-week">
  <div class="wrap">
    <div>
      <h2>Find the workshop</h2>
      <p>Ridge Lane Cycles is a one-person workshop, run by Sam Okafor.</p>
      <p>14 Ridge Lane, Leeds</p>
      <a class="route" href="https://www.openstreetmap.org/search?query=14%20Ridge%20Lane%2C%20Leeds">Get directions to 14 Ridge Lane</a>
    </div>
    <div>
      <ul class="week" id="week" aria-label="Opening days">
        <li class="shut" aria-label="Monday, closed">Mon</li>
        <li aria-label="Tuesday, open">Tue</li>
        <li aria-label="Wednesday, open">Wed</li>
        <li aria-label="Thursday, open">Thu</li>
        <li aria-label="Friday, open">Fri</li>
        <li aria-label="Saturday, open">Sat</li>
        <li class="shut" aria-label="Sunday, closed">Sun</li>
      </ul>
      <p>Open Tuesday to Saturday, 9 to 6. Ring first around bank holidays.</p>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <div><h2>Workshop</h2><p>Ridge Lane Cycles<br>14 Ridge Lane, Leeds</p></div>
    <div><h2>Phone</h2><a href="tel:+441134960182">0113 496 0182</a></div>
    <div><h2>Hours</h2><p>Tuesday to Saturday, 9 to 6<br>Closed Sunday and Monday</p></div>
    <small>This page sets no cookies and sends nothing you type.</small>
  </div>
</footer>

<script>
const $ = id => document.getElementById(id);
requestAnimationFrame(() => requestAnimationFrame(() => document.documentElement.style.background = ''));
const onScroll = () => document.body.classList.toggle('past', scrollY > 24);
addEventListener('scroll', onScroll, {passive: true});
onScroll();

// Leeds time, whatever the visitor's device is set to
const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {timeZone: 'Europe/London', year: 'numeric',
  month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23'})
  .formatToParts(new Date()).map(x => [x.type, x.value]));
const today = new Date(Date.UTC(+p.year, p.month - 1, +p.day, 12));
const hour = +p.hour + p.minute / 60;
const add = n => new Date(today.getTime() + n * 864e5);
const holiday = d => ['01-01', '12-25', '12-26'].includes(d.toISOString().slice(5, 10));
const isOpen = d => d.getUTCDay() >= 2 && !holiday(d);
const fmt = (d, o) => new Intl.DateTimeFormat('en-GB', {...o, timeZone: 'UTC'}).format(d);

let status;
if (holiday(today)) status = 'Bank holiday today. Ring before you come.';
else if (isOpen(today) && hour < 9) status = 'Closed now. Opens at 9 today.';
else if (isOpen(today) && hour < 18) status = 'Open now, until 6pm';
else {
  let n = 1;
  while (!isOpen(add(n))) n++;
  status = 'Closed now. Opens at 9 ' + (n === 1 ? 'tomorrow' : fmt(add(n), {weekday: 'long'})) + '.';
}
$('status').textContent = status;
if (isOpen(today) && hour >= 9 && hour < 18) {
  $('now').style.left = (hour - 9) / 9 * 100 + '%';
  $('now').hidden = false;
}
$('week').children[(today.getUTCDay() + 6) % 7].classList.add('today');

for (let d = 0; $('date').length < 10; d++) {
  const day = add(d);
  if (!isOpen(day) || (d === 0 && hour >= 18)) continue;
  const label = fmt(day, {weekday: 'long', day: 'numeric', month: 'long'});
  $('date').add(new Option(d === 0 ? 'Today, ' + label : label));
}

const form = $('form'), note = $('note');
form.hidden = false;
form.addEventListener('change', e => { if (e.target.name === 'job') $('jobErr').hidden = true; });
$('name').addEventListener('input', () => { $('nameErr').hidden = true; $('name').removeAttribute('aria-invalid'); });
form.addEventListener('submit', e => {
  e.preventDefault();
  const job = form.querySelector('[name=job]:checked');
  const name = $('name').value.trim();
  $('jobErr').hidden = !!job;
  $('nameErr').hidden = !!name;
  $('name').setAttribute('aria-invalid', !name);
  if (!job) return form.querySelector('[name=job]').focus();
  if (!name) return $('name').focus();
  $('nJob').textContent = job.value;
  $('nPrice').textContent = job.dataset.price;
  $('nDate').textContent = $('date').value;
  $('nName').textContent = name;
  form.hidden = true;
  note.hidden = false;
  $('noteTitle').focus();
});
$('edit').addEventListener('click', () => {
  note.hidden = true;
  form.hidden = false;
  $('name').focus();
});
</script>
</body>
</html>
```
