from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import User, db

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            return redirect(url_for('main.home'))
        else:
            flash('Usuario o contraseña incorrecta')

    return render_template('login.html')

@main.route('/home')
def home():
    return render_template('home.html')

