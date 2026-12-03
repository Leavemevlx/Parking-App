import os


class Config:
    # TODO: Read DATABASE_URL from the environment.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///parkcloud.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # TODO: Disable unnecessary SQLAlchemy modification tracking.


class TestConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    TESTING = True
