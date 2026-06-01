import os

from flask import Blueprint, jsonify, request

from backend.services.agent import chat_turn
from backend.services.orders import empty_draft, merge_draft, save_order

bp = Blueprint("chat", __name__)


@bp.route("/chat", methods=["POST"])
def chat():
    if not os.getenv("OPENAI_API_KEY"):
        return jsonify({"error": "OPENAI_API_KEY is missing. Add it to your .env file."}), 500
    if not os.getenv("PINECONE_API_KEY"):
        return jsonify({"error": "PINECONE_API_KEY is missing. Add it to your .env file."}), 500

    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Message is required."}), 400

    history = data.get("history") or []
    order_draft = merge_draft(data.get("order_draft"), None)
    already_saved = bool(data.get("order_saved"))

    try:
        turn = chat_turn(message, history, order_draft)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

    reply = turn["reply"]
    new_draft = turn["order_draft"]
    order_saved = False
    order_id = None

    if not already_saved and turn["user_confirmed"] and turn["order_complete"]:
        order = save_order(new_draft)
        order_saved = True
        order_id = order.id
        new_draft = empty_draft()
        reply = (
            f"{reply}\n\n"
            f"Your order is confirmed! Order #{order_id} — "
            f"we'll have it ready for {order.order_type.lower()}."
        )

    return jsonify({
        "reply": reply,
        "intent": turn["intent"],
        "order_draft": new_draft,
        "order_saved": order_saved,
        "order_id": order_id,
    })
