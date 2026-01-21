from datetime import datetime
from extensions.db import get_db

def find_user_by_email(email: str):
    db = get_db()
    return db.users.find_one({"email": email})

def create_user(name: str, email: str, hashed_password, role: str = "user"):
    db = get_db()
    return db.users.insert_one({
        "name": name,
        "email": email,
        "password": hashed_password,  # เก็บเป็น bytes ได้
        "role": role,                 # ✅ เพิ่ม role
        "createdAt": datetime.utcnow()
    })
