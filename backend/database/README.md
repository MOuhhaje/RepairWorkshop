# Database boundary

No default Laravel migrations. The approved MPD is the authority. Infrastructure DDL and migration ordering require the applicable SEC/TR/OP decisions before execution. No SQLite database or fixtures.

## FT-DDL-01 — Pending review
[Inactive technical migration proposals](proposals/infrastructure/README.md). No default migrations, no automatic discovery, no execution or jobs activation. Explicit approval required for promotion and disposable MySQL testing. Business MPD unchanged.

## FT-DDL-01 — Approved for isolated test execution (10 December 2026)
The five reviewed proposals are now active Laravel migration files in database/migrations. The proposal copies are retained as historical evidence. No automatic migration in bootstrap, entrypoint or permanent CI. Only the unique GitHub-hosted disposable repairflow_test database in the FT acceptance workflow is authorized for execution, including rollback/reapply and technical fixtures. Jobs profile remains off by default. No MPD, Identity, business DDL or deployment authorization.
