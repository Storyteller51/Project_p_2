from flask import Flask, render_template
from config import Config
from app.extensions import db, migrate

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from app.routes import bp as products_bp
    app.register_blueprint(products_bp)

    @app.errorhandler(404)
    def not_found(error):
        return render_template("404.html"), 404

    return app