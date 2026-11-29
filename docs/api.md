# FiveOps support-desk API

All JSON. Times are ISO 8601 in UTC. Errors are `{"error": "..."}` with a matching HTTP status.

## Authentication

Staff sign in with an **individual** account (no shared logins, evaluation target 04). There is no public self-registration: an admin creates accounts.

| Method | Path | Who | Notes |
|---|---|---|---|
| GET | `/login` | anyone | Sign-in page for the web dashboard |
| POST | `/auth/login` | anyone | Body `{"username", "password"}`. Sets an HTTP-only session cookie and returns `{"user", "token"}` |
| POST | `/auth/logout` | anyone | Ends the session |
| GET | `/auth/me` | signed in | The current user |

API clients can skip cookies and send `Authorization: Bearer <token>` with the token from `/auth/login`. Tokens are signed with `SECRET_KEY` and expire after 8 hours. Passwords are stored only as Werkzeug scrypt/PBKDF2 hashes.

Roles:

- **agent**: work customers, tickets and comments.
- **admin**: everything an agent can do, plus manage accounts, delete tickets and read the audit log.

Anonymous calls to a protected endpoint get `401`; a signed-in user without the role gets `403`.

## Public operational endpoints (no login)

Kept public so the Docker/Ansible health checks, the Jenkins/Ansible smoke test and Prometheus keep working.

| Method | Path | Notes |
|---|---|---|
| GET | `/health` | `200 {"status":"ok"}` or `503` if the database is down |
| GET | `/version` | `{"version": APP_VERSION}` |
| GET | `/metrics` | Prometheus metrics (not in test mode) |

## Customers (agent or admin)

| Method | Path | Notes |
|---|---|---|
| GET | `/customers` | List |
| POST | `/customers` | `{"name", "email"}`; `409` on duplicate email |

## Tickets (agent or admin)

| Method | Path | Notes |
|---|---|---|
| GET | `/tickets` | Filters: `status`, `priority`, `customer_id`, `assignee=me\|none\|<user id>`, `q` (search subject and description) |
| POST | `/tickets` | `{"customer_id", "subject", "description"?, "priority"?, "assignee_id"?}` |
| GET | `/tickets/<id>` | One ticket with its comments |
| PATCH | `/tickets/<id>` | Any of `status`, `priority`, `assignee_id` (null unassigns), `subject`, `description` |
| DELETE | `/tickets/<id>` | **admin only**; `204` |
| GET | `/tickets/<id>/comments` | List comments |
| POST | `/tickets/<id>/comments` | `{"body"}` |
| GET | `/stats` | Counts by status and priority, plus open tickets assigned to me |

`status` is `open`, `in_progress` or `closed`. `priority` is `low`, `medium` (default), `high` or `urgent`.

## Users and audit (admin)

| Method | Path | Notes |
|---|---|---|
| GET | `/users` | List accounts (any signed-in user, for the assignee picker) |
| POST | `/users` | **admin**: `{"username", "password" (8+), "role": "agent"\|"admin"}` |
| PATCH | `/users/<id>` | **admin**: any of `role`, `active`, `password`. Deactivating ends that user's access at once |
| GET | `/audit?limit=100` | **admin**: newest first; logins, failed logins, account changes, customer/ticket changes and comments |

The audit log never stores passwords or emails.

## Configuration

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | SQLAlchemy URL (SQLite for demos, PostgreSQL in Compose/TEST/PROD) |
| `SECRET_KEY` | Signs session cookies and API tokens. If unset, a random key is generated at start-up (sessions reset on restart) and a warning is logged |
| `FIVEOPS_ADMIN_USERNAME`, `FIVEOPS_ADMIN_PASSWORD` | Seed the first admin on start-up if that username does not exist yet. Never commit real values |
| `SESSION_COOKIE_SECURE` | Set `true` when served over HTTPS |
| `APP_VERSION` | Reported by `/version` |

Create more accounts from the command line (password is prompted):

```bash
python -m flask --app 'app:create_app()' create-user aissatou --role agent
```

## Database changes

`create_app()` still uses `db.create_all()` for new tables (`app_user`, `comment`, `audit_event`). Because `create_all()` never alters an existing table, start-up also adds the new `ticket` columns (`description`, `priority`, `assignee_id`, `updated_at`) in place if they are missing, so an existing TEST/PROD PostgreSQL volume upgrades without data loss. A real service should move to Alembic migrations.
