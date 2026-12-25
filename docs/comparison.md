# Compared with `frontend-design`

Anthropic's skill, as read on 25 December 2026:
<https://github.com/anthropics/skills/tree/main/skills/frontend-design>. It may
have changed since. This is a comparison of what the two files ask for, not of
which produces better pages. That has not been measured.

| | `frontend-design` | No Default Design |
|---|---|---|
| Before code | one short design plan, reviewed against the brief | four directions, the user picks one |
| Site structure | not covered | sitemap, navigation and page types |
| After code | the model critiques its own work, with screenshots if it can | floors measured on the rendered page, then a reviewer that sees only screenshots |
| Size | one file, about 1,500 words | about 1,000 words up front, about 32,000 in all |
| Writing in the interface | a full section | a short principle |

Both ground the design in the subject, ask for one memorable element and name
default looks to avoid. Parts of this skill started from wording in
`frontend-design`, see [NOTICE.md](../NOTICE.md).

**Use `frontend-design`** if you want a light nudge that costs little context and
runs unattended. **Use this one** if you are building a site someone will pay
for and want to choose a direction and have the result checked.
