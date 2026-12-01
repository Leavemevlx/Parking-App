from flask import Flask

from .extensions import db


def create_app():
    app = Flask(__name__)

    # TODO: Load settings from app.config.
    # TODO: Initialize the shared database extension.
    # TODO: Import and register the pages blueprint.

    return app