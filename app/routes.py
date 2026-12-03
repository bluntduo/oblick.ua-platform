from flask import render_template, redirect, url_for, request
from app import app, db
from app.models import Article

@app.route('/')
@app.route('/home')
def index():
    return render_template("index.html")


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