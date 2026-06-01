"""Order draft state and SQLite persistence."""

from typing import Any

from backend.extensions import db
from backend.models import Order

ORDER_FIELDS = ("name", "phone", "order_items", "order_type", "note")


def empty_draft() -> dict[str, Any]:
    return {field: None for field in ORDER_FIELDS}


def merge_draft(current: dict | None, extracted: dict | None) -> dict[str, Any]:
    merged = empty_draft()
    for source in (current, extracted):
        if not source:
            continue
        for key in ORDER_FIELDS:
            value = source.get(key)
            if value and str(value).strip():
                merged[key] = str(value).strip()
    return merged


def draft_is_complete(draft: dict) -> bool:
    required = ("name", "phone", "order_items", "order_type")
    return all(draft.get(field) for field in required)


def save_order(draft: dict) -> Order:
    order = Order(
        name=draft["name"],
        phone=draft["phone"],
        order_items=draft["order_items"],
        order_type=draft["order_type"],
        note=draft.get("note"),
        status="confirmed",
    )
    db.session.add(order)
    db.session.commit()
    return order
