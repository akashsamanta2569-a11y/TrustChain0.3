# app.py
from flask import Flask, render_template, request, redirect, url_for, session
from flask import send_from_directory
from werkzeug.middleware.proxy_fix import ProxyFix
import base64
import hashlib
import io
import qrcode
import os
import time
from database import get_connection, init_db, placeholder

app = Flask(__name__)
is_vercel = os.environ.get("VERCEL") == "1"
app.secret_key = os.environ.get("SECRET_KEY") or (
    os.urandom(32) if is_vercel else "local-development-secret"
)
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

_database_initialized = False


@app.before_request
def ensure_database():
    global _database_initialized
    required_settings = {
        "login": ("SECRET_KEY", "ADMIN_PASSWORD"),
        "issue": ("SECRET_KEY", "DATABASE_URL"),
        "dashboard": ("SECRET_KEY", "DATABASE_URL"),
        "verify": ("DATABASE_URL",),
    }.get(request.endpoint, ())
    missing_settings = [name for name in required_settings if not os.environ.get(name)]
    if missing_settings:
        return (
            "Configure these Vercel environment variables to use this feature: "
            + ", ".join(missing_settings),
            503,
        )
    if request.endpoint in {"issue", "dashboard", "verify"} and not _database_initialized:
        init_db()
        _database_initialized = True

# ------------------------------
# NEW BLOCKCHAIN LOGIC
# ------------------------------
def get_previous_hash():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT certificate_hash FROM certificates ORDER BY id DESC LIMIT 1")
        result = cursor.fetchone()
    finally:
        conn.close()
    if result:
        return result[0]
    else:
        return "GENESIS_BLOCK"

def generate_block_hash(student, course, issuer, previous_hash, current_time):
    data = student + course + issuer + previous_hash + current_time
    return hashlib.sha256(data.encode()).hexdigest()

def generate_qr(cert_hash):
    verify_url = url_for("verify", hash=cert_hash, _external=True)
    qr = qrcode.make(verify_url)
    image = io.BytesIO()
    qr.save(image, format="PNG")
    encoded = base64.b64encode(image.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"

# ------------------------------
# ROUTES
# ------------------------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/css/<path:filename>")
def public_css(filename):
    return send_from_directory(os.path.join(app.root_path, "public", "css"), filename)

@app.route("/js/<path:filename>")
def public_js(filename):
    return send_from_directory(os.path.join(app.root_path, "public", "js"), filename)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    password = request.form.get("password")
    if password == os.environ.get("ADMIN_PASSWORD", "admin123"):
        session["logged_in"] = True
        return redirect(url_for("issue"))
    else:
        return redirect(url_for("login"))

@app.route("/issue", methods=["GET", "POST"])
def issue():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    if request.method == "POST":
        student = request.form["student"]
        course = request.form["course"]
        issuer = request.form["issuer"]
        
        # BLOCKCHAIN CREATION
        current_time = str(time.time())
        previous_hash = get_previous_hash()
        cert_hash = generate_block_hash(student, course, issuer, previous_hash, current_time)
        qr_data_uri = generate_qr(cert_hash)

        conn = get_connection()
        try:
            cursor = conn.cursor()
            marker = placeholder()
            cursor.execute(f"""
            INSERT INTO certificates(student_name, course_name, issuer, certificate_hash, previous_hash, timestamp)
            VALUES({marker},{marker},{marker},{marker},{marker},{marker})
            """, (student, course, issuer, cert_hash, previous_hash, time.ctime()))
            conn.commit()
        finally:
            conn.close()

        # Update the result array to match the new database columns
        return render_template("verify.html", result=[0, student, course, issuer, cert_hash], newly_issued=True, qr_data_uri=qr_data_uri)

    return render_template("issue.html")

@app.route("/dashboard")
def dashboard():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM certificates ORDER BY id DESC")
        data = cursor.fetchall()
    finally:
        conn.close()
    return render_template("dashboard.html", certificates=data)

@app.route("/verify", methods=["GET", "POST"])
def verify():
    result = None
    hash_value = request.args.get("hash") or (request.form.get("hash") if request.method == "POST" else None)

    if hash_value:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                f"SELECT * FROM certificates WHERE certificate_hash={placeholder()}",
                (hash_value,),
            )
            result = cursor.fetchone()
        finally:
            conn.close()

    return render_template("verify.html", result=result, hash_value=hash_value)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)