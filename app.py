"""Application Flask minimaliste servant de support au lab CI/CD sécurisé."""

import os

from flask import Flask, jsonify


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["APP_VERSION"] = os.getenv("APP_VERSION", "dev")

    @app.get("/")
    def index():
        return jsonify(
            {
                "service": "ci-cd-security-lab",
                "version": app.config["APP_VERSION"],
            }
        )

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    return app


app = create_app()
