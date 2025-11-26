from flask import Flask, render_template, request, redirect, url_for, abort
import json
import os

app = Flask(__name__)

CONTENT_FILE = "content.txt"
CONFIG_FILE = "config.json"


def load_password():
    if not os.path.exists(CONFIG_FILE):
        return None
    with open(CONFIG_FILE, "r") as f:
        data = json.load(f)
        return data.get("admin_password")


def load_content():
    if not os.path.exists(CONTENT_FILE):
        return ""
    with open(CONTENT_FILE, "r", encoding="utf-8") as f:
        return f.read()


def save_content(text):
    with open(CONTENT_FILE, "w", encoding="utf-8") as f:
        f.write(text)


@app.route("/")
def view_page():
    content = load_content()
    return render_template("view.html", content=content)


@app.route("/admin", methods=["GET", "POST"])
def admin_page():
    password = load_password()

    # Password check
    entered = request.args.get("p")
    if entered != password:
        return abort(403)

    if request.method == "POST":
        new_text = request.form.get("content", "")
        save_content(new_text)
        return redirect(url_for("admin_page", p=password))

    content = load_content()
    return render_template("admin.html", content=content)


@app.errorhandler(403)
def forbidden(e):
    return "<h2>403 Forbidden</h2><p>Invalid admin password.</p>", 403


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
