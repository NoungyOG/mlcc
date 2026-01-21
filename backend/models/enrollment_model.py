from datetime import datetime
from extensions.db import get_db

def enroll_user(user_id: str, course_id: str):
    db = get_db()
    doc = {
        "userId": user_id,
        "courseId": course_id,
        "createdAt": datetime.utcnow()
    }
    # กันซ้ำ
    db.enrollments.update_one(
        {"userId": user_id, "courseId": course_id},
        {"$setOnInsert": doc},
        upsert=True
    )
    return True

def is_enrolled(user_id: str, course_id: str) -> bool:
    db = get_db()
    return db.enrollments.find_one({"userId": user_id, "courseId": course_id}) is not None

def list_my_courses(user_id: str):
    db = get_db()
    enrolls = list(db.enrollments.find({"userId": user_id}))
    course_ids = [e["courseId"] for e in enrolls]
    if not course_ids:
        return []
    return list(db.courses.find({"_id": {"$in": [__import__("bson").ObjectId(cid) for cid in course_ids]}}))
