"""Conversation persistence in SQLite."""

from backend.extensions import db
from backend.models import Conversation, Message, local_now


def get_or_create_conversation(session_id: str) -> Conversation:
    conversation = Conversation.query.filter_by(session_id=session_id).first()
    if conversation is None:
        conversation = Conversation(session_id=session_id)
        db.session.add(conversation)
        db.session.commit()
    return conversation


def save_message(conversation: Conversation, role: str, content: str) -> Message:
    message = Message(conversation_id=conversation.id, role=role, content=content)
    conversation.updated_at = local_now()
    db.session.add(message)
    db.session.commit()
    return message
