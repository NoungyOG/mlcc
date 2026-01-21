import os

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")
JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", "60"))

class Config:
    SECRET_KEY = "dev-secret"
    JWT_SECRET_KEY = "jwt-secret"
    MONGO_URI = "mongodb://localhost:27017/lernc"
