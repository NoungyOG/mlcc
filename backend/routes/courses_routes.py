from flask import Blueprint, request, jsonify
from bson import ObjectId
from routes.auth import auth_required, instructor_required, admin_required
from models.course_model import (
    create_course, update_course, find_course_by_id,
    list_courses_by_instructor, list_published_courses,
    add_lesson, update_lesson, delete_lesson
)
from models.enrollment_model import enroll_user, is_enrolled, list_my_courses

courses_bp = Blueprint("courses", __name__)

def _course_to_json(c):
    return {
        "id": str(c["_id"]),
        "title": c.get("title"),
        "subtitle": c.get("subtitle"),
        "price": c.get("price", 0),
        "level": c.get("level", "Beginner"),
        "duration": c.get("duration", 0),
        "lessons": c.get("lessons", 0),
        "image": c.get("image"),
        "previewYoutubeId": c.get("previewYoutubeId"),
        "previewVideoUrl": c.get("previewVideoUrl"),
        "published": bool(c.get("published", False)),
        "instructorId": c.get("instructorId"),
        "curriculum": c.get("curriculum", []),
        "createdAt": c.get("createdAt"),
        "updatedAt": c.get("updatedAt"),
    }

# ---------- Public ----------
@courses_bp.route("/courses", methods=["GET"])
def public_courses():
    items = list_published_courses()
    return jsonify([_course_to_json(c) for c in items]), 200

@courses_bp.route("/courses/<course_id>", methods=["GET"])
def public_course_detail(course_id):
    c = find_course_by_id(course_id)
    if not c:
        return jsonify({"detail": "Not found"}), 404
    if not c.get("published"):
        return jsonify({"detail": "Not found"}), 404
    return jsonify(_course_to_json(c)), 200

# ---------- Instructor ----------
@courses_bp.route("/instructor/courses", methods=["GET"])
@instructor_required
def instructor_list_courses():
    u = request.user
    items = list_courses_by_instructor(u["sub"])
    return jsonify([_course_to_json(c) for c in items]), 200

@courses_bp.route("/instructor/courses", methods=["POST"])
@instructor_required
def instructor_create_course():
    u = request.user
    data = request.get_json() or {}

    course = {
        "instructorId": u["sub"],
        "title": data.get("title"),
        "subtitle": data.get("subtitle", ""),
        "price": int(data.get("price", 0)),
        "level": data.get("level", "Beginner"),
        "duration": int(data.get("duration", 0)),
        "image": data.get("image", ""),
        "previewYoutubeId": data.get("previewYoutubeId", ""),
        "previewVideoUrl": data.get("previewVideoUrl", ""),
        "published": False,
        "curriculum": []
    }

    if not course["title"]:
        return jsonify({"detail": "title is required"}), 400

    r = create_course(course)
    c = find_course_by_id(str(r.inserted_id))
    return jsonify(_course_to_json(c)), 201

@courses_bp.route("/instructor/courses/<course_id>", methods=["PATCH"])
@instructor_required
def instructor_update_course(course_id):
    u = request.user
    c = find_course_by_id(course_id)
    if not c:
        return jsonify({"detail": "Not found"}), 404
    if c.get("instructorId") != u["sub"] and u.get("role") != "admin":
        return jsonify({"detail": "Forbidden"}), 403

    patch = request.get_json() or {}
    allowed = ["title","subtitle","price","level","duration","image","previewYoutubeId","previewVideoUrl","published"]
    patch2 = {k: patch[k] for k in allowed if k in patch}
    update_course(course_id, patch2)

    c2 = find_course_by_id(course_id)
    return jsonify(_course_to_json(c2)), 200

# ---------- Curriculum / Lessons ----------
@courses_bp.route("/instructor/courses/<course_id>/lessons", methods=["POST"])
@instructor_required
def instructor_add_lesson(course_id):
    u = request.user
    c = find_course_by_id(course_id)
    if not c:
        return jsonify({"detail": "Not found"}), 404
    if c.get("instructorId") != u["sub"] and u.get("role") != "admin":
        return jsonify({"detail": "Forbidden"}), 403

    data = request.get_json() or {}
    lesson = {
        "title": data.get("title", "New lesson"),
        "time": data.get("time", "00:00"),
        "videoUrl": data.get("videoUrl", ""),
        "freePreview": bool(data.get("freePreview", False)),
    }
    add_lesson(course_id, lesson)
    return jsonify({"ok": True}), 201

@courses_bp.route("/instructor/courses/<course_id>/lessons/<lesson_id>", methods=["PATCH"])
@instructor_required
def instructor_update_lesson(course_id, lesson_id):
    u = request.user
    c = find_course_by_id(course_id)
    if not c:
        return jsonify({"detail": "Not found"}), 404
    if c.get("instructorId") != u["sub"] and u.get("role") != "admin":
        return jsonify({"detail": "Forbidden"}), 403

    patch = request.get_json() or {}
    allowed = ["title","time","videoUrl","freePreview"]
    patch2 = {k: patch[k] for k in allowed if k in patch}
    update_lesson(course_id, lesson_id, patch2)
    return jsonify({"ok": True}), 200

@courses_bp.route("/instructor/courses/<course_id>/lessons/<lesson_id>", methods=["DELETE"])
@instructor_required
def instructor_delete_lesson(course_id, lesson_id):
    u = request.user
    c = find_course_by_id(course_id)
    if not c:
        return jsonify({"detail": "Not found"}), 404
    if c.get("instructorId") != u["sub"] and u.get("role") != "admin":
        return jsonify({"detail": "Forbidden"}), 403

    delete_lesson(course_id, lesson_id)
    return jsonify({"ok": True}), 200

# ---------- My Courses / Purchase ----------
@courses_bp.route("/me/courses", methods=["GET"])
@auth_required
def my_courses():
    u = request.user
    items = list_my_courses(u["sub"])
    return jsonify([_course_to_json(c) for c in items]), 200

@courses_bp.route("/courses/<course_id>/buy", methods=["POST"])
@auth_required
def buy_course(course_id):
    u = request.user
    c = find_course_by_id(course_id)
    if not c or not c.get("published"):
        return jsonify({"detail": "Not found"}), 404

    # MVP: ซื้อสำเร็จทันที (ภายหลังค่อยต่อ payment gateway)
    enroll_user(u["sub"], course_id)
    return jsonify({"ok": True, "message": "purchased"}), 200

@courses_bp.route("/my-courses/<course_id>/access", methods=["GET"])
@auth_required
def check_access(course_id):
    u = request.user
    ok = is_enrolled(u["sub"], course_id)
    return jsonify({"allowed": ok}), 200
