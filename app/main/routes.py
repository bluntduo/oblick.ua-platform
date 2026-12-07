from flask import render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import check_password_hash, generate_password_hash
from app import app, db
from app.models import Article, User

@app.route('/')
@app.route('/main_page')
def main_page():
    return render_template("main_page.html")


@app.route('/about')
def about():
    return render_template("about.html")

    