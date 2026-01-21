from flask import Blueprint, request, jsonify
from extensions.db import get_db
from routes.auth_routes import admin_required
from bson import ObjectId

admin_bp = Blueprint("admin", __name__)

def _user_to_json(u):
    return {
        "id": str(u["_id"]),
        "name": u.get("name"),
        "email": u.get("email"),
        "role": u.get("role", "user"),
        "createdAt": u.get("createdAt"),
    }

@admin_bp.route("/admin/users", methods=["GET"])
@admin_required
def admin_list_users():
    db = get_db()
    users = list(db.users.find({}).sort("_id", -1))
    return jsonify([_user_to_json(u) for u in users]), 200

@admin_bp.route("/admin/users/<user_id>/role", methods=["PATCH"])
@admin_required
def admin_set_role(user_id):
    db = get_db()
    data = request.get_json() or {}
    role = data.get("role")
    if role not in ["user","instructor","admin"]:
        return jsonify({"detail": "invalid role"}), 400

    db.users.update_one({"_id": ObjectId(user_id)}, {"$set": {"role": role}})
    u = db.users.find_one({"_id": ObjectId(user_id)})
    return jsonify(_user_to_json(u)), 200

@admin_bp.route("/admin/courses", methods=["GET"])
@admin_required
def admin_list_courses():
    db = get_db()
    items = list(db.courses.find({}).sort("createdAt", -1))
    # ส่งแบบง่าย
    out = []
    for c in items:
        out.append({
            "id": str(c["_id"]),
            "title": c.get("title"),
            "price": c.get("price", 0),
            "published": bool(c.get("published", False)),
            "instructorId": c.get("instructorId"),
            "updatedAt": c.get("updatedAt"),
        })
    return jsonify(out), 200

@admin_bp.route("/admin/courses/<course_id>/publish", methods=["PATCH"])
@admin_required
def admin_publish_course(course_id):
    db = get_db()
    data = request.get_json() or {}
    published = bool(data.get("published", True))
    db.courses.update_one({"_id": ObjectId(course_id)}, {"$set": {"published": published}})
    return jsonify({"ok": True}), 200
