from datetime import datetime
from extensions.db import get_db
from bson import ObjectId
from bson.errors import InvalidId


def _to_object_id(value: str):
    """แปลง string -> ObjectId แบบปลอดภัย (ถ้าไม่ใช่ ObjectId จะคืน None)"""
    try:
        return ObjectId(value)
    except (InvalidId, TypeError):
        return None


def create_course(course: dict):
    db = get_db()
    course["createdAt"] = datetime.utcnow()
    course["updatedAt"] = datetime.utcnow()
    course.setdefault("published", False)
    return db.courses.insert_one(course)


def update_course(course_id: str, patch: dict):
    db = get_db()
    oid = _to_object_id(course_id)
    if not oid:
        return None  # ✅ กันพัง

    patch["updatedAt"] = datetime.utcnow()
    return db.courses.update_one({"_id": oid}, {"$set": patch})


def find_course_by_id(course_id: str):
    db = get_db()
    oid = _to_object_id(course_id)
    if not oid:
        return None  # ✅ กันพัง

    return db.courses.find_one({"_id": oid})


def list_courses_by_instructor(instructor_id: str):
    db = get_db()
    return list(db.courses.find({"instructorId": instructor_id}).sort("createdAt", -1))


def list_published_courses():
    db = get_db()
    return list(db.courses.find({"published": True}).sort("createdAt", -1))


def add_lesson(course_id: str, lesson: dict):
    db = get_db()
    oid = _to_object_id(course_id)
    if not oid:
        return None  # ✅ กันพัง

    lesson.setdefault("id", str(ObjectId()))
    lesson.setdefault("createdAt", datetime.utcnow())
    return db.courses.update_one(
        {"_id": oid},
        {"$push": {"curriculum": lesson}, "$set": {"updatedAt": datetime.utcnow()}}
    )


def update_lesson(course_id: str, lesson_id: str, patch: dict):
    db = get_db()
    oid = _to_object_id(course_id)
    if not oid:
        return None  # ✅ กันพัง

    patch["updatedAt"] = datetime.utcnow()
    return db.courses.update_one(
        {"_id": oid, "curriculum.id": lesson_id},
        {"$set": {f"curriculum.$.{k}": v for k, v in patch.items()}}
    )


def delete_lesson(course_id: str, lesson_id: str):
    db = get_db()
    oid = _to_object_id(course_id)
    if not oid:
        return None  # ✅ กันพัง

    return db.courses.update_one(
        {"_id": oid},
        {"$pull": {"curriculum": {"id": lesson_id}}, "$set": {"updatedAt": datetime.utcnow()}}
    )
