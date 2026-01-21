import os
from flask import Blueprint, request, jsonify, current_app, send_from_directory
from werkzeug.utils import secure_filename
from datetime import datetime
from routes.auth_routes import instructor_required, auth_required

upload_bp = Blueprint("upload", __name__)

def _save_file(file, subdir: str):
    root = current_app.config["UPLOAD_FOLDER"]
    folder = os.path.join(root, subdir)
    os.makedirs(folder, exist_ok=True)

    filename = secure_filename(file.filename)
    stamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    final = f"{stamp}-{filename}"
    path = os.path.join(folder, final)
    file.save(path)

    # url ที่ frontend เอาไปใช้ได้
    return f"/uploads/{subdir}/{final}"

@upload_bp.route("/upload/video", methods=["POST"])
@instructor_required
def upload_video():
    f = request.files.get("file")
    if not f:
        return jsonify({"detail": "No file"}), 400
    url = _save_file(f, "videos")
    return jsonify({"url": url}), 200

@upload_bp.route("/upload/thumb", methods=["POST"])
@instructor_required
def upload_thumb():
    f = request.files.get("file")
    if not f:
        return jsonify({"detail": "No file"}), 400
    url = _save_file(f, "thumbs")
    return jsonify({"url": url}), 200

# serve uploads
@upload_bp.route("/uploads/<path:subdir>/<path:filename>", methods=["GET"])
def serve_upload(subdir, filename):
    root = current_app.config["UPLOAD_FOLDER"]
    folder = os.path.join(root, subdir)
    return send_from_directory(folder, filename)
