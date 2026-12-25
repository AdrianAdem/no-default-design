**Subject block**
- SUBJECT: open-source CLI that compares a live PostgreSQL schema with the repo's migration files.
- AUDIENCE: backend developers just bitten by a hand-edited production table. Assumed mostly on desktop.
- PAGE JOB: copy the install command.
- WORLD: migration files, `ALTER TABLE`, side-by-side diffs, failed CI steps.
- REFERENCES: none. I could not search, and the brief rules out photos.
- CONSTRAINTS: only the brief's facts; no users or numbers.

SITEMAP: one page, no navigation. Hero, example comparison, CI, limits with install.

**Four directions**
1. **Two readings**: #F3F5F7 / #FFD43B; Schibsted Grotesk, Commit Mono; type only; story in turns; one table shown twice, differences highlighted.
2. **Failed step**: #FFFFFF / #B42318; Overpass; type only; offer first; a CI step stopping a merge.
3. **Drift index**: #E9EEF2 / #1F4FD8; Public Sans; side column; a list of drift kinds, which would require inventing coverage.
4. **Wordmark** (risky): #1D3FBB / #FFFFFF; Big Shoulders; catalogue; a cropped "driftwatch".

**Pick: 1.** With the words covered, it alone still shows a schema comparison.

**Tokens:** paper #F3F5F7, sheet #FFF, ink #15212C, muted #4A5A68, mark #FFD43B (differences only). Radius 4px, no shadows, 8px unit. Motion .15s and .6s; one highlighter sweep.

**UNCONFIRMED**
- That driftwatch detects type, nullability and added-column changes. The page labels the table as a made-up example, not real output.
- That the GitHub Actions snippet works (pipx on the runner, database reachable).

No repository link, author or legal pages were given, so none appear.

**Not checked:** verification skipped; the page has not been rendered or tested.

