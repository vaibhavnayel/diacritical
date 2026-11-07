"""Diacritical now lives inside ChitrapurGPT at https://chitrapurgpt.onrender.com/diacritical.

This service only forwards the old address there, keeping the path and query string.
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
    # 302/307 (temporary) rather than 301 so browsers don't cache it forever if the target ever moves.
    return redirect(url, code=302 if request.method in ("GET", "HEAD") else 307)
