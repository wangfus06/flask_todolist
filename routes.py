from flask import render_template, request, redirect, url_for, session
from models import db, User, Todo


def register_routes(app):

    @app.route("/")
    def home():
        return render_template("home.html")


    @app.route("/signup", methods=["GET","POST"])
    def signup():

        if request.method == "POST":

            username = request.form["username"]
            password = request.form["password"]
            confirm_password = request.form["confirm_password"]

            if password != confirm_password:
                return "Passwords do not match"

            user = User.query.filter_by(username=username).first()

            if user:
                return "User already exists"

            new_user = User(username=username, password=password)

            db.session.add(new_user)
            db.session.commit()

            return redirect(url_for("login"))

        return render_template("signup.html")


    @app.route("/login", methods=["GET","POST"])
    def login():

        if request.method == "POST":

            username = request.form["username"]
            password = request.form["password"]

            user = User.query.filter_by(username=username).first()

            if user and user.password == password:

                session["user"] = user.username

                return redirect(url_for("todolist"))

            else:
                return "Invalid login"

        return render_template("login.html")


    @app.route("/logout")
    def logout():

        session.pop("user", None)

        return redirect(url_for("home"))

    @app.route("/add", methods=["POST"])
    def add():

        if "user" not in session:
            return redirect(url_for("login"))

        task = request.form["task"]

        user = User.query.filter_by(username=session["user"]).first()

        new_task = Todo(task=task, user_id=user.user_id)

        db.session.add(new_task)
        db.session.commit()

        return redirect(url_for("todolist"))


    @app.route("/toggle/<int:id>")
    def toggle(id):

        task = Todo.query.get(id)

        task.done = not task.done

        db.session.commit()

        return redirect(url_for("todolist"))
    @app.route("/todolist", methods=["GET","POST"])
    def todolist():

        if "user" not in session:
            return redirect(url_for("login"))

        # thêm task
        if request.method == "POST":

            task = request.form["task"]

            new_task = Todo(task)

            db.session.add(new_task)
            db.session.commit()

            return redirect(url_for("todolist"))

        tasks = Todo.query.all()

        return render_template("todolist.html", tasks=tasks)
    @app.route("/done/<int:id>")
    def done(id):

        task = Todo.query.get(id)

        task.done = not task.done

        db.session.commit()

        return redirect(url_for("todolist"))
    @app.route("/delete/<int:id>")
    def delete(id):
        task = Todo.query.get(id)

        db.session.delete(task)
        db.session.commit()

        return redirect(url_for("todolist"))