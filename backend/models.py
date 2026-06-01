from datetime import datetime

from backend.extensions import db


def local_now() -> datetime:
    """Timezone-aware local time for the machine running the app."""
    return datetime.now().astimezone()


class Order(db.Model):
    """Confirmed or pending restaurant order from the chat agent."""

    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(50), nullable=False)
    order_items = db.Column(db.Text, nullable=False)
    order_type = db.Column(db.String(50), nullable=False)
    note = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(50), nullable=False, default="new")
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=local_now)
