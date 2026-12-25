# Design decisions: <project>

Deliberate breaks from the measurable floors, and any pattern used from the
banned-defaults list. One line each, written in the same commit as the break.

Without this file a later session sees a failing audit line, reads it as a
regression, and reverts a decision that was made on purpose.

Format:

    - <floor or pattern> | <what was done instead> | <reason, tied to the
      subject or named as a client mandate> | <date>

Example:

    - Accent economy (max 3 per viewport) | accent appears 5x in the booking
      grid | the studio's tile color is the grid, removing it removes the
      signature element | 2026-08-24
    - Banned: cream background + serif display | used as specified | client
      mandate, fixed in the brief | 2026-08-24

Two reason types count: a subject-specific justification, or an explicit client
mandate from the brief. Anything else is not a reason, it is a default that
slipped through.

Structural breaks (no complete hero, fewer pages than the content calls for,
and the rest of the list in `rules/site-structure.md` section 6) are not
floor breaks. They need the user's approval in chat, quoted word for word:

    - STRUCTURAL | <item> | <what is done instead> | user, <YYYY-MM-DD>:
      "<their words>"

Never write such a line without their quotation from the chat.
