# Contributing

The easiest useful change is one new file. You do not need to ask first.

## Add a style or an industry

1. Copy `_TEMPLATE.md` in `no-default-design/skills/no-default-design/styles/`
   or `industries/` to a new file with a short lowercase name.
2. Fill every section. Keep the headings. Styles stay under 60 lines, industries
   under 80.
3. Run the check: `python3 tools/check_repo.py`.
4. Raise `version` in `no-default-design/.claude-plugin/plugin.json` and add a
   line in `CHANGELOG.md`.
5. Open a pull request.

No core file needs to change. The skill reads the folder.

## Report a generic result

The most useful report is a page the skill should have done better: the brief,
a screenshot and what made it look like a default. Use the issue template.

## Change a rule

Say what you saw on a built page that the rule fixes, or link a source. Add or
update the row in `rules/sources.md`. Taste is welcome, labelled as taste.

## What not to add

- Screenshots, fonts, images or text you may not redistribute. Link instead.
- Client names, client data or anything private.
- Results, numbers or quotes that nobody measured or said.

## Checks

    python3 tools/check_repo.py
    cd no-default-design/skills/no-default-design/scripts && python3 -m unittest test_edge_check
    claude plugin validate --strict no-default-design
    claude plugin validate --strict .

The tests need Playwright and Chromium. Set `CHROME` to use another browser binary.

By contributing you agree that your change is released under the MIT licence.
