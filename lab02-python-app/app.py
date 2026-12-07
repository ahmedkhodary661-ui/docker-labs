"""Small Flask app for lab02: one page, one health endpoint, one info endpoint."""

import os
import platform
import socket

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return (
        "<h1>lab02 app</h1>"
        "<p>Built with a multi-stage Dockerfile and running as a non-root user.</p>"
        "<p><a href='/healthz'>/healthz</a> · <a href='/info'>/info</a></p>"
    )


@app.get("/healthz")
def healthz():
    return jsonify(status="ok", host=socket.gethostname()), 200


@app.get("/info")
def info():
    return jsonify(
        env=os.environ.get("APP_ENV", "unset"),
        port=os.environ.get("PORT", "8000"),
        python=platform.python_version(),
        user=os.environ.get("USER", "unknown"),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
