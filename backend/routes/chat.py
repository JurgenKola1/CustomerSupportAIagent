import os

from flask import Blueprint, jsonify, request

from backend.services.agent import chat_turn
from backend.services.conversations import get_or_create_conversation, save_message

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

    session_id = (data.get("session_id") or "").strip()
    if not session_id:
        return jsonify({"error": "session_id is required."}), 400

    history = data.get("history") or []

    try:
        turn = chat_turn(message, history)
    except Exception as exc:
        err = str(exc)
        if "Invalid API key" in err or "401" in err:
            if "pinecone" in err.lower():
                return jsonify({
                    "error": "Pinecone API key is invalid. Check PINECONE_API_KEY in your .env file and restart the server."
                }), 500
            return jsonify({
                "error": "OpenAI API key is invalid. Check OPENAI_API_KEY in your .env file and restart the server."
            }), 500
        return jsonify({"error": err}), 500

    reply = turn["reply"]

    conversation = get_or_create_conversation(session_id)
    save_message(conversation, "user", message)
    save_message(conversation, "assistant", reply)

    return jsonify({
        "reply": reply,
        "conversation_id": conversation.id,
        "session_id": session_id,
    })
