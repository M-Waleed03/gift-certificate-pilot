import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

SQUARESPACE_ACCESS_TOKEN = os.environ.get("SQUARESPACE_ACCESS_TOKEN")
RESEND_API_KEY = os.environ.get("RESEND_API_KEY")
RESEND_FROM_EMAIL = os.environ.get("RESEND_FROM_EMAIL")
RESEND_TEMPLATE_ID = os.environ.get("RESEND_TEMPLATE_ID")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "Gift Certificate Pilot is running"
    })


@app.route("/webhook/squarespace", methods=["POST"])
def squarespace_webhook():

    data = request.get_json(silent=True) or {}

    print("Received Squarespace webhook:")
    print(data)

    return jsonify({
        "success": True,
        "message": "Squarespace webhook received"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
