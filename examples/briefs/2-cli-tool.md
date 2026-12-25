Landing page for "driftwatch" (fictional), an open-source command line tool that compares
the schema of a live database with the migration files in a repository and reports
what differs. Install: `pipx install driftwatch`. Run: `driftwatch check --db $DATABASE_URL`.
It exits non-zero on drift, so it works as a CI step. PostgreSQL only for now. MIT licence.
It never writes to the database. It has no users to quote yet and no numbers to show.
Visitors: backend developers who were just bitten by a hand-edited production table.
The one thing they should do: copy the install command.
