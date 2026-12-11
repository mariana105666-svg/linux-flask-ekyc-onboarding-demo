"""eKYC Customer Onboarding backend starter. Forwards the captured image to the FaceOnLive service."""
import base64
import os
from pathlib import Path

import requests
from flask import Flask, jsonify, request, send_from_directory

USE_CASE = "ekyc-customer-onboarding"
SDK_URL = os.environ.get("FACE_SDK_URL", "http://127.0.0.1:8092")
FRONTEND = Path(__file__).parent / "frontend"

app = Flask(__name__)


def verify_image(image_bytes: bytes) -> dict:
    reference_path = os.environ.get("REFERENCE_IMAGE")
    if not reference_path:
        raise NotImplementedError("Set REFERENCE_IMAGE to a reference photo path.")
    reference = Path(reference_path).read_bytes()
    resp = requests.post(
        f"{SDK_URL}/api/v1/faces/compare",
        files={"image1": ("reference.jpg", reference, "image/jpeg"),
               "image2": ("probe.jpg", image_bytes, "image/jpeg")},
        timeout=30,
    )
    data = resp.json()
    # TODO: read the verdict from data["result"] and apply your threshold (see the Face Recognition API reference).
    return {"passed": bool(data.get("success")), "sdk": data}


@app.get("/")
def index():
    return send_from_directory(FRONTEND, "index.html")


@app.get("/<path:filename>")
def static_files(filename):
    return send_from_directory(FRONTEND, filename)


@app.post("/api/verify")
def verify():
    image = request.files.get("image")
    if image is None:
        return jsonify(error="image is required"), 400
    try:
        return jsonify(verify_image(image.read()))
    except NotImplementedError as exc:
        return jsonify(error=str(exc)), 501
    except ValueError as exc:
        return jsonify(error=str(exc)), 422
    except requests.RequestException as exc:
        return jsonify(error=f"SDK service unreachable: {exc}"), 503


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)
