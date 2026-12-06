"Hello World!"
"""Lumiqor website, served with Flask.

Run locally:   python app.py            -> http://127.0.0.1:5000
On Azure:      gunicorn --bind=0.0.0.0 --timeout 600 app:app
"""
import os

from flask import Flask, redirect, render_template, url_for

# static_url_path="" serves static/img/x.webp at /img/x.webp
# and static/brand/x.png at /brand/x.png.
app = Flask(__name__, static_folder="static", static_url_path="")

LONG_CACHE = {"image/webp", "image/png", "image/x-icon", "image/vnd.microsoft.icon"}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/favicon.ico")
def favicon():
    # Browsers ask for /favicon.ico even when the page names a PNG icon.
    return redirect(url_for("static", filename="brand/favicon-32.png"), code=301)


@app.errorhandler(404)
def not_found(_error):
    # Any unknown page goes back to the one-page site instead of a bare error.
    return redirect(url_for("home"))


@app.after_request
def add_headers(response):
    # Images never change between deploys, so let browsers keep them for a week.
    if response.mimetype in LONG_CACHE:
        response.headers["Cache-Control"] = "public, max-age=604800"
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    return response


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
