from flask import Flask
from .routes.api import api_bp
from .config import Config
from .extensions import db
from .routes.pages import bp as pages_bp


def create_app(config_class=Config):
    app = Flask(__name__)

    # TODO: Load settings from app.config.
    app.config.from_object(config_class)
    # TODO: Initialize the shared database extension.
    db.init_app(app)
    # TODO: Import and register the pages blueprint.
    from . import models

    app.register_blueprint(api_bp)
    app.register_blueprint(pages_bp)
    return app
