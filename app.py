from flask import Flask
from datetime import timedelta

from models import db
from routes import register_routes


app = Flask(__name__)

app.secret_key = "TODOLIST"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todolist.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.permanent_session_lifetime = timedelta(minutes=10)


db.init_app(app)

register_routes(app)


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)