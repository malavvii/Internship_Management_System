# Internship Management System — Python / Flask Build (~40% Complete)

Same project, rebuilt with **Python (Flask) + MySQL + HTML + CSS +
Bootstrap 5 only** — no custom JavaScript anywhere. The only JS on the
page is Bootstrap's own bundled JS (loaded from its CDN), which drives
the navbar toggler, dropdown menu, and the responsive sidebar via
Bootstrap's built-in **Offcanvas** component (`offcanvas-lg`) — all
controlled with plain `data-bs-*` HTML attributes, not a hand-written
script.

This is the same **~40%-complete** slice as the Java version: per the
Software Project Plan's Work Breakdown Structure (8 development
modules), this build finishes the first 3 — **Login & Authentication**,
**Student Management**, and **Company Management** — matching Weeks 6–7
of the 12-week schedule, right after the Design phase (Weeks 1–5).

## What's functional

| Module | Status |
|---|---|
| Admin Login | ✅ Working (MySQL-backed) |
| Student Login | ✅ Working (MySQL-backed) |
| Company Login | ✅ Working (MySQL-backed) |
| Student Registration | ✅ Working (duplicate-email check) |
| Company Registration | ✅ Working (duplicate-email check) |
| Logout | ✅ Working (session cleared) |
| Admin / Student / Company Dashboards | ✅ Frontend complete (Chart.js, dummy data) |
| Profile page | ✅ Frontend complete, shows live session data |
| Landing / About / Contact | ✅ Frontend complete |
| Faculty Mentor Login | ⏳ Next phase (with Mentor Allocation module) |
| Internships, Applications, Mentor Allocation, Progress, Reports, Settings | ⏳ Next phase |

Every sidebar/navbar link in this build points to a page that actually
exists. Buttons for not-yet-built features (e.g. "Post New Internship")
are shown disabled with a "Coming Soon" label.

## Project structure

```
internship_management_system/
├── app.py                 # Flask app: all routes
├── db.py                  # MySQL connection (mysql-connector-python)
├── auth.py                # @login_required / @role_required decorators
├── password_util.py       # hash/verify — swap in bcrypt later, 2-line change
├── dao_admin.py            # Parameterized queries for the admin table
├── dao_student.py          # Parameterized queries for the student table
├── dao_company.py          # Parameterized queries for the company table
├── database.sql            # Full 6-table schema + seed data
├── requirements.txt
├── static/css/style.css    # Blue & white Bootstrap theme
└── templates/
    ├── _head.html, _public_navbar.html, _footer.html   # shared partials
    ├── _sidebar.html        # Bootstrap Offcanvas sidebar (role-aware)
    ├── _topbar.html
    ├── _base_public.html    # layout for landing/about/contact
    ├── _base_dashboard.html # layout for logged-in pages
    ├── index.html, about.html, contact.html
    ├── login.html, student_register.html, company_register.html
    ├── admin_dashboard.html, student_dashboard.html, company_dashboard.html
    ├── profile.html
    ├── logout_confirm.html
    └── error.html
```

## 1. Create the database

```bash
mysql -u root -p < database.sql
```
This creates `internship_management` with all 6 tables and seed rows.
Only `admin`, `student`, and `company` are used by the code so far —
`internship`, `application`, and `mentor` are already there for the
next phase.

## 2. Configure the DB connection

Open `db.py` and edit `DB_CONFIG` (`user`, `password`, and `host`/`port`
if needed) to match your local MySQL instance.

## 3. Install dependencies and run

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Visit **http://127.0.0.1:5000/**

## Test accounts (seeded by database.sql)

| Role | Email | Password |
|---|---|---|
| Admin | admin@ims.com | admin123 |
| Student | arjun@student.com | student123 |
| Company | hr@technova.com | company123 |

## Security notes

- Every SQL query uses `%s` placeholders via `mysql-connector-python`
  (parameterized queries) — no string-concatenated SQL anywhere.
- Sessions are Flask's signed-cookie sessions; `app.secret_key` in
  `app.py` should be replaced with a long random value before any real
  deployment.
- `@login_required` / `@role_required` in `auth.py` guard every
  protected route, mirroring `includes/auth-check.jsp` from the Java
  build.
- Sessions expire after 30 minutes of inactivity
  (`PERMANENT_SESSION_LIFETIME`).

## Upgrading passwords to bcrypt later

`password_util.py` currently stores/compares plain text, but every DAO
module already calls only `hash_password()` and `verify_password()` —
so switching to bcrypt is a few-line change in that one file (see the
comment at the top of it). No route or DAO code needs to change.

## Next phase

Weeks 8–10 add Internship Management, Internship Application, Mentor
Allocation, and Progress Tracking / Reports on top of this foundation,
using the same `dao_*.py` + route + template pattern already
established here (e.g. `dao_internship.py`, `dao_application.py`,
`dao_mentor.py`).
