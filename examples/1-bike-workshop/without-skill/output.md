**Notes**

- **Direction:** the page answers "can I have my bike back today?" first. The headline is the 10am cut-off, backed by a 9-to-6 day bar. It uses enamel blue, a marigold call button and signage-style Barlow, plus a drop-off tag like the one tied to a handlebar.
- **Calling:** there is a call button in the hero and a fixed bar on phones once the hero button scrolls away.
- **Booking:** the brief gives no email, booking system or text-capable number, so the page sends nothing. Visitors pick a job, day and arrival time, get a sentence to say, and call. The page says this plainly. If Sam has an email or booking service, wire it into the tag.
- **Hours:** open or closed status uses Leeds time. On 25 Dec, 26 Dec and 1 Jan it says to ring and check, and those days are not offered for drop-off. Other bank holidays and Sam's own closures are not handled.
- **My wording, for Sam to confirm:** the one-line symptom descriptions under each service, and whether prices include parts (the page says to ask).
- **Not tested:** I have not rendered or run this in a browser.

```html
<!-- fontsource: barlow, barlow-condensed -->
<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ridge Lane Cycles | Bike repair in Leeds | 0113 496 0182</title>
<meta name="description" content="Bike repair at 14 Ridge Lane, Leeds. Most jobs done the same day if the bike arrives before 10. Call 0113 496 0182.">
<link rel="icon" href="data:,">
<style>
  :root{--blue:#1c2f91;--blue-deep:#13206a;--sun:#ffc21a;--ink:#10131f;--muted:#474d63;--paper:#eef0f4;--white:#fff;--line:#c6cad6;
    --display:"Barlow Condensed","Arial Narrow",sans-serif;--body:"Barlow",system-ui,sans-serif}
  *{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth}
  body{font:400 1.0625rem/1.5 var(--body);background:var(--paper);color:var(--ink)}
  a{color:inherit}
  .wrap{width:100%;max-width:1060px;margin:0 auto;padding:0 20px}
  h1,h2,.wordmark,.num{font-family:var(--display);font-weight:800;line-height:1}
  h2{font-size:2.25rem;margin-bottom:6px}
  :focus-visible{outline:3px solid var(--sun);outline-offset:3px;box-shadow:0 0 0 6px var(--ink)}

  .top{background:var(--blue);color:var(--white)}
  header{display:flex;flex-wrap:wrap;gap:8px 16px;justify-content:space-between;align-items:center;padding-top:16px;padding-bottom:16px;border-bottom:1px solid #ffffff38}
  .wordmark{font-size:1.5rem;background:var(--white);color:var(--ink);padding:6px 12px 7px;border-radius:4px;box-shadow:inset 0 0 0 2px var(--white),inset 0 0 0 4px var(--ink)}
  .status{font-weight:600;font-size:.95rem;display:flex;align-items:center;gap:8px}
  .status i{width:10px;height:10px;border-radius:50%;background:transparent;border:2px solid var(--white)}
  .status.open i{background:var(--sun);border-color:var(--sun)}

  .hero{display:grid;gap:32px;padding-top:32px;padding-bottom:40px}
  h1{font-size:clamp(3.4rem,15vw,6.5rem);letter-spacing:-.005em}
  h1 em{font-style:normal;color:var(--sun);display:block}
  .lede{font-size:1.2rem;margin:16px 0 24px;max-width:30ch}
  .actions{display:grid;gap:12px;max-width:440px}
  .btn{display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:60px;padding:10px 20px;border-radius:8px;text-decoration:none;font-weight:700;text-align:center;line-height:1.15}
  .btn-call{background:var(--sun);color:var(--ink)}
  .btn-call .num{font-size:2.3rem}
  .btn-call:hover{background:#ffd056}
  .btn-book{border:2px solid var(--white);font-size:1.15rem}
  .btn-book:hover{background:var(--white);color:var(--blue)}

  .day{background:var(--blue-deep);border-radius:12px;padding:20px;align-self:end}
  .day h2{font-size:1.6rem;margin-bottom:34px}
  .rail{position:relative;display:grid;grid-template-columns:1fr 8fr;height:44px}
  .rail .in{background:var(--sun);border-radius:6px 0 0 6px}
  .rail .work{border-radius:0 6px 6px 0;background:repeating-linear-gradient(115deg,#ffffff2e 0 8px,#ffffff14 8px 16px)}
  .now{position:absolute;top:-8px;bottom:-8px;width:3px;background:var(--white);display:none}
  .now span{position:absolute;bottom:100%;left:50%;transform:translateX(-50%);font-weight:700;font-size:.85rem}
  .hours-axis{position:relative;height:28px;font-weight:700;margin-top:4px}
  .hours-axis span{position:absolute}
  .hours-axis span:nth-child(2){left:11.11%;transform:translateX(-50%)}
  .hours-axis span:nth-child(3){right:0}
  .key{list-style:none;display:grid;gap:6px;margin-top:8px}

  main section{padding-top:44px}
  .sub{color:var(--muted);margin-bottom:18px}
  .book{display:grid;gap:28px;align-items:start}
  fieldset{border:0;min-width:0}
  legend{font-weight:700;margin-bottom:10px}
  .jobs{border-top:2px solid var(--ink)}
  .job{display:grid;grid-template-columns:24px 1fr auto;gap:12px;align-items:center;padding:16px 8px;border-bottom:1px solid var(--line);cursor:pointer}
  .job:has(input:checked){background:var(--white)}
  .job input{width:22px;height:22px;accent-color:var(--blue)}
  .job b{display:block;font-size:1.2rem;line-height:1.25}
  .job small{display:block;color:var(--muted);font-size:.95rem;line-height:1.35}
  .job .num{font-size:2.2rem;color:var(--blue)}
  .when{margin-top:24px}
  .chips{display:flex;flex-wrap:wrap;gap:8px}
  .chip{position:relative;cursor:pointer}
  .chip input{position:absolute;opacity:0}
  .chip span{display:flex;align-items:center;justify-content:center;min-height:48px;padding:8px 16px;border:2px solid var(--line);border-radius:8px;background:var(--white);font-weight:600}
  .chip input:checked+span{background:var(--blue);border-color:var(--blue);color:var(--white)}
  .chip input:focus-visible+span{outline:3px solid var(--ink);outline-offset:2px}
  .chip input:disabled+span{opacity:.5;text-decoration:line-through;cursor:not-allowed}

  .tag{background:var(--white);border:2px solid var(--ink);border-radius:28px 28px 10px 10px;padding:18px 20px 20px}
  .hole{width:22px;height:22px;border-radius:50%;background:var(--paper);border:2px solid var(--ink);margin:0 auto 12px}
  .tag h3{font:800 1.7rem/1.1 var(--display);margin-bottom:8px}
  dl div{display:flex;justify-content:space-between;gap:16px;padding:8px 0;border-bottom:1px dashed var(--line)}
  dt{color:var(--muted)}
  dd{font-weight:700;text-align:right}
  .say{margin:18px 0;font-size:1.15rem}
  .say span{display:block;font-weight:700;margin-top:4px}
  .tag .btn-call{border:2px solid var(--ink)}
  .fine{font-size:.95rem;color:var(--muted);margin-top:12px}

  .find{display:grid;gap:28px;padding-bottom:48px}
  address{font-style:normal;font-size:1.35rem;line-height:1.4;margin:10px 0 14px}
  .map{display:inline-flex;align-items:center;min-height:48px;font-weight:700;color:var(--blue)}
  table{width:100%;border-collapse:collapse;margin-top:10px}
  th,td{text-align:left;padding:7px 8px;border-bottom:1px solid var(--line);font-weight:400}
  td{text-align:right}
  tr.today{background:var(--ink);color:var(--white)}
  tr.today th,tr.today td{font-weight:700}
  footer{background:var(--ink);color:var(--white);padding:24px 0;font-size:.95rem}

  .bar{position:fixed;left:0;right:0;bottom:0;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:var(--ink);transition:transform .2s}
  .bar .btn{min-height:54px;font-size:1.25rem}
  .bar.hide{transform:translateY(100%);visibility:hidden}
  body{padding-bottom:76px}

  @media (min-width:820px){
    body{padding-bottom:0}
    .bar{display:none}
    .hero{grid-template-columns:1.15fr 1fr;gap:48px;padding-top:56px;padding-bottom:56px}
    h1{font-size:clamp(4.5rem,8vw,6.5rem)}
    .book{grid-template-columns:1.25fr 1fr;gap:48px}
    .tag{position:sticky;top:20px}
    .find{grid-template-columns:1.25fr 1fr;gap:48px}
  }
  @media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.bar{transition:none}}
</style>
</head>
<body>
<div class="top">
  <header class="wrap">
    <p class="wordmark">Ridge Lane Cycles</p>
    <p class="status" id="status"><i aria-hidden="true"></i><span>Tuesday to Saturday, 9 to 6</span></p>
  </header>
  <div class="wrap hero">
    <div>
      <h1>Bike broken? <em>In before 10.</em></h1>
      <p class="lede">Most jobs are done the same day. Sam Okafor repairs bikes at 14 Ridge Lane, Leeds.</p>
      <div class="actions">
        <a class="btn btn-call" id="heroCall" href="tel:+441134960182">Call Sam <span class="num">0113 496 0182</span></a>
        <a class="btn btn-book" href="#book">Book a drop-off</a>
      </div>
    </div>
    <div class="day">
      <h2>How a same-day repair goes</h2>
      <div class="rail" aria-hidden="true">
        <div class="in"></div><div class="work"></div>
        <div class="now" id="now"><span>Now</span></div>
      </div>
      <div class="hours-axis" aria-hidden="true"><span>9am</span><span>10am</span><span>6pm</span></div>
      <ul class="key">
        <li><strong>9 to 10:</strong> drop your bike off.</li>
        <li><strong>Same day:</strong> most jobs are finished.</li>
        <li><strong>By 6:</strong> the workshop closes, so collect before then.</li>
      </ul>
    </div>
  </div>
</div>

<main class="wrap">
  <section id="book">
    <h2>What’s wrong with it?</h2>
    <p class="sub">Pick the closest. If you’re not sure, ring and describe it.</p>
    <form class="book" id="form" onsubmit="return false">
      <div>
        <fieldset class="jobs">
          <legend class="fine">Services and prices</legend>
          <label class="job"><input type="radio" name="job" value="Puncture repair" data-price="£12" data-say="a puncture repair" checked>
            <span><b>Puncture repair</b><small>Flat tyre, or one that keeps going soft</small></span><span class="num">£12</span></label>
          <label class="job"><input type="radio" name="job" value="Safety check" data-price="£25" data-say="a safety check">
            <span><b>Safety check</b><small>Something feels off and you want it looked over</small></span><span class="num">£25</span></label>
          <label class="job"><input type="radio" name="job" value="Full service" data-price="£75" data-say="a full service">
            <span><b>Full service</b><small>Overdue, worn or rough all round</small></span><span class="num">£75</span></label>
          <label class="job"><input type="radio" name="job" value="E-bike diagnostics" data-price="£40" data-say="e-bike diagnostics">
            <span><b>E-bike diagnostics</b><small>Motor, battery or display playing up</small></span><span class="num">£40</span></label>
        </fieldset>
        <fieldset class="when" id="dayField" hidden><legend>Which day?</legend><div class="chips" id="days"></div></fieldset>
        <fieldset class="when"><legend>What time can you get here?</legend>
          <div class="chips">
            <label class="chip"><input type="radio" name="time" value="before 10" id="early" checked><span>Before 10</span></label>
            <label class="chip"><input type="radio" name="time" value="after 10" id="late"><span>After 10</span></label>
          </div>
        </fieldset>
      </div>
      <div class="tag">
        <div class="hole" aria-hidden="true"></div>
        <h3>Your drop-off</h3>
        <dl aria-live="polite">
          <div><dt>Job</dt><dd id="tJob">Puncture repair</dd></div>
          <div><dt>Price</dt><dd id="tPrice">£12</dd></div>
          <div><dt>Drop off</dt><dd id="tWhen">Before 10</dd></div>
          <div><dt>Ready</dt><dd id="tReady">Usually same day</dd></div>
        </dl>
        <p class="say">Ring and say:<span id="tSay">“I’d like to drop my bike in before 10 for a puncture repair.”</span></p>
        <a class="btn btn-call" href="tel:+441134960182">Call to book <span class="num">0113 496 0182</span></a>
        <p class="fine">This page doesn’t send anything. Your drop-off is booked once you’ve agreed it with Sam on the phone. Ask about parts when you call.</p>
      </div>
    </form>
  </section>

  <section class="find">
    <div>
      <h2>Where to bring it</h2>
      <address>Ridge Lane Cycles<br>14 Ridge Lane<br>Leeds</address>
      <a class="map" href="https://www.openstreetmap.org/search?query=14%20Ridge%20Lane%2C%20Leeds">Get directions</a>
    </div>
    <div>
      <h2>Opening hours</h2>
      <table>
        <tbody id="hours">
          <tr data-d="1"><th scope="row">Monday</th><td>Closed</td></tr>
          <tr data-d="2"><th scope="row">Tuesday</th><td>9am to 6pm</td></tr>
          <tr data-d="3"><th scope="row">Wednesday</th><td>9am to 6pm</td></tr>
          <tr data-d="4"><th scope="row">Thursday</th><td>9am to 6pm</td></tr>
          <tr data-d="5"><th scope="row">Friday</th><td>9am to 6pm</td></tr>
          <tr data-d="6"><th scope="row">Saturday</th><td>9am to 6pm</td></tr>
          <tr data-d="0"><th scope="row">Sunday</th><td>Closed</td></tr>
        </tbody>
      </table>
      <p class="fine">Around bank holidays, ring before you set off.</p>
    </div>
  </section>
</main>

<footer><div class="wrap">Ridge Lane Cycles, 14 Ridge Lane, Leeds. <a href="tel:+441134960182">0113 496 0182</a></div></footer>
<div class="bar" id="bar"><a class="btn btn-call" href="tel:+441134960182">Call 0113 496 0182</a></div>

<script>
(function(){
  var $ = function(id){ return document.getElementById(id); };
  var p = {};
  new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',hourCycle:'h23'})
    .formatToParts(new Date()).forEach(function(x){ p[x.type] = +x.value; });
  var t = p.hour + p.minute / 60;
  function dayAt(i){ return new Date(Date.UTC(p.year, p.month - 1, p.day + i, 12)); }
  function holiday(d){ return ['12-25','12-26','01-01'].indexOf(d.toISOString().slice(5,10)) > -1; }
  function isOpenDay(d){ return d.getUTCDay() >= 2 && !holiday(d); }
  function fmt(d, o){ o.timeZone = 'UTC'; return d.toLocaleDateString('en-GB', o); }

  var today = dayAt(0), next = 1;
  while (!isOpenDay(dayAt(next))) next++;
  var nextName = next === 1 ? 'tomorrow' : fmt(dayAt(next), {weekday:'long'});
  var openNow = isOpenDay(today) && t >= 9 && t < 18;
  var msg = holiday(today) ? 'Holiday today: ring to check we’re open'
    : openNow ? 'Open now until 6pm'
    : isOpenDay(today) && t < 9 ? 'Opens today at 9am'
    : 'Closed now. Opens ' + nextName + ' at 9am';
  $('status').querySelector('span').textContent = msg;
  if (openNow) {
    $('status').classList.add('open');
    $('now').style.display = 'block';
    $('now').style.left = ((t - 9) / 9 * 100) + '%';
  }
  var row = document.querySelector('#hours tr[data-d="' + today.getUTCDay() + '"]');
  if (row) row.className = 'today';

  for (var i = 0, n = 0; n < 5 && i < 21; i++) {
    var d = dayAt(i);
    if (!isOpenDay(d) || (i === 0 && t >= 18)) continue;
    var label = document.createElement('label');
    label.className = 'chip';
    label.innerHTML = '<input type="radio" name="day"><span></span>';
    var input = label.firstChild;
    input.value = i === 0 ? 'today' : i === 1 ? 'tomorrow' : 'on ' + fmt(d, {weekday:'long', day:'numeric', month:'long'});
    input.dataset.short = i === 0 ? 'Today' : i === 1 ? 'Tomorrow' : fmt(d, {weekday:'short', day:'numeric', month:'short'});
    input.dataset.today = i === 0 ? '1' : '';
    input.checked = n === 0;
    label.lastChild.textContent = input.dataset.short;
    $('days').appendChild(label);
    n++;
  }
  $('dayField').hidden = false;

  function update(){
    var job = document.querySelector('input[name=job]:checked');
    var day = document.querySelector('input[name=day]:checked');
    var missed = !!(day && day.dataset.today && t >= 10);
    $('early').disabled = missed;
    if (missed) $('late').checked = true;
    var early = $('early').checked;
    $('tJob').textContent = job.value;
    $('tPrice').textContent = job.dataset.price;
    $('tWhen').textContent = (day ? day.dataset.short + ', ' : '') + (early ? 'before 10' : 'after 10');
    $('tReady').textContent = early ? 'Usually same day' : 'Ask when you call';
    $('tSay').textContent = '“I’d like to drop my bike in ' + (day ? day.value + ' ' : '') + (early ? 'before' : 'after') + ' 10 for ' + job.dataset.say + '.”';
  }
  $('form').addEventListener('change', update);
  update();

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function(e){ $('bar').classList.toggle('hide', e[0].isIntersecting); }).observe($('heroCall'));
  }
})();
</script>
</body>
</html>
```
