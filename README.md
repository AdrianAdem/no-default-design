# No Default Design

A design skill for Claude Code that keeps the first plausible design from
shipping: you pick one of four directions before any code exists, and the
finished page is measured in a headless browser and then judged by a reviewer
that sees only screenshots.

Three fictional briefs, each built once without and once with the skill:

![Bike repair workshop, without and with the skill](examples/pairs/1-bike-workshop.png)
![Command line tool, without and with the skill](examples/pairs/2-cli-tool.png)
![Allotment watering app, both after one revision](examples/pairs/3-allotment-app-revised.png)

**Read this before you install:** in that single-pass test the pages with the
skill were not clearly more distinctive. On one brief the plain page was better.
The app screens are shown after one revision each, and both improved about as
much. No test ran the direction pick. The full, unflattering reading is in
[examples/](examples/README.md).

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

## Install

    claude plugin install no-default-design --marketplace AdrianAdem/no-default-design

That needs Claude Code 2.1.275 or later. On older versions:

    claude plugin marketplace add AdrianAdem/no-default-design
    claude plugin install no-default-design@no-default-design

To update later: `claude plugin update no-default-design@no-default-design`.

For the review steps you also need Python 3.9 or newer with Playwright
(`pip install playwright && python -m playwright install chromium`), or a
Playwright MCP server.

## Use

Ask for a page or a screen as you normally would:

    Design a homepage for my bike repair shop in Leeds.

The skill fills in the subject, proposes a sitemap and four directions, and waits
for your pick. For a review, ask: `Why does this page look generic?`

It writes its working files (`SUBJECT.md`, `TOKENS.md`, `DECISIONS.md`,
`FEEDBACK.md`, `audit/`) into your project, so your choices and criticism survive
updates.

## Limits

- **Proof is thin.** See [examples/](examples/README.md): three pairs, one run
  each, never with the direction pick. The review steps led to a revision once, on
  the app screen, where a plain second attempt gained about as much.
- **Triggering is untested.** The description is written not to fire on small
  fixes, backend work or charts; nobody has measured that.
- **It is large.** The entry file is about 1,000 words, all rule files together
  about 32,000, read as the steps need them. That costs tokens.
- **It waits for you.** Four directions and a pick do not suit unattended runs.
- **It is opinionated.** Much of it is one maintainer's judgement on small business
  websites; [rules/sources.md](no-default-design/skills/no-default-design/rules/sources.md)
  says which rules have a source. Legal notes are about Germany and are not legal
  advice.
- **Claude Code only so far.** Other agents are untested.
- **Chromium only.** Nothing here replaces a look in Safari on a real iPhone.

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

For a platform without skills,
`python scripts/build_system_prompt.py -o system-prompt.md` (run in the skill
folder) puts everything into one file.

## Contributing

A new style or industry is one new file. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT, see [LICENSE](LICENSE). Some text is adapted from Apache-2.0 works, see
[NOTICE.md](NOTICE.md).
