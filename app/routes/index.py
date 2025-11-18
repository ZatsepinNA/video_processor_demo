from flask import Blueprint, render_template

bp = Blueprint("index", __name__)

def init_app(app):
    app.register_blueprint(bp)

@bp.route("/")
def home():
    return render_template("index.html")





