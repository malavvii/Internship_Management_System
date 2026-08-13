"""
app.py — Internship Management System (Flask)

Progress build (~40% complete) per the Software Project Plan:
Login & Authentication Module + Student Management Module +
Company Management Module. Faculty Mentor login, Internship
posting/browsing, Applications, Mentor Allocation, Progress Tracking,
and Reports are scoped for the next development phase (see README.md).

Only Login, Registration, and Logout touch the database. Every other
page (dashboards, profile) is complete frontend with realistic sample
data, exactly as scoped.
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash

import dao_admin
import dao_student
import dao_company
from auth import login_required, role_required

app = Flask(__name__)

# Used to sign the session cookie. Change this to a long random value
# before deploying anywhere beyond your own machine.
app.secret_key = "dev-secret-key-change-me"


# =====================================================
# PUBLIC PAGES
# =====================================================

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


# =====================================================
# LOGIN  (fully functional — the only backend-driven module besides
# registration/logout, per the project scope)
# =====================================================

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = (request.form.get("email") or "").strip()
    password = request.form.get("password") or ""
    role = request.form.get("role") or ""

    if not email or not password or not role:
        return render_template("login.html", error="Please fill in all fields.")

    try:
        if role == "Admin":
            user = dao_admin.validate_login(email, password)
            if user:
                _start_session(user["admin_id"], user["name"], "Admin")
                return redirect(url_for("admin_dashboard"))

        elif role == "Student":
            user = dao_student.validate_login(email, password)
            if user:
                _start_session(user["student_id"], user["name"], "Student")
                return redirect(url_for("student_dashboard"))

        elif role == "Company":
            user = dao_company.validate_login(email, password)
            if user:
                _start_session(user["company_id"], user["company_name"], "Company")
                return redirect(url_for("company_dashboard"))

        else:
            return render_template("login.html", error="Invalid role selected.")

        # No matching user / wrong password for the chosen role.
        return render_template("login.html", error="Invalid Email or Password.")

    except RuntimeError as e:
        # Raised by db.get_connection() on a connection failure.
        return render_template("login.html", error=f"A database error occurred: {e}")


def _start_session(user_id, user_name, role):
    session.clear()
    session["user_id"] = user_id
    session["user_name"] = user_name
    session["role"] = role
    session.permanent = True  # honors PERMANENT_SESSION_LIFETIME below


app.config["PERMANENT_SESSION_LIFETIME"] = 30 * 60  # 30 minutes, mirrors the JSP build


# =====================================================
# REGISTRATION  (fully functional for Student and Company)
# =====================================================

@app.route("/register/student", methods=["GET", "POST"])
def student_register():
    if request.method == "GET":
        return render_template("student_register.html")

    name = (request.form.get("name") or "").strip()
    department = request.form.get("department") or ""
    email = (request.form.get("email") or "").strip()
    phone = request.form.get("phone") or ""
    academic_year = request.form.get("academicYear") or ""
    password = request.form.get("password") or ""

    if not name or not email or not password:
        return render_template(
            "student_register.html",
            error="Name, email and password are required.",
        )

    try:
        if dao_student.email_exists(email):
            return render_template(
                "student_register.html",
                error="An account with this email already exists.",
            )

        success = dao_student.register(name, department, email, phone, academic_year, password)

        if success:
            return render_template("login.html", success="Registration successful! You can now log in.")

        return render_template("student_register.html", error="Registration failed. Please try again.")

    except RuntimeError as e:
        return render_template("student_register.html", error=f"A database error occurred: {e}")


@app.route("/register/company", methods=["GET", "POST"])
def company_register():
    if request.method == "GET":
        return render_template("company_register.html")

    company_name = (request.form.get("companyName") or "").strip()
    location = request.form.get("location") or ""
    email = (request.form.get("email") or "").strip()
    contact_number = request.form.get("contactNumber") or ""
    password = request.form.get("password") or ""

    if not company_name or not email or not password:
        return render_template(
            "company_register.html",
            error="Company name, email and password are required.",
        )

    try:
        if dao_company.email_exists(email):
            return render_template(
                "company_register.html",
                error="An account with this email already exists.",
            )

        success = dao_company.register(company_name, location, email, contact_number, password)

        if success:
            return render_template("login.html", success="Registration successful! You can now log in.")

        return render_template("company_register.html", error="Registration failed. Please try again.")

    except RuntimeError as e:
        return render_template("company_register.html", error=f"A database error occurred: {e}")


# =====================================================
# LOGOUT
# =====================================================

@app.route("/logout-confirm")
@login_required
def logout_confirm():
    return render_template("logout_confirm.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# =====================================================
# DASHBOARDS  (frontend complete — dummy stats/data, no DB reads yet)
# =====================================================

@app.route("/admin/dashboard")
@role_required("Admin")
def admin_dashboard():
    return render_template("admin_dashboard.html", active="dashboard", page_title="Admin Dashboard")


@app.route("/student/dashboard")
@role_required("Student")
def student_dashboard():
    return render_template("student_dashboard.html", active="dashboard", page_title="Student Dashboard")


@app.route("/company/dashboard")
@role_required("Company")
def company_dashboard():
    return render_template("company_dashboard.html", active="dashboard", page_title="Company Dashboard")


# =====================================================
# PROFILE  (shared across all three roles)
# =====================================================

@app.route("/profile")
@login_required
def profile():
    return render_template("profile.html", active="profile", page_title="Profile")


# =====================================================
# ERROR HANDLERS
# =====================================================

@app.errorhandler(404)
def not_found(e):
    return render_template("error.html"), 404


@app.errorhandler(500)
def server_error(e):
    return render_template("error.html"), 500


if __name__ == "__main__":
    app.run(debug=True)
