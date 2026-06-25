# app.py
from flask import Flask
from config import DevConfig
from extensions import db, migrate, login_manager, csrf
from models import User  # needed for the login user_loader

# Blueprints
from blueprints.public.routes import bp as public_bp
from blueprints.admin.routes import bp as admin_bp

# Custom CLI (create-admin, backup)
from cli import register as register_cli


def create_app():
    app = Flask(__name__)
    app.config.from_object(DevConfig)

    # --- Extensions ---
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    # --- Login manager setup ---
    @login_manager.user_loader
    def load_user(user_id):
        # Flask-Login needs this to load the current user from the session
        if user_id is not None:
            return User.query.get(int(user_id))
        return None

    login_manager.login_view = "admin.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "error"

    # --- Blueprints ---
    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp)

    # --- Template helpers ---
    @app.context_processor
    def inject_flags():
        # lets templates check if an admin is logged in
        from flask_login import current_user
        return {
            "is_admin": current_user.is_authenticated if current_user else False
        }

    # --- Custom CLI commands ---
    register_cli(app)

    return app


# For `flask run` and direct `python app.py`
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)