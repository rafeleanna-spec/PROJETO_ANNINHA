from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from app.models import db, Product

admin = Blueprint('admin', __name__, url_prefix='/admin')

@admin.route('/')
@login_required
def admin_home():
    return redirect(url_for('admin.dashboard'))

@admin.route('/dashboard')
@login_required
def dashboard():
    produtos = Product.query.all()
    return render_template('admin_dashboard.html', produtos=produtos)

@admin.route('/add', methods=['GET', 'POST'])
@login_required
def add_product():
    if request.method == 'POST':
        produto = Product(
            nome=request.form['nome'],
            descricao=request.form['descricao'],
            preco=float(request.form['preco']),
            imagem=request.form['imagem'],
            visivel=True if request.form.get('visivel') else False
        )

        db.session.add(produto)
        db.session.commit()

        return redirect(url_for('admin.dashboard'))

    return render_template('add_product.html')

@admin.route('/delete/<int:id>')
@login_required
def delete_product(id):
    produto = Product.query.get(id)
    db.session.delete(produto)
    db.session.commit()
    return redirect(url_for('admin.dashboard'))
