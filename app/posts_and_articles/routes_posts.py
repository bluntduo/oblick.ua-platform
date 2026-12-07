from flask import render_template, redirect, url_for, abort
from app import app, db
from app.models import Article, User

@app.route('/posts')
def posts():
    articles = Article.query.order_by(Article.date).all()
    return render_template("posts.html", articles = articles)


@app.route('/posts/<int:id>')
def post_detail(id):
    article = Article.query.get_or_404(id)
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