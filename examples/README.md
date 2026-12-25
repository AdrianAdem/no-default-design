# With and without the skill

Three fictional briefs, each built twice with the same model (Claude Sonnet 5.6)
and the same prompt. The "with" run got one extra paragraph that told it to read
the skill first. One run per arm, no retries, nothing picked or edited by hand.

**Short version: in this test the skill did not clearly make pages more
distinctive.** It did better on the iPhone edge rule and avoided two layout bugs.
On one brief the plain run had the better page, and the run with the skill made a
content mistake on another.

## 1. Bike repair workshop

![Without and with the skill, desktop first screen](pairs/1-bike-workshop.png)

**No visible gain.** Both runs arrived at nearly the same idea: blue and amber,
condensed type, a 9 to 6 bar with the drop-off window marked. The plain run has
the sharper headline and uses the wide screen better. The run with the skill
leaves the right half of its first screen empty and lists the four services
twice. The plain run has a CSS bug that removes the header's vertical padding,
and on a phone its "9am" and "10am" labels collide.

## 2. Command line tool

![Without and with the skill, desktop first screen](pairs/2-cli-tool.png)

**Mixed.** The plain run has the stronger headline and the more specific picture:
drifted rows pushed out of line. The run with the skill is calmer and cleaner.
The plain run has a CSS specificity bug that removes the padding between its
sections, so headings touch the rules above them. Both picked the same display
font.

## 3. Allotment watering app

![Without and with the skill, phone screen](pairs/3-allotment-app.png)

**Slight gain, one mistake.** The run with the skill draws the jobs as plant
labels, which belongs to this subject, and everything fits on one screen. In the
plain run the "next turn" block is cut off by the button bar. But the run with the
skill splits the greenhouse into two jobs and says "3 places need water"; the
brief has two places. The plain run's large yellow answer is arguably easier to
read in bright sun.

### The same screen, one revision each

Both first screens were then revised once. The run with the skill got the juror's
verdict and the floor audit ([review](3-allotment-app/with-skill-revised/review-given.md)).
The run without got a screenshot and the sentence that the client does not like it.

![Both app screens after one revision](pairs/3-allotment-app-revised.png)

**Both got much better, and about equally.** Both turned the list into a plan of
the plot. The plain revision is arguably easier to read: yellow means water it.
So on this brief the gain came from looking again, not from the skill.

## The skill's own iPhone edge check

`scripts/edge_check.py` from the skill, run on all six pages. It tests a rule the
skill states, so it favours the skill by design. Neither arm ran it while building.

| Brief | Without | With |
|---|---|---|
| Bike workshop | fail | pass |
| Command line tool | fail | pass |
| Allotment app | fail | fail |

## What this does not show

- **The main mechanisms of the skill were not used in the first runs.** They could not write
  files or start other agents. Nobody picked a direction, and there was no scripted
  floor audit, no screenshot-only juror and no revision round. This compares the
  written rules in a single pass, nothing more.
- One run per arm. Another run could come out differently.
- No photos and no web search, which the skill normally relies on.
- Both arms saw the one-line description of an earlier version of this skill in
  their list of available skills. Neither called it, and the plain runs read no
  files at all.
- The judgements above come from the session that prepared this release. They are
  not blind and not from a user.

## One run from the installed plugin, with the review steps

After a clean install from a clone, the command line brief was built once more,
then checked by the two shipped agents. Nothing was fixed afterwards, so this
shows what the review steps find, not what they improve.

![Page built from the installed plugin](installed-run/desktop.png)

- [Floor audit](installed-run/floor-audit.md): most floors pass, six kinds of
  failure, among them a hero taller than the phone screen and misaligned rows.
- [Juror](installed-run/juror.md): "needs work". It found no link to the source
  code and a code block cut off on the phone.
- [iPhone edge check](installed-run/edge-check.txt): pass.

Both agents found real problems in a page the skill had just built.

## Files

| Path | Content |
|---|---|
| `briefs/` | the three briefs |
| `prompt.md` | the exact prompt, including the extra paragraph |
| `<brief>/<arm>/output.md` | the raw final report of the run |
| `<brief>/<arm>/page.html` | the HTML block from that report, unchanged |
| `3-allotment-app/*-revised/` | the one revision of each app screen |
| `<brief>/<arm>/*.png` | screenshots at 1440×900 and 390×844, first screen and full page |
| `render.py` | how the screenshots were made |

The runs were sub-agents of a Claude Code session (read-only agent type), not
separate `claude -p` calls.
