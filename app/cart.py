from flask import Blueprint, session, redirect, url_for, render_template
from .models import Product

cart = Blueprint('cart', __name__)

@cart.route('/cart')
def view_cart():
    carrinho = session.get('cart', [])
    produtos = Product.query.filter(Product.id.in_(carrinho)).all() if carrinho else []
    return render_template('cart.html', produtos=produtos)

@cart.route('/add_to_cart/<int:id>')
def add_to_cart(id):
    if 'cart' not in session:
        session['cart'] = []

    session['cart'].append(id)
    session.modified = True

    return redirect(url_for('cart.view_cart'))
