"""OPD SUTRA — AI-Powered Patient Flow Management Web Application."""

import os
from flask import Flask, render_template
from flask_login import LoginManager
from flask_socketio import SocketIO
from config import Config
from models import User, db
from routes.admin import admin_bp
from routes.auth import auth_bp
from routes.display import display_bp
from routes.doctor import doctor_bp
from routes.patient import patient_bp
from routes.reception import reception_bp
from services.queue_service import ensure_default_clinic_records, get_queue_snapshot


def create_app(test_config: dict | None = None) -> tuple[Flask, SocketIO]:
    app = Flask(__name__)
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")
    app.extensions["socketio"] = socketio

    app.register_blueprint(auth_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(reception_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(display_bp)

    @app.route("/")
    def home():
        snapshot = get_queue_snapshot(include_patient_details=False)
        needs_setup = User.query.count() == 0
        return render_template("home.html", snapshot=snapshot, needs_setup=needs_setup)

    with app.app_context():
        db.create_all()
        ensure_default_clinic_records()
        # Optional CLI/env initial admin bootstrap when OPD_ADMIN_INITIAL_PASSWORD is set
        initial_pw = app.config.get("ADMIN_INITIAL_PASSWORD", "")
        if initial_pw and User.query.count() == 0:
            admin = User(username="admin", full_name="Clinic Administrator", role="admin")
            admin.set_password(initial_pw)
            db.session.add(admin)
            db.session.commit()

    return app, socketio


app, socketio = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    socketio.run(app, host="0.0.0.0", port=port, debug=debug, allow_unsafe_werkzeug=True)
