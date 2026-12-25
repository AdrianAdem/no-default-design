<div align="center">

<img src="docs/hero.png" alt="no default design: a generic gradient landing page, crossed out in red" width="100%"/>

<br>

### Four directions before any code. Then the page is measured and reviewed.

<br>

<a href="#install"><img src="https://img.shields.io/badge/Agent%20skill-Claude%20Code-E2321B?logo=anthropic&logoColor=white&style=for-the-badge" alt="Agent skill: Claude Code"/></a> <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-1F8A55?style=for-the-badge" alt="License: MIT"/></a> <a href="#what-it-does"><img src="https://img.shields.io/badge/Includes-Edge%20check%20%2B%202%20reviewers-B86500?style=for-the-badge" alt="Includes: Edge check + 2 reviewers"/></a> <a href="https://github.com/AdrianAdem/no-default-design"><img src="https://img.shields.io/badge/Source-GitHub-3D63DD?logo=github&logoColor=white&style=for-the-badge" alt="Source: GitHub"/></a>

<br>

<a href="#sites-built-with-its-predecessor">Sites</a> &nbsp; · &nbsp; <a href="#install">Get started</a> &nbsp; · &nbsp; <a href="#license">License</a>

<br><br>

</div>

For people who have Claude build real websites: you pick one of four directions
before any code exists, and the finished page is measured and then judged from
screenshots alone.

<br>

## Sites built with its predecessor

<table>
<tr>
<td width="50%" valign="top"><a href="https://latentwebdesign.com/demos/wye-main/"><img src="docs/sites/wye-main.jpg" alt="Home page of Wye &amp; Main Plumbing"/></a><br><a href="https://latentwebdesign.com/demos/wye-main/"><b>Wye &amp; Main Plumbing</b></a>, drain and sewer cleaning (demo)</td>
<td width="50%" valign="top"><a href="https://pagesteward.latentdev.de"><img src="docs/sites/pagesteward.jpg" alt="Home page of PageSteward"/></a><br><a href="https://pagesteward.latentdev.de"><b>PageSteward</b></a>, a Confluence app for stale pages</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://seatwarden.latentdev.de"><img src="docs/sites/seatwarden.jpg" alt="Home page of SeatWarden"/></a><br><a href="https://seatwarden.latentdev.de"><b>SeatWarden</b></a>, a Jira app for unused seats</td>
<td width="50%" valign="top"><a href="https://latentwebdesign.com/demos/quarter-section/"><img src="docs/sites/quarter-section.jpg" alt="Home page of Quarter Section"/></a><br><a href="https://latentwebdesign.com/demos/quarter-section/"><b>Quarter Section</b></a>, heating and air (demo)</td>
</tr>
</table>

Click a picture to open the live page. SeatWarden and PageSteward are the
maintainer's own products. Wye &amp; Main and Quarter Section are invented
businesses on demo sites by [Latent](https://latentwebdesign.com/industries),
the maintainer's studio. All four were built with the private predecessor of
this skill, over several rounds with the maintainer's feedback, not in one pass.

A one-pass test of the skill on two briefs did **not** show clearly more
distinctive pages: see [examples/](examples/README.md).

<br>

## What it does

- **Four directions before code.** Each one is grounded in concrete things from
  your subject and has its own page build. You choose.
- **A token plan.** Colours, type, one radius, motion, layout and one signature
  element are written down before the build.
- **Measured floors.** The `floor-auditor` agent checks
  [measurable minimums](no-default-design/skills/no-default-design/rules/floors.md)
  on the rendered page at 1440px and 390px.
- **A reviewer without your context.** The `design-juror` agent gets screenshots,
  never code.
- **An iPhone edge check.** A script tests that the strips behind the Safari
  clock and toolbar get the right colour.
- **A list of default looks** to avoid unless your brief asks for them.

How this differs from Anthropic's `frontend-design` skill:
[docs/comparison.md](docs/comparison.md).

<br>

## Install

    claude plugin install no-default-design --marketplace AdrianAdem/no-default-design

That needs Claude Code 2.1.275 or later. On older versions:

    claude plugin marketplace add AdrianAdem/no-default-design
    claude plugin install no-default-design@no-default-design

To update later: `claude plugin update no-default-design@no-default-design`.

**Codex and Cursor:**

    npx skills@latest add AdrianAdem/no-default-design -g -a codex -a cursor

This copies the skill to `~/.agents/skills/`. The two review agents are part of
the Claude Code plugin only, and nobody has run the skill in Codex or Cursor yet.

**By hand:**

    git clone https://github.com/AdrianAdem/no-default-design.git
    mkdir -p ~/.claude/skills ~/.claude/agents
    cp -r no-default-design/no-default-design/skills/no-default-design ~/.claude/skills/
    cp no-default-design/no-default-design/agents/*.md ~/.claude/agents/

**Without a skill mechanism:** run
`python3 scripts/build_system_prompt.py -o system-prompt.md` in the skill folder
and use that file as the system prompt.

For the review steps you also need Python 3.9 or newer with Playwright
(`pip install playwright && python -m playwright install chromium`), or a
Playwright MCP server.

<br>

## Use

Ask for a page or a screen as you normally would:

    Design a homepage for my bike repair shop in Leeds.

The skill fills in the subject, proposes a sitemap and four directions, and waits
for your pick. For a review, ask: `Why does this page look generic?`

It writes its working files (`SUBJECT.md`, `TOKENS.md`, `DECISIONS.md`,
`FEEDBACK.md`, `audit/`) into your project, so your choices and criticism survive
updates.

<br>

## Limits

- **Proof is thin.** See [examples/](examples/README.md): two pairs, one run
  each, never with the direction pick. The review steps led to a revision once, on
  a third screen since removed, where a plain second attempt gained about as much.
- **Triggering is untested.** The description is written not to fire on small
  fixes, backend work or charts; nobody has measured that.
- **It is large.** The entry file is about 1,000 words, all rule files together
  about 32,000, read as the steps need them. That costs tokens.
- **It waits for you.** Four directions and a pick do not suit unattended runs.
- **It is opinionated.** Much of it is one maintainer's judgement on small business
  websites; [rules/sources.md](no-default-design/skills/no-default-design/rules/sources.md)
  says which rules have a source. Legal notes are about Germany and are not legal
  advice.
- **Run only in Claude Code.** For other agents only the file install is tested.
- **Chromium only.** Nothing here replaces a look in Safari on a real iPhone.

<br>

## Layout

    .claude-plugin/marketplace.json      marketplace Claude Code installs from
    no-default-design/
      .claude-plugin/plugin.json         manifest and version
      agents/                            floor-auditor, design-juror
      skills/no-default-design/
        SKILL.md                         the short core
        rules/                           one file per topic
        styles/                          one file per style, with a template
        industries/                      one file per industry, with a template
        scripts/                         edge check, screenshots, flattener
    examples/                            with/without runs, raw output
    tools/check_repo.py                  structure check, also run in CI

<br>

## Contributing

A new style or industry is one new file. See [CONTRIBUTING.md](CONTRIBUTING.md).

<br>

## License

MIT, see [LICENSE](LICENSE). Some text is adapted from Apache-2.0 works, see
[NOTICE.md](NOTICE.md).
