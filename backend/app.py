from flask import Flask
from flask_cors import CORS
from config import Config
from extensions.jwt import init_jwt

from routes.auth import auth_bp
from routes.users import users_bp
from routes.courses_routes import courses_bp  # ✅ เพิ่มบรรทัดนี้

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ✅ CORS: ให้ /api/* ผ่าน preflight OPTIONS ได้
    CORS(
        app,
        resources={r"/api/*": {"origins": ["http://localhost:3000", "http://127.0.0.1:3000"]}},
        supports_credentials=True,
        allow_headers=["Content-Type", "Authorization"],
        methods=["GET", "POST", "PATCH", "PUT", "DELETE", "OPTIONS"]
    )

    init_jwt(app)

    # ✅ Register routes
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(users_bp, url_prefix="/api/users")

    # ✅ สำคัญ: courses_routes.py ใช้ path "/courses/..."
    # ดังนั้น prefix ต้องเป็น "/api" เพื่อให้กลายเป็น "/api/courses/..."
    app.register_blueprint(courses_bp, url_prefix="/api")

    return app

app = create_app()

if __name__ == "__main__":
    # ✅ ระบุ host/port ให้ชัวร์ (แก้เคสเรียกไม่เจอ)
    app.run(host="0.0.0.0", port=5000, debug=True)
