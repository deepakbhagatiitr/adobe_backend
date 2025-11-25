from __future__ import annotations

import os
from typing import Tuple

from flask import Flask, jsonify, request

from suggestion_store import store


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/health")
    def health() -> Tuple[dict, int]:
        return {"status": "ok"}, 200

    @app.get("/api/suggestions")
    def list_suggestions():
        """
        returns either  all topics or a single topic when ?topic=<id> is provided.
        """
        topic = request.args.get("topic")
        if topic:
            suggestion = store.get(topic)
            if suggestion is None:
                return {
                    "error": "not_found",
                    "message": f"No suggestion found for topic '{topic}'."
                }, 404
            return jsonify(suggestion)

        return jsonify({"items": store.all()})

    return app


def run() -> None:
    app = create_app()
    debug = os.getenv("FLASK_DEBUG", "0") == "1"
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=debug)


if __name__ == "__main__":
    run()

