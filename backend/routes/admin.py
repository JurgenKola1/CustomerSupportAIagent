from flask import Blueprint, redirect, render_template, url_for

from backend.extensions import db
from backend.models import Order

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/leads")
def leads_redirect():
    return redirect(url_for("admin.orders_list"))


@bp.route("/orders")
def orders_list():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template("admin/orders.html", orders=orders)


@bp.route("/orders/<int:order_id>/delete", methods=["POST"])
def delete_order(order_id: int):
    order = db.session.get(Order, order_id)
    if order is None:
        return redirect(url_for("admin.orders_list"))
    db.session.delete(order)
    db.session.commit()
    return redirect(url_for("admin.orders_list"))


@bp.route("/orders/clear", methods=["POST"])
def clear_all_orders():
    Order.query.delete()
    db.session.commit()
    return redirect(url_for("admin.orders_list"))
