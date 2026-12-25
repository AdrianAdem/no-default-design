## Subject block
- **Subject:** driftwatch, an open-source, read-only CLI that compares a live PostgreSQL schema with the repository's migration files.
- **Audience:** backend developers just bitten by a hand-edited production table.
- **Page job:** copy `pipx install driftwatch`.
- **World:** psql's `\d` listing, numbered migration files, the late-night `ALTER TABLE`, a failed CI job.
- **References:** none. No web research was possible.

**Sitemap:** one page, no navigation. Primary CTA: "Copy install command".

No photos could be searched, so all four directions are type only.

## Four directions
1. **Marked listing.** bg `#EEF1F5`, accent `#FFD43B`; Schibsted Grotesk + Fragment Mono. `LAYOUT: Story in turns / how do you work / hierarchical / beside / report rows`. Order: listing, report, CI, limits, install. Signature: `\d orders` with three drifted lines highlighted, as you would mark a printout.
2. **The statement (the risky one).** bg `#FF5A1F`, accent `#111111`; Bricolage Grotesque + Azeret Mono. `LAYOUT: Offer first / do you do this / text-led / below / three difference kinds`. Order: statement, install, kinds, CI. Signature: the hand-typed `ALTER TABLE` at poster size.
3. **Two ledgers.** bg `#FFFFFF`, accent `#1F4FD8`; Public Sans + Red Hat Mono. `LAYOUT: Side column / is it to my taste / unequal / own column / paired rows`. Order: install column beside pairs, CI, licence. Signature: "migrations say" against "database has".
4. **Migrations folder.** bg `#1E3A34`, accent `#F2A7C3`; Familjen Grotesk + Courier Prime. `LAYOUT: Directory / what is it like / modular / beside / file index`. Order: file list, check, CI, install. Signature: numbered migration files, then one change with no file.

**Pick: 1.** Nobody can answer, so I chose by the generic-default test. The usual dev-tool page is dark, with a terminal window and feature cards. Direction 3 is what any diff tool would do, and 2 says little about comparing. Direction 1 depends on PostgreSQL's own listing format.

## Token plan
- **Colours:** ground `#EEF1F5`, sheet `#FFFFFF`, ink `#14202E`, muted `#48586A`, accent `#FFD43B` (drift marks only).
- **Type:** Schibsted Grotesk; Fragment Mono for code. Sizes 13/14/17/22/30 plus display.
- **Shape:** radius 6px, no shadows, 8px spacing unit.
- **Motion:** 150ms state changes, 350ms header fade. One staged moment: the marker strokes the three lines (500ms each).
- **Hero anchor:** type, the annotated listing.
- **Contact layout:** none. **Toolbox:** none, native elements suffice.

## Unconfirmed, to check before publishing
- The report wording, table, column and migration names are invented.
- I assumed it runs from the repository root and finds migrations itself.
- I assumed it detects nullability, extra columns and missing indexes.
- I assumed it works with a role that has no write privileges.
- The GitHub Actions example is untested.
- A repository link is missing because no URL was given. Any legal pages depend on the publisher's country.

## Not checked
Nothing was rendered. The floor audit, `edge_check.py`, contrast measurement, button cap-centring and iPhone Safari are all unchecked. The review step was skipped as instructed.

