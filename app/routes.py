from flask import render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import check_password_hash, generate_password_hash
from app import app, db
from app.models import Article, User

@app.route('/')
@app.route('/home')
def index():
    return render_template("index.html")

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    login = request.form.get('login')
    password = request.form.get('password')

    if request.method == 'POST':
        if login and password:
            user = User.query.filter_by(login=login).first()
            if user and check_password_hash(user.password, password):
                login_user(user)
                return redirect(url_for('index'))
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
        elif password != password2:
            flash('Паролі не співпадають, спробуйте ще раз')
        elif User.query.filter_by(login=login).first():
            flash('Цей логін уже зайнятий, введіть інший')
        else:
            hash_pwd = generate_password_hash(password, method='pbkdf2:sha256')
            new_user = User(login=login, password=hash_pwd)
            db.session.add(new_user)
            db.session.commit()
            return redirect(url_for('login_page'))
        
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


@app.route('/account')
def account():
    return render_template('account.html')



@app.route('/about')
def about():
    return render_template("about.html")


@app.route('/posts')
def posts():
    articles = Article.query.order_by(Article.date).all()
    return render_template("posts.html", articles = articles)


@app.route('/posts/<int:id>')
def post_detail(id):
    article = Article.query.get(id)
    return render_template("post_detail.html", article = article)


@app.route('/posts/<int:id>/delete')
def post_delete(id):
    article = Article.query.get_or_404(id)

    try:
        db.session.delete(article)
        db.session.commit()
        return redirect(url_for('successful_delete', id=id))
    except Exception as e:
        db.session.rollback()
        return f"Delete error: {e}"


@app.route('/posts/<int:id>/successful_delete')
def successful_delete(id):
    return render_template("successful_delete.html", id=id)


@app.route('/posts/<int:id>/successful_update')
def successful_update(id):
    article = Article.query.get(id)
    return render_template("successful_update.html", article=article, id=id)

@app.route('/posts/<int:id>/successful_create')
def successful_create(id):
    article = Article.query.get(id)
    return render_template("successful_create.html", article=article, id=id)
    

@app.route('/posts/<int:id>/update', methods=['POST', 'GET'])
def post_update(id):
    article = Article.query.get(id)
    if request.method == "POST":
        article.title = request.form['title']
        article.intro = request.form['intro']
        article.text = request.form['text']

        try:
            db.session.commit()
            return redirect(url_for('successful_update', id=id))
        except Exception as e:
            db.session.rollback()
            return f"Publish error: {e}"
    
    else:
        return render_template("post_update.html", article=article)





@app.route('/create_article', methods=['POST', 'GET'])
@login_required
def create_article():
    if request.method == "POST":
        title = request.form['title']
        intro = request.form['intro']
        text = request.form['text']

        article = Article(title=title, intro=intro, text=text)

        try:
            db.session.add(article)
            db.session.commit()
            return redirect(url_for('successful_create', id=article.id))
        except Exception as e:
            db.session.rollback()
            return f"Publish error: {e}"
    
    else:
        return render_template("create_article.html")