```html
<!-- fontsource: schibsted-grotesk, commit-mono -->
<!doctype html>
<html lang="en" style="--top:#F3F5F7; background:#F3F5F7">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>driftwatch: find where your Postgres schema differs from your migrations</title>
<style>
:root{--sheet:#FFFFFF;--ink:#15212C;--muted:#4A5A68;--mark:#FFD43B;--footer:#15212C;
  --mono:"Commit Mono",ui-monospace,Menlo,Consolas,monospace;--r:4px}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{background:var(--top);color:var(--ink);font:400 17px/1.55 "Schibsted Grotesk",system-ui,sans-serif}
body.past{background:var(--footer);transition:background-color 0s .35s}
main{background:var(--top)}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
h1,h2{text-wrap:balance;font-weight:800}
h1{font-size:clamp(2.75rem,6.6vw,6rem);line-height:1.02;letter-spacing:-.035em;max-width:12.5em}
h2{font-size:22px;line-height:1.2;letter-spacing:-.01em}
p{max-width:60ch;text-wrap:pretty}
code,pre{font-family:var(--mono);font-variant-ligatures:none}
.small{font-size:14px;color:var(--muted)}

.head{position:sticky;top:0;z-index:5;transition:background-color .35s ease}
.past .head{background:var(--top)}
.head .wrap{display:flex;justify-content:space-between;align-items:center;height:72px}
.name{display:inline-flex;align-items:center;min-height:44px;color:inherit;text-decoration:none;font-size:22px;font-weight:800;letter-spacing:-.02em}

button{font:800 17px/1.2 "Schibsted Grotesk",system-ui,sans-serif;background:var(--ink);color:#fff;border:2px solid var(--ink);
  border-radius:var(--r);min-height:56px;min-width:232px;padding:0 24px;cursor:pointer;white-space:nowrap;
  transition:background-color .15s ease,color .15s ease}
button:active{background:var(--sheet);color:var(--ink)}
.head button{min-height:44px;min-width:216px;font-size:14px}
@media (hover:hover){button:hover{background:#2D4256;border-color:#2D4256}}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}

.install{display:flex;flex-wrap:wrap;gap:12px}
.cmd{display:flex;align-items:center;min-height:56px;padding:8px 24px 8px 16px;background:var(--sheet);border:2px solid var(--ink);border-radius:var(--r);font-size:17px}
.cmd code{user-select:all;overflow-wrap:anywhere}
.cmd::before{content:"$";font-family:var(--mono);color:var(--muted);margin-right:16px}

.hero{padding-top:48px;padding-bottom:48px}
.hero .lead{font-size:22px;line-height:1.45;margin:24px 0 32px;max-width:48ch}
.hero .small{margin-top:16px}

.sheet{background:var(--sheet)}
.pad{padding-top:48px;padding-bottom:48px}
.intro{margin-bottom:32px}
.intro p{margin-top:8px}

.diff{font:14px/1.5 var(--mono);max-width:1040px}
.r{display:grid;grid-template-columns:1fr 1.2fr 1.2fr 1.1fr;grid-template-areas:"name was now note";column-gap:24px;align-items:baseline;padding:8px 16px;border-radius:var(--r)}
.r>:nth-child(1){grid-area:name;font-weight:700}
.r>:nth-child(2){grid-area:was}
.r>:nth-child(3){grid-area:now}
.r>:nth-child(4){grid-area:note;font-family:"Schibsted Grotesk",system-ui,sans-serif;font-weight:800}
.r.h{background:var(--top);font-family:"Schibsted Grotesk",system-ui,sans-serif;font-weight:800;margin-bottom:8px}
.r.h>*{font-weight:800}
.r.h>:nth-child(1){font-family:var(--mono)}
.m{font-weight:700;padding:4px 8px;margin-left:-8px;-webkit-box-decoration-break:clone;box-decoration-break:clone;
  background:linear-gradient(var(--mark),var(--mark)) left/100% 100% no-repeat;
  transition:background-size .6s cubic-bezier(.22,1,.36,1) var(--d,0s)}
.wait .m{background-size:0 100%;transition:none}
.after{margin-top:32px;font-size:22px;line-height:1.4;max-width:44ch}
.diffnote{margin-top:16px}

.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:48px;align-items:start}
.split h2{font-size:32px;margin-bottom:16px;letter-spacing:-.02em}
.run{margin-top:24px}
.run code{display:block;margin-top:8px;font-size:14px;user-select:all;overflow-wrap:anywhere}
pre{background:var(--ink);color:#fff;border-radius:var(--r);padding:24px;font-size:14px;line-height:1.72;white-space:pre-wrap;overflow-wrap:anywhere}
pre span{color:#B6C3CF}
dl{display:grid;grid-template-columns:fit-content(40%) minmax(0,1fr);gap:16px 32px;margin-top:8px}
dt{font-weight:800}
.get{background:var(--top);border-radius:var(--r);padding:32px}
.get h3{font-size:22px;line-height:1.3;margin-bottom:16px}
.get .install{flex-direction:column}

footer{background:var(--footer);color:#fff}
footer .wrap{display:grid;grid-template-columns:2fr 1fr 1fr;gap:24px 48px;padding-top:48px;padding-bottom:48px}
footer strong{display:block;margin-bottom:8px}
footer p{color:#C5D0DA;font-size:14px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}

@media (max-width:760px){
  .head .wrap{height:64px}
  .head button{display:none}
  .hero{padding-top:24px}
  .hero .lead{font-size:17px;margin:16px 0 24px}
  .install{flex-direction:column}
  .pad{padding-top:40px;padding-bottom:40px}
  .r{grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-areas:"name note" "was now";column-gap:16px;row-gap:8px;padding:12px 8px}
  .r>:nth-child(4){text-align:right}
  .r.h{grid-template-areas:"was now"}
  .r.h>:nth-child(1),.r.h>:nth-child(4){display:none}
  .split{grid-template-columns:minmax(0,1fr);gap:32px}
  .get{padding:24px}
  footer .wrap{grid-template-columns:1fr}
}
@media (max-width:760px),(pointer:coarse){
  body::before{content:"";position:fixed;inset:0 0 auto;height:4px;z-index:6;background:var(--top);pointer-events:none}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important}}
</style>
</head>
<body>

<header class="head">
  <div class="wrap">
    <a class="name" href="#" aria-current="page">driftwatch</a>
    <button type="button" class="copy">Copy install command</button>
  </div>
</header>

<main>
  <section class="wrap hero" data-layout-family="type-hero">
    <h1>Catch hand edits to your Postgres schema</h1>
    <p class="lead">driftwatch compares your live database with the migration files in your repo and reports what differs.</p>
    <div class="install">
      <div class="cmd"><code>pipx install driftwatch</code></div>
      <button type="button" class="copy">Copy install command</button>
    </div>
    <p class="small">Open source, MIT licence. PostgreSQL only for now. It never writes to your database.</p>
  </section>

  <section class="sheet" data-layout-family="comparison">
    <div class="wrap pad">
      <div class="intro">
        <h2>One table, two versions of it</h2>
        <p>Someone changed <code>orders</code> directly in production. The repo never heard about it.</p>
      </div>
      <div class="diff" id="diff" role="table" aria-label="Example: the orders table in the migrations and in the database">
        <div class="r h" role="row">
          <span role="columnheader">orders</span><span role="columnheader">Migrations say</span>
          <span role="columnheader">Database has</span><span role="columnheader">Difference</span>
        </div>
        <div class="r" role="row">
          <span role="rowheader">id</span><span role="cell">bigint</span><span role="cell">bigint</span><span role="cell"></span>
        </div>
        <div class="r" role="row">
          <span role="rowheader">customer_id</span><span role="cell">bigint</span><span role="cell">bigint</span><span role="cell"></span>
        </div>
        <div class="r" role="row">
          <span role="rowheader">total</span><span role="cell">numeric(10,2)</span>
          <span role="cell"><b class="m">numeric(12,2)</b></span><span role="cell">type changed</span>
        </div>
        <div class="r" role="row">
          <span role="rowheader">status</span><span role="cell">text not null</span>
          <span role="cell"><b class="m" style="--d:.15s">text</b></span><span role="cell">not null gone</span>
        </div>
        <div class="r" role="row">
          <span role="rowheader">refund_note</span><span role="cell">no such column</span>
          <span role="cell"><b class="m" style="--d:.3s">text</b></span><span role="cell">column added</span>
        </div>
      </div>
      <p class="small diffnote">A made-up table to show the idea. This is not a copy of driftwatch's output.</p>
      <p class="after">A hand edit leaves no file behind. Whoever reads the migrations next still believes them.</p>
    </div>
  </section>

  <section class="wrap pad split" data-layout-family="text-and-code">
    <div>
      <h2>Fail the build when they differ</h2>
      <p>driftwatch exits non-zero when it finds drift. Add it as a CI step and the job stops there, before the next migration is built on a wrong assumption.</p>
      <p class="run">To check from your own machine:
        <code>driftwatch check --db $DATABASE_URL</code>
      </p>
    </div>
    <pre><code><span># GitHub Actions step</span>
- name: Check for schema drift
  env:
    DATABASE_URL: ${{ secrets.DATABASE_URL }}
  run: |
    pipx install driftwatch
    driftwatch check --db "$DATABASE_URL"</code></pre>
  </section>

  <section class="sheet" data-layout-family="facts-and-panel">
    <div class="wrap pad split">
      <div>
        <h2>Before you point it at production</h2>
        <dl>
          <dt>Writes</dt><dd>None. It never writes to the database.</dd>
          <dt>Fixes</dt><dd>None either. It reports the difference, and you decide whether to write a migration or undo the edit.</dd>
          <dt>Database</dt><dd>PostgreSQL only, for now.</dd>
          <dt>Licence</dt><dd>MIT.</dd>
        </dl>
      </div>
      <div class="get">
        <h3>Install it with pipx</h3>
        <div class="install">
          <div class="cmd"><code>pipx install driftwatch</code></div>
          <button type="button" class="copy">Copy install command</button>
        </div>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <div><strong>driftwatch</strong><p>A command line tool that reports where a live database and its migration files differ.</p></div>
    <div><strong>Licence</strong><p>MIT, open source</p></div>
    <div><strong>Database</strong><p>PostgreSQL</p></div>
  </div>
</footer>
<p class="sr" role="status" id="status"></p>

<script>
const command = "pipx install driftwatch";
const label = "Copy install command";
const status = document.getElementById("status");

function copyByHand() {
  const t = document.createElement("textarea");
  t.value = command;
  t.setAttribute("readonly", "");
  t.style.cssText = "position:fixed;top:0;opacity:0";
  document.body.append(t);
  t.select();
  let ok = false;
  try { ok = document.execCommand("copy"); } catch (e) {}
  t.remove();
  return ok;
}

document.querySelectorAll(".copy").forEach(button => {
  let timer;
  button.addEventListener("click", async () => {
    let ok = true;
    try { await navigator.clipboard.writeText(command); }
    catch (e) { ok = copyByHand(); button.focus({ preventScroll: true }); }
    button.textContent = ok ? "Copied" : "Select it and copy";
    status.textContent = ok ? "Copied: " + command : "Copying failed. Select the command and copy it.";
    if (!ok) {
      const near = button.parentElement.querySelector("code") || document.querySelector(".cmd code");
      getSelection().selectAllChildren(near);
    }
    clearTimeout(timer);
    timer = setTimeout(() => { button.textContent = label; status.textContent = ""; }, 2400);
  });
});

const onScroll = () => document.body.classList.toggle("past", scrollY > 24);
addEventListener("scroll", onScroll, { passive: true });
onScroll();
requestAnimationFrame(() => requestAnimationFrame(() => document.documentElement.style.background = ""));

const diff = document.getElementById("diff");
if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  diff.classList.add("wait");
  const seen = new IntersectionObserver(entries => {
    if (!entries[0].isIntersecting) return;
    seen.disconnect();
    setTimeout(() => diff.classList.remove("wait"), 400);
  }, { threshold: .6 });
  seen.observe(diff);
}
</script>
</body>
</html>
```
