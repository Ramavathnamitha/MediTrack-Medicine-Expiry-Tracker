from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash
from database import (
    init_db, get_all_medicines, get_medicine,
    add_medicine, update_medicine, delete_medicine
)

app = Flask(__name__)
app.config["SECRET_KEY"] = "replace-this-with-a-random-secret-before-deployment"

init_db()


def medicine_status(expiry_date):
    expiry = date.fromisoformat(expiry_date)
    days_left = (expiry - date.today()).days
    if days_left < 0:
        return "Expired"
    if days_left <= 30:
        return "Expiring Soon"
    return "Safe"


def dashboard_stats(medicines):
    stats = {
        "total": len(medicines),
        "total_stock": sum(item["quantity"] for item in medicines),
        "expired": 0,
        "expiring": 0,
        "safe": 0,
        "low_stock": 0,
    }
    for item in medicines:
        status = medicine_status(item["expiry_date"])
        if status == "Expired":
            stats["expired"] += 1
        elif status == "Expiring Soon":
            stats["expiring"] += 1
        else:
            stats["safe"] += 1
        if item["quantity"] <= 10:
            stats["low_stock"] += 1
    return stats


def read_form():
    name = request.form.get("name", "").strip()
    batch = request.form.get("batch_number", "").strip()
    category = request.form.get("category", "").strip()
    supplier = request.form.get("supplier", "").strip()
    if not name or not batch or not category:
        raise ValueError("Medicine name, batch number and category are required.")

    try:
        quantity = int(request.form.get("quantity", ""))
        price = float(request.form.get("price", ""))
        expiry = date.fromisoformat(request.form.get("expiry_date", ""))
    except (TypeError, ValueError):
        raise ValueError("Enter a valid quantity, price and expiry date.")

    if quantity < 0 or price < 0:
        raise ValueError("Quantity and price cannot be negative.")

    return {
        "name": name,
        "batch_number": batch,
        "category": category,
        "quantity": quantity,
        "price": price,
        "expiry_date": expiry.isoformat(),
        "supplier": supplier,
    }


@app.route("/")
def dashboard():
    records = get_all_medicines()
    stats = dashboard_stats(records)
    chart_data = {
        "labels": ["Safe", "Expiring Soon", "Expired"],
        "values": [stats["safe"], stats["expiring"], stats["expired"]],
    }
    return render_template(
        "index.html",
        stats=stats,
        recent=records[:5],
        chart_data=chart_data,
        medicine_status=medicine_status,
    )


@app.route("/medicines")
def medicines():
    records = get_all_medicines()
    search = request.args.get("search", "").strip().lower()
    status_filter = request.args.get("status", "")
    filtered = []
    for item in records:
        status = medicine_status(item["expiry_date"])
        matches_search = (
            search in item["name"].lower()
            or search in item["batch_number"].lower()
            or search in item["category"].lower()
        )
        matches_status = not status_filter or status == status_filter
        if matches_search and matches_status:
            filtered.append(item)
    return render_template(
        "medicines.html",
        medicines=filtered,
        search=search,
        status_filter=status_filter,
        medicine_status=medicine_status,
    )


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        try:
            add_medicine(read_form())
            flash("Medicine added successfully.", "success")
            return redirect(url_for("medicines"))
        except ValueError as error:
            flash(str(error), "error")
    return render_template("medicine_form.html", medicine=None, page_title="Add Medicine")


@app.route("/edit/<int:medicine_id>", methods=["GET", "POST"])
def edit(medicine_id):
    medicine = get_medicine(medicine_id)
    if medicine is None:
        flash("Medicine record not found.", "error")
        return redirect(url_for("medicines"))
    if request.method == "POST":
        try:
            update_medicine(medicine_id, read_form())
            flash("Medicine updated successfully.", "success")
            return redirect(url_for("medicines"))
        except ValueError as error:
            flash(str(error), "error")
    return render_template(
        "medicine_form.html", medicine=medicine, page_title="Edit Medicine"
    )


@app.route("/delete/<int:medicine_id>", methods=["POST"])
def delete(medicine_id):
    if get_medicine(medicine_id) is None:
        flash("Medicine record not found.", "error")
    else:
        delete_medicine(medicine_id)
        flash("Medicine deleted successfully.", "success")
    return redirect(url_for("medicines"))


if __name__ == "__main__":
    app.run(debug=True)
