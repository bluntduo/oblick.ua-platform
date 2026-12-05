from flask import render_template
from app import app
from app.models import Article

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