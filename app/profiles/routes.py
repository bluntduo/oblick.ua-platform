from flask import render_template
from flask_login import current_user
from app import app
from app.models import Article, User


@app.route('/<string:login>')
def author_account(login):
    author = User.query.filter_by(login=login).first_or_404()
    articles = (
        Article.query
        .filter_by(user_id=author.id)
        .order_by(Article.date.desc())
        .all()
    )
    is_owner = current_user.is_authenticated and current_user.id == author.id
    return render_template(
        'author_account.html',
        author=author,
        articles=articles,
        is_owner=is_owner,
    )