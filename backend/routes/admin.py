from flask import Blueprint, redirect, render_template, url_for

from backend.extensions import db
from backend.models import Conversation, Message

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/conversations")
def conversations_list():
    conversations = Conversation.query.order_by(Conversation.updated_at.desc()).all()
    total_messages = sum(c.message_count for c in conversations)
    return render_template(
        "admin/conversations.html",
        conversations=conversations,
        total_messages=total_messages,
    )


@bp.route("/conversations/<int:conversation_id>")
def conversation_detail(conversation_id: int):
    conversation = db.session.get(Conversation, conversation_id)
    if conversation is None:
        return redirect(url_for("admin.conversations_list"))
    return render_template(
        "admin/conversation_detail.html",
        conversation=conversation,
    )


@bp.route("/conversations/<int:conversation_id>/delete", methods=["POST"])
def delete_conversation(conversation_id: int):
    conversation = db.session.get(Conversation, conversation_id)
    if conversation is None:
        return redirect(url_for("admin.conversations_list"))
    db.session.delete(conversation)
    db.session.commit()
    return redirect(url_for("admin.conversations_list"))


@bp.route("/conversations/clear", methods=["POST"])
def clear_all_conversations():
    Message.query.delete()
    Conversation.query.delete()
    db.session.commit()
    return redirect(url_for("admin.conversations_list"))
