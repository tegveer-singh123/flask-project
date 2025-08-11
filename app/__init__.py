from flask import Flask, jsonify
from .config import config_by_name
from .extensions import db, jwt
from .routes import employees_bp
from .auth import auth_bp

def create_app(env_name: str = "development"):
    app = Flask(__name__)
    app.config.from_object(config_by_name[env_name])

    db.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(employees_bp, url_prefix="/employees")

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"msg": "Not Found"}), 404

    with app.app_context():
        db.create_all()

    return app
