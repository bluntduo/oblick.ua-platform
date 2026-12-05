from flask import redirect, url_for, request, render_template
from flask_login import login_required, current_user
from app import app, db
from app.models import Article

@app.route('/posts/<int:id>/update', methods=['POST', 'GET'])
@login_required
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

        article = Article(title=title, intro=intro, text=text, user_id = current_user.id)

        try:
            db.session.add(article)
            db.session.commit()
            return redirect(url_for('successful_create', id=article.id))
        except Exception as e:
            db.session.rollback()
            return f"Publish error: {e}"
    
    else:
        return render_template("create_article.html")

