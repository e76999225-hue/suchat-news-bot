
import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

MAX_TOKEN = os.environ["MAX_BOT_TOKEN"]
API_URL = "https://platform-api2.max.ru"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}

    if data.get("update_type") != "message_created":
        return jsonify({"ok": True})

    message = data.get("message", {})
    sender = message.get("sender", {})

    # Не копируем сообщения самого бота
    if sender.get("is_bot"):
        return jsonify({"ok": True})

    chat_id = message.get("recipient", {}).get("chat_id")
    body = message.get("body", {})
    text = body.get("text", "")

    if not chat_id or not text:
        return jsonify({"ok": True})

    response = requests.post(
        f"{API_URL}/messages",
        params={"chat_id": chat_id},
        headers={"Authorization": MAX_TOKEN},
        json={"text": "📁 Архив:\n" + text},
        timeout=15
    )

    response.raise_for_status()
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
