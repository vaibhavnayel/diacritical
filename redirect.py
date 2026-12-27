"""Diacritical now lives inside ChitrapurGPT at https://chitrapurgpt.onrender.com/diacritical.

This service only forwards the old address there, keeping the path and query string.
It is being retired: Render will suspend it around 27 Jan 2027, after which the old address stops working.
Run with: gunicorn redirect:app  (REDIRECT_BASE overrides the target).
"""
import os

from flask import Flask, redirect, request

TARGET = os.environ.get("REDIRECT_BASE", "https://chitrapurgpt.onrender.com/diacritical").rstrip("/")
METHODS = ["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]

app = Flask(__name__, static_folder=None)  # no built-in /static route: forward those too


@app.route("/", defaults={"path": ""}, methods=METHODS)
@app.route("/<path:path>", methods=METHODS)
def forward(path):
    url = f"{TARGET}/{path}"
    if request.query_string:
        url += "?" + request.query_string.decode("latin-1")
    # Permanent (301/308) since 27 Dec 2026: the ChitrapurGPT address is Diacritical's permanent home, so
    # browsers and search engines should learn it. This forwarder is due to be switched off around 27 Jan 2027.
    return redirect(url, code=301 if request.method in ("GET", "HEAD") else 308)
