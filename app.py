from flask import Flask, render_template, url_for, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)


class Article(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    intro = db.Column(db.String(200), nullable=False)
    text = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return '<Article %r>' % self


with app.app_context():
    db.create_all()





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




if __name__ == "__main__":
    app.run(debug=True, port=8080)