```html
<!-- fontsource: schibsted-grotesk, fragment-mono -->
<!doctype html>
<html lang="en" style="--top:#EEF1F5; background:#EEF1F5">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>driftwatch: find hand edits in your Postgres schema</title>
<style>
:root{--sheet:#fff;--ink:#14202E;--muted:#48586A;--mark:#FFD43B;--r:6px;
  --sans:'Schibsted Grotesk','Schibsted Grotesk Variable',system-ui,sans-serif;
  --mono:'Fragment Mono',ui-monospace,Menlo,Consolas,monospace}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:80px;-webkit-text-size-adjust:100%}
body{background:var(--top);color:var(--ink);font:400 17px/1.55 var(--sans)}
body.past{background:var(--ink);transition:background-color 0s .35s}
main{background:var(--top)}
.wrap{width:min(1200px,100% - 80px);margin-inline:auto}
h1,h2{text-wrap:balance;font-weight:700}
h1{font-size:clamp(2.7rem,5.6vw,5rem);line-height:1.04;letter-spacing:-.03em;max-width:13em}
h2{font-size:30px;line-height:1.2;letter-spacing:-.015em;margin-bottom:24px}
p{max-width:62ch;text-wrap:pretty}
p+p{margin-top:16px}
code,pre{font-family:var(--mono)}

.head{position:sticky;top:0;z-index:5;transition:background-color .35s ease}
.past .head{background:var(--top)}
.head .wrap{display:flex;align-items:center;justify-content:space-between;height:72px}
.name{font-size:22px;font-weight:700;color:var(--ink);text-decoration:none;display:inline-flex;align-items:center;min-height:44px}

button{font:700 17px/1 var(--sans);min-height:52px;padding:0 24px;border-radius:var(--r);border:2px solid var(--ink);
  background:var(--ink);color:#fff;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;white-space:nowrap;
  transition:background-color .15s ease,color .15s ease}
button span{transition:opacity .15s ease}
button.swap span{opacity:0}
button.quiet{background:transparent;color:var(--ink);min-height:44px;padding:0 16px;min-width:232px}
button:active{background:var(--muted);border-color:var(--muted);color:#fff}
:focus-visible{outline:3px solid #1F5FBF;outline-offset:3px}
@media (hover:hover){
  button:hover{background:#2B3D54}
  button.quiet:hover{background:var(--ink);color:#fff}
}

.hero{padding-top:24px}
.hero-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,672px);gap:48px;margin-top:48px;align-items:start}
.lead{font-size:22px;line-height:1.45;max-width:30em}
.install{margin-top:24px;max-width:360px;display:grid;gap:8px}
.cmd{display:block;background:var(--sheet);border:1px solid #6F7F90;border-radius:var(--r);padding:12px 16px;font-size:17px;line-height:1.6;overflow-x:auto;white-space:nowrap;user-select:all}
.status{font-size:14px;line-height:24px;min-height:48px;color:var(--muted)}
.facts{font-size:14px;color:var(--muted)}

figure{min-width:0}
.sheet{background:var(--sheet);border-radius:var(--r);padding:24px;overflow-x:auto}
.ln{display:grid;grid-template-columns:41ch minmax(0,1fr);column-gap:16px;align-items:baseline;font:400 17px/32px var(--mono)}
.ln code{white-space:pre;font-size:inherit}
.note{font:700 14px/24px var(--sans)}
mark{color:inherit;padding:4px 0;background:linear-gradient(var(--mark),var(--mark)) left/100% 100% no-repeat;
  animation:stroke .5s cubic-bezier(.3,.6,.3,1) both}
.m2 mark{animation-delay:1s}.m3 mark{animation-delay:1.5s}.m1 mark{animation-delay:.5s}
@keyframes stroke{from{background-size:0 100%}}
s{text-decoration-thickness:2px}
figcaption{font-size:14px;color:var(--muted);margin-top:16px;max-width:60ch}

.sec{padding-top:96px}
.split{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:start}
.run{display:block;font-size:17px;padding-bottom:24px;overflow-x:auto;white-space:nowrap}
.report{background:var(--sheet);border-radius:var(--r);padding:24px}
dl{display:grid;grid-template-columns:fit-content(56%) minmax(0,1fr);column-gap:32px;row-gap:16px}
dt{font:400 14px/26px var(--mono);overflow-wrap:anywhere}
dd{line-height:26px}
.total{margin-top:24px;font-weight:700}
pre{background:var(--sheet);border-radius:var(--r);padding:24px;font-size:14px;line-height:24px;overflow-x:auto;min-width:0}
.limits{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px}
.close{padding-block:96px}
.close .then{margin-top:8px;color:var(--muted)}
.close .then code{font-size:14px;color:var(--ink);overflow-wrap:anywhere}

footer{background:var(--ink);color:#EEF1F5;padding:48px 0}
footer .wrap{display:flex;flex-wrap:wrap;gap:24px 96px}
footer strong{display:block;font-size:14px;color:#B8C4D2;font-weight:400}

@media (max-width:1100px){
  .hero-grid{grid-template-columns:minmax(0,1fr)}
  figure{max-width:672px}
}
@media (max-width:760px){
  .wrap{width:calc(100% - 40px)}
  .head .wrap{height:56px}
  .head button{display:none}
  .hero{padding-top:8px}
  h1{letter-spacing:-.035em}
  .hero-grid{margin-top:16px;gap:24px}
  .lead{font-size:17px}
  .install{margin-top:16px;max-width:none}
  .sheet{padding:16px}
  .ln{display:block;font-size:13px;line-height:26px}
  .note{display:block;padding-left:2ch;margin-bottom:8px}
  .split,.limits{grid-template-columns:minmax(0,1fr);gap:24px}
  .sec{padding-top:64px}
  .close{padding-block:64px}
  .report,pre{padding:16px}
  pre{font-size:13px}
  .run{font-size:14px}
  dl{grid-template-columns:minmax(0,1fr);row-gap:0}
  dd{margin-bottom:16px}
}
@media (max-width:760px),(pointer:coarse){
  body::before{content:"";position:fixed;inset:0 0 auto;height:4px;z-index:6;background:var(--top);pointer-events:none}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{transition:none!important;animation:none!important}
  html{scroll-behavior:auto}
}
</style>
</head>
<body>
<header class="head">
  <div class="wrap">
    <a class="name" href="#top" aria-current="page">driftwatch</a>
    <button type="button" class="quiet" data-copy><span>Copy install command</span></button>
  </div>
</header>

<main id="top">
  <section class="hero wrap" data-layout-family="annotated-listing">
    <h1>Find hand edits in your Postgres schema</h1>
    <div class="hero-grid">
      <div>
        <p class="lead">driftwatch compares your live database with the migration files in your repo and reports what differs.</p>
        <div class="install">
          <code class="cmd" id="cmd">pipx install driftwatch</code>
          <button type="button" data-copy><span>Copy install command</span></button>
          <p class="status" role="status"></p>
        </div>
        <p class="facts">Never writes to your database. PostgreSQL only. MIT licence.</p>
      </div>

      <figure>
        <div class="sheet">
          <div class="ln"><code>orders=&gt; \d orders</code></div>
          <div class="ln"><code>          Table "public.orders"</code></div>
          <div class="ln"><code>   Column    |  Type   | Nullable</code></div>
          <div class="ln"><code>-------------+---------+----------</code></div>
          <div class="ln"><code> id          | bigint  | not null</code></div>
          <div class="ln"><code> customer_id | bigint  | not null</code></div>
          <div class="ln"><code> total_cents | integer | not null</code></div>
          <div class="ln m1"><code><mark> status      | text    |         </mark></code><span class="note">migrations: not null</span></div>
          <div class="ln m2"><code><mark> hotfix_note | text    |         </mark></code><span class="note">in no migration</span></div>
          <div class="ln"><code> placed_on   | date    | not null</code></div>
          <div class="ln"><code>Indexes:</code></div>
          <div class="ln"><code>  "orders_pkey" PRIMARY KEY, btree (id)</code></div>
          <div class="ln m3"><code><mark>  <s>"orders_customer_id_idx"</s></mark></code><span class="note">gone from database</span></div>
        </div>
        <figcaption>An example table after some late-night SQL. The highlighted lines no longer match the migrations. Collation and Default columns are left out.</figcaption>
      </figure>
    </div>
  </section>

  <section class="sec wrap split" data-layout-family="report">
    <div>
      <h2>Run it from your repository</h2>
      <p>Point it at a database. It reads the schema there, compares it with your migration files and names each difference.</p>
    </div>
    <div class="report">
      <code class="run">driftwatch check --db $DATABASE_URL</code>
      <dl>
        <dt>orders.status</dt><dd>nullable in database, NOT NULL in migrations</dd>
        <dt>orders.hotfix_note</dt><dd>in database, not in migrations</dd>
        <dt>orders_customer_id_idx</dt><dd>in migrations, not in database</dd>
      </dl>
      <p class="total">3 differences. The command exits non-zero.</p>
    </div>
  </section>

  <section class="sec wrap split" data-layout-family="split-code">
    <div>
      <h2>Let CI notice before you do</h2>
      <p>Drift makes the command exit non-zero, so the job fails without any extra scripting.</p>
      <p>A nightly run catches edits made between deploys. If you run it on a branch with migrations that are not applied yet, expect those to show up as differences.</p>
      <p>The runner needs network access to the database.</p>
    </div>
<pre tabindex="0" aria-label="GitHub Actions example"><code>name: schema-drift
on:
  schedule:
    - cron: "0 5 * * *"
jobs:
  drift:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - run: pipx install driftwatch
      - run: driftwatch check --db "$DATABASE_URL"
        env:
          DATABASE_URL: ${{ secrets.DATABASE_URL }}</code></pre>
  </section>

  <section class="sec wrap limits" data-layout-family="text-column">
    <h2>Before you point it at production</h2>
    <div>
      <p>driftwatch never writes to the database. It reports differences and leaves the fix to you, whether that is a new migration or undoing the manual change. You can also connect with a role that has no write privileges, so PostgreSQL enforces the same thing.</p>
      <p>It works with PostgreSQL only for now. The source is open under the MIT licence.</p>
    </div>
  </section>

  <section class="close wrap" data-layout-family="command">
    <h2>Check your own schema</h2>
    <div class="install">
      <code class="cmd">pipx install driftwatch</code>
      <button type="button" data-copy><span>Copy install command</span></button>
      <p class="status" role="status"></p>
    </div>
    <p class="then">Then, in your repository: <code>driftwatch check --db $DATABASE_URL</code></p>
  </section>
</main>

<footer>
  <div class="wrap">
    <p><strong>Tool</strong>driftwatch</p>
    <p><strong>Database</strong>PostgreSQL</p>
    <p><strong>Licence</strong>MIT</p>
  </div>
</footer>

<script>
(function(){
  var root = document.documentElement, body = document.body, CMD = 'pipx install driftwatch';
  requestAnimationFrame(function(){ requestAnimationFrame(function(){ root.style.background = ''; }); });
  function onScroll(){ body.classList.toggle('past', window.scrollY > 24); }
  addEventListener('scroll', onScroll, {passive:true});
  onScroll();

  function legacyCopy(){
    var t = document.createElement('textarea');
    t.value = CMD; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
    body.appendChild(t); t.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    t.remove();
    return ok;
  }
  function copy(){
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(CMD).then(function(){ return true; }, legacyCopy);
    }
    return Promise.resolve(legacyCopy());
  }
  function label(btn, text){
    var s = btn.querySelector('span');
    btn.classList.add('swap');
    setTimeout(function(){ s.textContent = text; btn.classList.remove('swap'); }, 150);
  }
  document.querySelectorAll('[data-copy]').forEach(function(btn){
    var timer;
    btn.addEventListener('click', function(){
      copy().then(function(ok){
        var box = btn.closest('.install') || document.querySelector('.hero .install');
        var status = box.querySelector('.status');
        btn.focus({preventScroll:true});
        if (ok) {
          label(btn, 'Copied');
          status.textContent = 'Paste it into your terminal.';
        } else {
          var range = document.createRange();
          range.selectNodeContents(box.querySelector('.cmd'));
          getSelection().removeAllRanges();
          getSelection().addRange(range);
          box.scrollIntoView({block:'center'});
          status.textContent = 'Copying was blocked. The command is selected: press Ctrl+C or Cmd+C.';
        }
        clearTimeout(timer);
        if (ok) timer = setTimeout(function(){ label(btn, 'Copy install command'); status.textContent = ''; }, 2400);
      });
    });
  });
})();
</script>
</body>
</html>
```
