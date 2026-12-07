from flask import render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash
from app import app, db
from app.models import Article, User


@app.route('/login', methods=['GET', 'POST'])
def login_page():
    login = request.form.get('login')
    password = request.form.get('password')

    if request.method == 'POST':
        if login and password:
            user = User.query.filter_by(login=login).first()
            if user and check_password_hash(user.password, password):
                login_user(user)
                return redirect(url_for('main_page'))
            else:
                flash('Невірний логін або пароль')
        else:
            flash('Заповніть обидва поля')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    login = request.form.get('login')
    password = request.form.get('password')
    password2 = request.form.get('password2')

    if request.method == 'POST':
        if not (login and password and password2):
            flash('Заповніть усі поля')
        elif len(login) < 8:
            flash('Логін повинен мати щонайменше 8 символів')
        elif len(password) < 8:
            flash('Пароль повинен мати щонайменше 8 символів')
        elif password != password2:
            flash('Паролі не співпадають, спробуйте ще раз')
        elif User.query.filter_by(login=login).first():
            flash('Цей логін уже зайнятий, введіть інший')
        else:
            hash_pwd = generate_password_hash(password, method='pbkdf2:sha256')
            new_user = User(login=login, password=hash_pwd)
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user)
            return redirect(url_for('main_page'))
        
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main_page'))


@app.route('/account')
def account():
    articles = Article.query.filter_by(user_id = current_user.id).order_by(Article.date.desc()).all()
    return render_template('account.html', articles=articles)

