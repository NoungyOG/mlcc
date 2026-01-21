from flask import Blueprint, request, jsonify
import bcrypt
import jwt
from datetime import datetime, timedelta
from functools import wraps

from models.user_model import find_user_by_email, create_user
from config import JWT_SECRET, JWT_EXPIRE_MINUTES

auth_bp = Blueprint("auth", __name__)

# ----------------------------
# Helpers
# ----------------------------
def _decode_bearer_token():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None, (jsonify({"detail": "Missing token"}), 401)

    token = auth.split(" ", 1)[1].strip()
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return payload, None
    except jwt.ExpiredSignatureError:
        return None, (jsonify({"detail": "Token expired"}), 401)
    except Exception:
        return None, (jsonify({"detail": "Invalid token"}), 401)

def auth_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        payload, err = _decode_bearer_token()
        if err:
            return err
        request.user = payload
        return fn(*args, **kwargs)
    return wrapper

def role_required(allowed_roles):
    def deco(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            payload, err = _decode_bearer_token()
            if err:
                return err

            role = payload.get("role", "user")
            if role not in allowed_roles:
                return jsonify({"detail": "Forbidden"}), 403

            request.user = payload
            return fn(*args, **kwargs)
        return wrapper
    return deco

instructor_required = role_required(["instructor", "admin"])
admin_required = role_required(["admin"])


# ----------------------------
# Routes
# ----------------------------
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    # ✅ role (default user)
    role = data.get("role", "user")  # user | instructor | admin

    if not name or not email or not password:
        return jsonify({"detail": "กรุณากรอกข้อมูลให้ครบ"}), 400

    if find_user_by_email(email):
        return jsonify({"detail": "อีเมลนี้ถูกใช้แล้ว"}), 409

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    # ✅ บันทึก role ลง DB
    create_user(name, email, hashed, role=role)

    return jsonify({"message": "สมัครสมาชิกสำเร็จ"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"detail": "กรุณากรอกอีเมลและรหัสผ่าน"}), 400

    user = find_user_by_email(email)
    if not user:
        return jsonify({"detail": "อีเมลหรือรหัสผ่านไม่ถูกต้อง"}), 401

    hashed = user.get("password") or user.get("hashed_password")
    if not hashed:
        return jsonify({"detail": "ข้อมูลผู้ใช้ไม่สมบูรณ์ (ไม่มีรหัสผ่าน)"}), 500

    if isinstance(hashed, str):
        hashed = hashed.encode()

    if not bcrypt.checkpw(password.encode(), hashed):
        return jsonify({"detail": "อีเมลหรือรหัสผ่านไม่ถูกต้อง"}), 401

    role = user.get("role", "user")

    payload = {
        "sub": str(user.get("_id") or user.get("id") or ""),
        "email": user.get("email"),
        "name": user.get("name"),
        "role": role,  # ✅ ใส่ role ลง JWT
        "exp": datetime.utcnow() + timedelta(minutes=JWT_EXPIRE_MINUTES),
        "iat": datetime.utcnow(),
    }

    token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")

    return jsonify({
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": payload["sub"],
            "name": user.get("name"),
            "email": user.get("email"),
            "role": role,  # ✅ ส่ง role กลับ
        }
    }), 200


@auth_bp.route("/me", methods=["GET"])
@auth_required
def me():
    u = getattr(request, "user", {}) or {}
    return jsonify({
        "id": u.get("sub"),
        "name": u.get("name"),
        "email": u.get("email"),
        "role": u.get("role", "user"),  # ✅ ส่ง role ด้วย
    }), 200


# (optional) ทดสอบว่า instructor เข้าได้จริง
@auth_bp.route("/instructor/summary", methods=["GET"])
@instructor_required
def instructor_summary():
    u = getattr(request, "user", {}) or {}
    return jsonify({
        "message": "Hello instructor!",
        "me": {
            "id": u.get("sub"),
            "name": u.get("name"),
            "email": u.get("email"),
            "role": u.get("role"),
        }
    }), 200
