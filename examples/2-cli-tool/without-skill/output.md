**Notes**

- **Idea:** the page is organised around one picture, migrations against live database, with the drifted rows physically knocked out of line. Yellow is used only for drift and the copy action.
- **Action:** the install command is in the first screen and repeated at the end. These are the only buttons. If clipboard access fails, the command is selected and the reader is told to copy it by hand.
- **No proof invented:** there are no quotes, numbers, badges or repository links.
- **Assumptions to confirm before shipping:**
  - The comparison table is illustrative and labelled as such. It assumes driftwatch detects column type changes, extra columns and missing indexes.
  - "Compares schema, not rows" is my reading of the brief.
  - The GitHub Actions snippet assumes `pipx` is on the runner and the runner can reach the database.
  - The brief does not say which migration tools are supported, so the page doesn't either. Developers will want to know this.
- **Not tested:** I have not rendered this page or run its script.

```html
<!-- fontsource: schibsted-grotesk, ibm-plex-mono -->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>driftwatch: find where your PostgreSQL schema left your migrations</title>
<meta name="description" content="Open-source command line tool that compares a live PostgreSQL schema with your migration files and reports what differs. It never writes to the database.">
<style>
:root{
  --paper:#f2f3ef; --sheet:#fff; --ink:#12161c; --soft:#4b545f; --rule:#c9cec6;
  --drift:#ffd12e; --drift-wash:#fff0b3;
  --sans:"Schibsted Grotesk",system-ui,sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;
}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--paper);color:var(--ink);font:400 1.0625rem/1.55 var(--sans);-webkit-font-smoothing:antialiased}
.wrap{max-width:1080px;margin:0 auto;padding:0 32px}
header{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:8px;padding-top:24px;padding-bottom:16px;border-bottom:2px solid var(--ink)}
.name{font:600 1.125rem var(--mono)}
.meta{font:400 .875rem var(--mono);color:var(--soft)}
.hero{padding-top:64px;padding-bottom:56px}
h1{font-size:clamp(2.25rem,6vw,4.5rem);line-height:1.02;letter-spacing:-.035em;font-weight:800;max-width:15ch}
.lede{font-size:1.25rem;max-width:54ch;margin:24px 0 32px;color:var(--soft)}
.lede strong{color:var(--ink);font-weight:600}
.cmd{display:flex;flex-wrap:wrap;align-items:stretch;max-width:600px;background:var(--ink);color:#fff;border-radius:6px;padding:8px;gap:8px}
.cmd code{flex:1 1 auto;display:flex;align-items:center;padding:8px 12px;font:500 clamp(1rem,3.6vw,1.375rem) var(--mono);white-space:nowrap}
.cmd code::before{content:"$";color:#8d98a5;margin-right:.7em;user-select:none}
.copy{flex:0 0 auto;min-width:148px;min-height:52px;border:0;border-radius:3px;background:var(--drift);color:var(--ink);font:800 1rem var(--sans);cursor:pointer;padding:0 20px}
.copy:hover{background:#ffdd66}
.copy:focus-visible{outline:3px solid #fff;outline-offset:-6px;box-shadow:0 0 0 3px var(--ink)}
.status{min-height:1.6em;margin-top:8px;font-size:.9375rem;color:var(--soft)}
.then{font-size:.9375rem;color:var(--soft)}
.then code{font:500 .9375rem var(--mono);color:var(--ink);overflow-wrap:anywhere}
figure{padding-bottom:88px}
figcaption{display:flex;justify-content:space-between;flex-wrap:wrap;gap:4px 24px;margin-bottom:12px}
figcaption b{font-weight:800}
figcaption span{color:var(--soft);font-size:.9375rem}
.ledger{font:400 .9375rem var(--mono);padding-right:20px}
.row{display:grid;grid-template-columns:1.4fr 1fr 1fr 6.5rem;background:var(--sheet);border:1px solid var(--rule);border-bottom:0}
.row:last-child{border-bottom:1px solid var(--rule)}
.row>div{padding:12px 16px;min-width:0;overflow-wrap:anywhere}
.row>div+div{border-left:1px solid var(--rule)}
.head{background:transparent;font-weight:600;border-color:var(--ink);border-width:0 0 2px}
.head>div+div{border-left-color:transparent}
.row.d{position:relative;background:var(--drift-wash);border-color:var(--ink);border-bottom:1px solid var(--ink);transform:translateX(20px);animation:slip .5s .5s cubic-bezier(.3,1.5,.6,1) both}
.row.d+.row.d{border-top:0}
.row.d>div+div{border-left-color:var(--ink)}
.tag{font-weight:600}
.d .tag{background:var(--drift)}
.none{color:var(--soft)}
@keyframes slip{from{transform:translateX(0)}}
.exit{margin-top:16px;background:var(--ink);color:#fff;padding:14px 16px;font:400 .9375rem var(--mono);border-radius:4px}
.exit b{color:var(--drift);font-weight:600}
section{border-top:2px solid var(--ink);padding-top:48px;padding-bottom:72px}
h2{font-size:clamp(1.625rem,3.4vw,2.25rem);line-height:1.1;letter-spacing:-.02em;font-weight:800;margin-bottom:16px}
.split{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:48px;align-items:start}
.split p{color:var(--soft);margin-bottom:12px;max-width:44ch}
pre{background:var(--sheet);border:1px solid var(--rule);border-radius:4px;padding:20px;overflow-x:auto;font:400 .875rem/1.7 var(--mono)}
.file{font:600 .8125rem var(--mono);margin-bottom:8px}
dl{margin-top:24px}
dl div{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:8px 48px;padding:18px 0;border-top:1px solid var(--rule)}
dt{font-weight:800;font-size:1.1875rem}
dd{color:var(--soft);max-width:56ch}
.last .cmd{margin-top:24px}
footer{border-top:2px solid var(--ink);padding-top:20px;padding-bottom:40px;font:400 .875rem var(--mono);color:var(--soft)}
@media (max-width:760px){
  .wrap{padding:0 18px}
  .hero{padding-top:40px;padding-bottom:40px}
  .split,dl div{grid-template-columns:minmax(0,1fr);gap:8px}
  .split{gap:24px}
  .ledger{padding-right:10px;font-size:.8125rem}
  .row{grid-template-columns:1fr 1fr}
  .row>div{padding:8px 10px}
  .row>div.obj{grid-column:1/-1;border-bottom:1px solid var(--rule);font-weight:600}
  .row>div.obj+div{border-left:0}
  .row>div.tag{grid-column:1/-1;border-left:0;border-top:1px solid var(--rule)}
  .row>div.tag:empty{display:none}
  .row>div[data-l]::before{content:attr(data-l);display:block;font-size:.6875rem;color:var(--soft)}
  .head{display:none}
  .row.d{transform:translateX(10px)}
  .row.d>div{border-color:var(--ink)}
  .row:not(.d){border-bottom:1px solid var(--rule);margin-bottom:8px}
  .row.d{margin-bottom:8px;border-top:1px solid var(--ink)!important}
}
@media (max-width:480px){.copy{flex:1 1 100%}}
@media (prefers-reduced-motion:reduce){.row.d{animation:none}}
</style>
</head>
<body>
<header class="wrap">
  <span class="name">driftwatch</span>
  <span class="meta">open source · MIT · PostgreSQL</span>
</header>

<main>
  <div class="wrap hero">
    <h1>Production has a column your repo has never heard of.</h1>
    <p class="lede">driftwatch compares the schema of a live PostgreSQL database with the migration files in your repository and reports what differs. <strong>It never writes to the database.</strong></p>
    <div class="cmd">
      <code>pipx install driftwatch</code>
      <button class="copy" type="button">Copy command</button>
    </div>
    <p class="status" role="status" aria-live="polite"></p>
    <p class="then">Then, from your repository: <code>driftwatch check --db $DATABASE_URL</code></p>
  </div>

  <figure class="wrap">
    <figcaption>
      <b>A hand-edited <code>orders</code> table</b>
      <span>Illustration of the kind of difference to look for, not captured output.</span>
    </figcaption>
    <div class="ledger" role="table" aria-label="Example comparison of the orders table">
      <div class="row head" role="row">
        <div role="columnheader">orders</div>
        <div role="columnheader">migrations say</div>
        <div role="columnheader">database says</div>
        <div role="columnheader">result</div>
      </div>
      <div class="row" role="row">
        <div class="obj" role="cell">id</div>
        <div role="cell" data-l="migrations">bigint</div>
        <div role="cell" data-l="database">bigint</div>
        <div class="tag" role="cell"></div>
      </div>
      <div class="row d" role="row">
        <div class="obj" role="cell">total_cents</div>
        <div role="cell" data-l="migrations">integer</div>
        <div role="cell" data-l="database">bigint</div>
        <div class="tag" role="cell">changed</div>
      </div>
      <div class="row" role="row">
        <div class="obj" role="cell">status</div>
        <div role="cell" data-l="migrations">text</div>
        <div role="cell" data-l="database">text</div>
        <div class="tag" role="cell"></div>
      </div>
      <div class="row d" role="row">
        <div class="obj" role="cell">hotfix_note</div>
        <div class="none" role="cell" data-l="migrations">not there</div>
        <div role="cell" data-l="database">text</div>
        <div class="tag" role="cell">extra</div>
      </div>
      <div class="row d" role="row">
        <div class="obj" role="cell">orders_user_id_idx</div>
        <div role="cell" data-l="migrations">index</div>
        <div class="none" role="cell" data-l="database">not there</div>
        <div class="tag" role="cell">missing</div>
      </div>
    </div>
    <p class="exit">On drift, <b>driftwatch check</b> exits <b>non-zero</b>.</p>
  </figure>

  <section class="wrap split" aria-labelledby="ci">
    <div>
      <h2 id="ci">Hear about the next one from CI</h2>
      <p>Because drift gives a non-zero exit status, the check works as a CI step with no wrapper script. The job fails and someone looks.</p>
      <p>The runner needs network access to the database you want to check. Keep the connection string in your CI secrets.</p>
    </div>
    <div>
      <div class="file">GitHub Actions, for example</div>
<pre><code>- name: Check for schema drift
  env:
    DATABASE_URL: ${{ secrets.DATABASE_URL }}
  run: |
    pipx install driftwatch
    driftwatch check --db "$DATABASE_URL"</code></pre>
    </div>
  </section>

  <section class="wrap" aria-labelledby="limits">
    <h2 id="limits">Know this before you point it at production</h2>
    <dl>
      <div><dt>It does not write</dt><dd>driftwatch never writes to the database. It tells you what differs and leaves the database as it found it.</dd></div>
      <div><dt>It does not fix drift</dt><dd>You decide what is right: write a migration that adopts the manual change, or undo the change in the database.</dd></div>
      <div><dt>It checks schema</dt><dd>The comparison is between schema and migration files. It is not a check of the rows in your tables.</dd></div>
      <div><dt>PostgreSQL only</dt><dd>Other databases are not supported for now.</dd></div>
    </dl>
  </section>

  <section class="wrap last" aria-labelledby="get">
    <h2 id="get">Find out what else was changed by hand</h2>
    <div class="cmd">
      <code>pipx install driftwatch</code>
      <button class="copy" type="button">Copy command</button>
    </div>
    <p class="status" role="status" aria-live="polite"></p>
  </section>
</main>

<footer class="wrap">driftwatch · MIT licence</footer>

<script>
(function(){
  var text = "pipx install driftwatch";
  function fallback(){
    var t = document.createElement("textarea");
    t.value = text; t.setAttribute("readonly", "");
    t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) {}
    t.remove();
    return ok;
  }
  document.querySelectorAll(".copy").forEach(function(btn){
    var box = btn.parentElement, status = box.nextElementSibling, timer;
    function done(ok){
      clearTimeout(timer);
      if (ok) {
        btn.focus();
        btn.textContent = "Copied";
        status.textContent = "Copied. Paste it into your terminal.";
      } else {
        var range = document.createRange();
        range.selectNodeContents(box.querySelector("code"));
        var sel = window.getSelection();
        sel.removeAllRanges(); sel.addRange(range);
        status.textContent = "Copying was blocked. The command is selected, so copy it by hand.";
      }
      timer = setTimeout(function(){ btn.textContent = "Copy command"; }, 2500);
    }
    btn.addEventListener("click", function(){
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(
          function(){ done(true); },
          function(){ done(fallback()); });
      } else done(fallback());
    });
  });
})();
</script>
</body>
</html>
```
