from flask import Flask, request, redirect, render_template_string, session, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.secret_key = "your-secret-key-change-this"  # Change this in production!

# ─── Mock User Database ───────────────────────────────────────────────────────
# Replace this with a real database (MySQL, PostgreSQL, SQLite etc.)
USERS = {
    "admin": generate_password_hash("admin123"),
    "john":  generate_password_hash("john@2024"),
}

# ─── Load HTML templates ──────────────────────────────────────────────────────
def load_template(filename):
    with open(filename, "r") as f:
        return f.read()

# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    if "user" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        # Validate credentials
        if username in USERS and check_password_hash(USERS[username], password):
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            # Redirect back with error flag
            return redirect(url_for("login") + "?error=1")

    # GET — serve login page
    try:
        html = load_template("login.html")
    except FileNotFoundError:
        html = "<h2>login.html not found. Place login.html in same folder.</h2>"
    return html


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8"/>
  <title>Dashboard</title>
  <style>
    body { font-family: 'Segoe UI', sans-serif; background: #f3f4f6;
           display: flex; align-items: center; justify-content: center; min-height: 100vh; }
    .card { background: #fff; border-radius: 16px; padding: 2.5rem 2rem;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1); text-align: center; max-width: 400px; width: 100%; }
    h2 { color: #4f46e5; margin-bottom: 0.5rem; }
    p  { color: #6b7280; font-size: 14px; margin-bottom: 1.5rem; }
    .badge { background: #ede9fe; color: #4f46e5; border-radius: 99px;
             padding: 4px 14px; font-size: 13px; font-weight: 600; }
    .btn { display: inline-block; margin-top: 1.5rem; padding: 10px 24px;
           background: #ef4444; color: #fff; border-radius: 9px; text-decoration: none;
           font-weight: 600; font-size: 14px; }
    .btn:hover { background: #dc2626; }
  </style>
</head>
<body>
  <div class="card">
    <h2>👋 Welcome!</h2>
    <p>You are logged in as</p>
    <span class="badge">{{ username }}</span>
    <br>
    <a class="btn" href="/logout">Logout</a>
  </div>
</body>
</html>
    """, username=username)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/forgot-password")
def forgot_password():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head><title>Forgot Password</title>
<style>
  body { font-family: 'Segoe UI', sans-serif; background: linear-gradient(135deg,#667eea,#764ba2);
         display:flex; align-items:center; justify-content:center; min-height:100vh; }
  .card { background:#fff; border-radius:16px; padding:2rem; max-width:380px; width:100%;
          box-shadow:0 20px 60px rgba(0,0,0,0.2); text-align:center; }
  h2 { color:#4f46e5; margin-bottom:0.5rem; }
  p  { color:#6b7280; font-size:13px; margin-bottom:1rem; }
  a  { color:#4f46e5; text-decoration:none; font-weight:600; }
</style>
</head>
<body>
  <div class="card">
    <h2>🔑 Forgot Password</h2>
    <p>Please contact your administrator to reset your password.</p>
    <a href="/login">← Back to Login</a>
  </div>
</body>
</html>
    """)


# ─── Run ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 45)
    print("  🔐 Login App Running")
    print("  URL : http://localhost:5000")
    print("  Test credentials:")
    print("    Username : admin   Password : admin123")
    print("    Username : john    Password : john@2024")
    print("=" * 45)
    app.run(debug=True, port=5000)
