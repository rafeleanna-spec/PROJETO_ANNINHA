from flask_login import login_required, current_user
from flask import session, flash
import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, current_app
from werkzeug.utils import secure_filename
from .models import Product, db

main = Blueprint('main', __name__)

# =========================
# HOME
# =========================
@main.route('/')
def index():
    produtos = Product.query.filter_by(visivel=True).all()
    return render_template('index.html', produtos=produtos)


# =========================
# LISTA DE PRODUTOS (SITE)
# =========================
@main.route('/products')
def products():
    produtos = Product.query.filter_by(visivel=True).all()
    return render_template('products.html', produtos=produtos)


# =========================
# PAINEL ADMIN
# =========================
@main.route('/admin')
def admin():
    produtos = Product.query.all()
    return render_template('admin.html', produtos=produtos)


# =========================
# NOVO PRODUTO
# =========================
@main.route('/admin/novo', methods=['GET', 'POST'])
def novo_produto():
    if request.method == 'POST':

        nome = request.form['nome']
        descricao = request.form['descricao']
        preco = request.form['preco']
        visivel = 'visivel' in request.form

        arquivo = request.files.get('imagem')
        nome_arquivo = None

        if arquivo and '.' in arquivo.filename:
            extensao = arquivo.filename.rsplit('.', 1)[1].lower()
            nome_unico = f"{uuid.uuid4().hex}.{extensao}"

            caminho = os.path.join(
                current_app.root_path,
                'static',
                'images',
                nome_unico
            )

            arquivo.save(caminho)
            nome_arquivo = nome_unico

        novo_produto = Product(
            nome=nome,
            descricao=descricao,
            preco=float(preco),
            imagem=nome_arquivo,
            visivel=visivel
        )

        db.session.add(novo_produto)
        db.session.commit()

        return redirect(url_for('main.admin'))

    return render_template('add_product.html')


# =========================
# DELETAR PRODUTO
# =========================
@main.route('/admin/deletar/<int:id>')
def deletar_produto(id):
    produto = Product.query.get_or_404(id)

    # apagar imagem da pasta
    if produto.imagem:
        caminho = os.path.join(
            current_app.root_path,
            'static',
            'images',
            produto.imagem
        )

        if os.path.exists(caminho):
            os.remove(caminho)

    db.session.delete(produto)
    db.session.commit()

    return redirect(url_for('main.admin'))

# =========================
# LOGIN ADMIN
# =========================
@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        # DADOS FIXOS (simples)
        if email == "admin@admin.com" and senha == "1234":
            session['admin'] = True
            return redirect(url_for('main.admin'))
        else:
            flash("Email ou senha inválidos")

    return render_template('login.html')
@main.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect(url_for('main.index'))
