from flask import Flask, render_template, jsonify, request
from services.exchange import get_live_rates
from services.chatbot import build_bot_reply

app = Flask(__name__)


@app.route("/")
def home():
    rates_payload = get_live_rates(force=False)
    return render_template("index.html", rates_payload=rates_payload)


@app.route("/api/rates")
def api_rates():
    force = request.args.get("force", "0") == "1"
    return jsonify(get_live_rates(force=force))


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()
    rates_payload = get_live_rates(force=False)

    if not message:
        return jsonify({
            "reply": "Bạn hãy nhập câu hỏi nhé. Ví dụ: 'Tỷ giá JPY hôm nay thế nào?' hoặc 'Tôi chuẩn bị đi du học Nhật cần lập kế hoạch tài chính ra sao?'"
        })

    return jsonify({
        "reply": build_bot_reply(message, rates_payload)
    })


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
