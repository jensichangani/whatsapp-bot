from flask import Flask, request, jsonify
import mysql.connector
from datetime import datetime

app = Flask(__name__)

DB_CONFIG = {
    'host': '192.168.1.101',
    'user': 'usr_aastha_pms_demo',
    'password': 'teWg2su9qbCxCgX',
    'database': 'db_aastha_pms_demo',
    'port': 3306,
    'charset': 'utf8mb4',
    'use_unicode': True
}

OWNER_CHAT_NAME = "VedikIn Dev"  # your own WhatsApp chat name

def db_connect():
    return mysql.connector.connect(**DB_CONFIG)

@app.route("/send-owner-message", methods=["POST"])
def send_owner_message():
    data = request.json

    message = data.get("message")

    if not message:
        return jsonify({"error": "message is required"}), 400

    try:
        db = db_connect()
        cursor = db.cursor()

        cursor.execute("""
            INSERT INTO tbl_whatsapp_send_queue 
            (recipient_name, message, is_sent, schedule_time)
            VALUES (%s, %s, 0, NOW())
        """, (OWNER_CHAT_NAME, message))

        db.commit()
        cursor.close()
        db.close()

        return jsonify({"status": "queued", "sent_to": OWNER_CHAT_NAME})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
