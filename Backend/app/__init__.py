from flask import Flask


def create_app():
    app = Flask(__name__)

    from .db import db_session

    @app.teardown_appcontext
    def shutdown_session(exception=None):
        db_session.remove()

    from .routes.api import api
    app.register_blueprint(api)

    return app