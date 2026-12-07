from flask import redirect, url_for, request, render_template, flash, abort
from flask_login import login_required, current_user
from app import app, db
from app.models import Article, User


def validate_article(title, intro, text):
    if not (5 <= len(title) <= 120):
        return 'Заголовок має містити від 5 до 120 символів.'
    if not (20 <= len(intro) <= 300):
        return 'Короткий опис має містити від 20 до 300 символів.'
    if not (100 <= len(text) <= 30000):
        return 'Текст статті має містити від 100 до 30 000 символів.'
    return None


@app.route('/posts')
def posts():
    articles = Article.query.order_by(Article.date.desc()).all()
    return render_template("posts.html", articles=articles)


@app.route('/posts/<int:id>')
def post_detail(id):
    article = Article.query.get_or_404(id)
    user = User.query.get(article.user_id)
    return render_template("post_detail.html", article=article, user=user)


@app.route('/create_article', methods=['POST', 'GET'])
@login_required
def create_article():
    if request.method == "POST":
        title = request.form.get('title', '').strip()
        intro = request.form.get('intro', '').strip()
        text = request.form.get('text', '').strip()

        error = validate_article(title, intro, text)
        if error:
            flash(error)
            return render_template('create_article.html')

        article = Article(title=title, intro=intro, text=text, user_id=current_user.id)

        try:
            db.session.add(article)
            db.session.commit()
            return redirect(url_for('successful_create', id=article.id))
        except Exception as e:
            db.session.rollback()
            return f"Publish error: {e}"

    return render_template("create_article.html")


@app.route('/posts/<int:id>/update', methods=['POST', 'GET'])
@login_required
def post_update(id):
    article = Article.query.get_or_404(id)
    if article.user_id != current_user.id:
        abort(403)

    if request.method == "POST":
        title = request.form.get('title', '').strip()
        intro = request.form.get('intro', '').strip()
        text = request.form.get('text', '').strip()

        error = validate_article(title, intro, text)
        if error:
            flash(error)
            return render_template('post_update.html', article=article)

        article.title = title
        article.intro = intro
        article.text = text

        try:
            db.session.commit()
            return redirect(url_for('successful_update', id=id))
        except Exception as e:
            db.session.rollback()
            return f"Publish error: {e}"

    return render_template("post_update.html", article=article)


@app.route('/posts/<int:id>/delete')
@login_required
def post_delete(id):
    article = Article.query.get_or_404(id)
    if article.user_id != current_user.id:
        abort(403)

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
    article = Article.query.get_or_404(id)
    return render_template("successful_update.html", article=article, id=id)


@app.route('/posts/<int:id>/successful_create')
def successful_create(id):
    article = Article.query.get_or_404(id)
    return render_template("successful_create.html", article=article, id=id)