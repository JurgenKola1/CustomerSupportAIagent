from datetime import datetime

from backend.extensions import db


def local_now() -> datetime:
    """Timezone-aware local time for the machine running the app."""
    return datetime.now().astimezone()


class Conversation(db.Model):
    """A chat session between a visitor and the support agent."""

    __tablename__ = "conversations"

    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.String(64), nullable=False, unique=True, index=True)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=local_now)
    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=local_now,
        onupdate=local_now,
    )

    messages = db.relationship(
        "Message",
        back_populates="conversation",
        order_by="Message.created_at",
        cascade="all, delete-orphan",
    )

    @property
    def preview(self) -> str:
        first = next((m for m in self.messages if m.role == "user"), None)
        if first is None:
            return "(no messages)"
        text = first.content.strip()
        return text[:80] + "…" if len(text) > 80 else text

    @property
    def message_count(self) -> int:
        return len(self.messages)


class Message(db.Model):
    """One turn in a conversation (user or assistant)."""

    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    conversation_id = db.Column(
        db.Integer, db.ForeignKey("conversations.id"), nullable=False, index=True
    )
    role = db.Column(db.String(20), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=local_now)

    conversation = db.relationship("Conversation", back_populates="messages")
