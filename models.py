from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):

    user_id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), unique=True, nullable=False)

    password = db.Column(db.String(100), nullable=False)


class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(200))
    done = db.Column(db.Boolean, default=False)

    def __init__(self, task):
        self.task = task