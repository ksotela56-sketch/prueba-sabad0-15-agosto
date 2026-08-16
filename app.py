from flask import Flask

from app.controllers.transacciones_controller import transacciones_bp


def crear_app():
    app = Flask(
        __name__,
        template_folder="app/views",
        static_folder="app/static",
    )
    app.secret_key = "dev-secret-key-finanzas-personales"
    app.register_blueprint(transacciones_bp)
    return app


app = crear_app()

if __name__ == "__main__":
    app.run(debug=True)
