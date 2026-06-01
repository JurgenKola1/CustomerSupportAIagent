from flask import Blueprint, jsonify, request

from backend.extensions import db
from backend.models import Order

bp = Blueprint("api", __name__)


@bp.route("/orders", methods=["POST"])
def create_order():
    """Manual order entry (optional; chat flow saves orders automatically)."""
    data = request.get_json(silent=True) or {}

    name = (data.get("name") or "").strip()
    phone = (data.get("phone") or "").strip()
    order_items = (data.get("order") or data.get("order_items") or "").strip()
    order_type = (data.get("type") or data.get("order_type") or "").strip()
    note = (data.get("note") or "").strip() or None

    missing = [f for f, v in [
        ("name", name), ("phone", phone), ("order", order_items), ("type", order_type)
    ] if not v]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

    order = Order(
        name=name,
        phone=phone,
        order_items=order_items,
        order_type=order_type,
        note=note,
        status="new",
    )
    db.session.add(order)
    db.session.commit()

    return jsonify({"id": order.id, "message": "Order saved successfully."}), 201
