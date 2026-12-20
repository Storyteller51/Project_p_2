from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from app.extensions import db
from app.models import Product
from app.forms import ProductForm

bp = Blueprint("products", __name__)

@bp.route("/")
def index():
    return redirect(url_for("products.list_products"))

@bp.route("/products")
def list_products():
    page = request.args.get("page", 1, type=int)                
    per_page = 3

    pagination = Product.query.order_by(Product.id.asc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    return render_template(
        "products/list.html",
        products=pagination.items,
        pagination=pagination
    )

@bp.route("/products/<int:id>")
def product_detail(id):
    product = db.get_or_404(Product, id)
    return render_template("products/detail.html", product=product)

@bp.route("/products/create", methods=["GET", "POST"])
def product_create():
    form = ProductForm()
    if form.validate_on_submit():
        existing = Product.query.filter_by(name=form.name.data.strip()).first()
        if existing:
            flash("Товар с таким названием уже существует", "danger")
            return render_template("products/form.html", form=form, title="Добавить товар")

        product = Product(
            name=form.name.data.strip(),
            category=form.category.data.strip(),
            price=form.price.data,
            stock=form.stock.data or 0,
            description=form.description.data or ""
        )
        db.session.add(product)
        db.session.commit()
        flash("Товар успешно добавлен", "success")
        return redirect(url_for("products.product_detail", id=product.id))

    return render_template("products/form.html", form=form, title="Добавить товар")

@bp.route("/products/<int:id>/edit", methods=["GET", "POST", "PATCH"])
def product_edit(id):
    product = db.get_or_404(Product, id)
    form = ProductForm(obj=product)

    if request.method in ("POST", "PATCH") and form.validate_on_submit():
        new_name = form.name.data.strip()
        if new_name != product.name:
            existing = Product.query.filter_by(name=new_name).first()
            if existing:
                flash("Товар с таким названием уже существует", "danger")
                return render_template(
                    "products/form.html", form=form,
                    title="Редактировать товар", product=product
                )

        product.name = new_name
        product.category = form.category.data.strip()
        product.price = form.price.data
        product.stock = form.stock.data or 0
        product.description = form.description.data or ""
        db.session.commit()
        flash("Товар обновлён", "success")
        return redirect(url_for("products.product_detail", id=product.id))

    return render_template(
        "products/form.html", form=form,
        title="Редактировать товар", product=product
    )

@bp.route("/products/<int:id>/delete", methods=["POST", "DELETE"])
def product_delete(id):
    product = db.get_or_404(Product, id)
    db.session.delete(product)
    db.session.commit()
    flash("Товар удалён", "info")
    return redirect(url_for("products.list_products"))