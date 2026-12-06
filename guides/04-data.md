# 4. Data modeling and databases

Model information before implementing persistent workflows. An entity is a thing you track; an attribute describes it; a relationship connects entities. A primary key identifies a row, a foreign key references another, and a constraint prevents invalid states.

Example: one user owns many invoices. Each invoice has one owner. A many-to-many relationship (users and organizations) usually needs a membership table.

| Field | Type / rule |
|---|---|
| invoice.id | UUID primary key |
| owner_id | required foreign key to user |
| client_name | nonempty text |
| amount_minor | positive integer in currency minor units |
| currency | supported currency code |
| due_date | date, not timestamp |
| paid_at | nullable timestamp |

Store payment facts; derive overdue status using an explicit business timezone and current date. For money use exact decimal or integer minor units with currency-specific handling, not floating-point arithmetic. Decide deletion, retention, uniqueness, indexes, transactions and concurrency behavior. Prefer constraints to UI-only checks. Avoid duplicating derived data without a consistency strategy.

## Database choices

PostgreSQL (managed through Supabase, Neon or another provider) fits relational data and reporting. SQLite is often sufficient for a local or small single-server app. Firestore is a document database useful for certain realtime/mobile access patterns, but requires deliberate query-oriented modeling and security rules. Static sites may need no database. Choose by access patterns, transaction needs, deployment and operational skills rather than popularity.

ORMs such as Prisma, Drizzle and Django ORM map application structures to database operations. They do not automatically enforce business authorization. Keep privileged database clients on the server. Parameterize raw SQL. Generate types from the schema when supported.

## Access and lifecycle

For Supabase exposed schemas, enable RLS and define least-privilege policies for each operation. UPDATE needs appropriate visibility and checks on the resulting row; INSERT needs a check on new rows. Table grants also matter. Privileged roles can bypass RLS; never expose service-role or secret keys. Test as actual ordinary users, not only an administrator. Firestore uses Security Rules, not SQL RLS.

Track schema changes as reviewed migrations. Test on isolated development data; never reset production. Separate production credentials, use synthetic fixtures, back up data and rehearse restores according to recovery objectives. Plan backward-compatible migrations where releases overlap.

Read [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security), [Firestore security](https://firebase.google.com/docs/firestore/security/get-started), [SQLBolt](https://sqlbolt.com/).

