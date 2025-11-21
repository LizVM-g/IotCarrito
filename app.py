from flask import Flask, jsonify
from flask_cors import CORS
from database import Database
from controllers.iot_device_controller import iot_devices_bp

def create_app():
    # Configuramos Flask para buscar archivos estáticos en la carpeta 'static'
    # y servirlos en la raíz '/'
    app = Flask(__name__, static_folder='static', static_url_path='')

    # CORS habilitado
    CORS(
        app,
        resources={r"/api/*": {"origins": "*"}},
        methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    )

    # Inicializar pool de base de datos
    Database.init_pool()

    # Registrar Blueprint de la API
    app.register_blueprint(iot_devices_bp)

    # --- RUTA PARA LA PÁGINA WEB ---
    @app.route("/")
    def index():
        # Al entrar a la IP, muestra el index.html
        return app.send_static_file("index.html")

    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"}), 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)