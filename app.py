from app import app, db, models
from app.authorization import authorization
from app import routes_main_and_about  
from app.posts_and_articles import routes_article, routes_posts  # та інші файли з папки

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=8080)