# """API routes can be added when the data model supports them."""

from flask import Blueprint, jsonify

# creates the group. The first argument is its name. __name__ tells Flask where the file lives. url_prefix adds /api to the front of every route in this file.
api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.get("/health")
def health():
    return jsonify(status="ok")
