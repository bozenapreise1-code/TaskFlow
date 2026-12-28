import os
import secrets
import sqlite3

from flask import Flask, render_template, request, session, url_for, redirect
from flask_wtf.csrf import CSRFProtect
from database import create_tables, get_connection
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

csrf = CSRFProtect(app)

#creates database tables when the application starts
create_tables()

#Home page
@app.route("/")
def home():

    if "user_id" in session:
        return render_template(
            "index.html",
            logged_in = True ,
            username = session["username"]
        )
    return render_template(
        'index.html',
        logged_in = False
    )

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        username = request.form["username"].strip()
        password = request.form["password"]

        #find the account in the database
        with get_connection() as connection:

            user = connection.execute("""
            SELECT id, username, password_hash
            FROM users
            WHERE username = ?
            """, (username,)).fetchone()

        #Create weather the account exists
        if user is None:
            return render_template(
                "login.html",
                message = "Invalid Username or password."
            )

        #Verify the entered password against its hash
        if check_password_hash(user[2], password):

            #remember the logged-in user
            session["user_id"] = user[0]
            session["username"] = user[1]

            return redirect(url_for("dashboard"))

        else:
            return render_template(
                "login.html",
                message = "Invalid Username or password."
            )
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    #Check wether the user is logged in
    if "user_id" not in session:
        return redirect(url_for("login"))

    with get_connection() as connection:

        tasks = connection.execute("""
            SELECT id, task, completed, priority
            FROM tasks
            WHERE user_id = ?
            ORDER BY id DESC
        """, (session["user_id"],)).fetchall()

    return render_template("dashboard.html",
        username=session["username"],
        tasks=tasks
    )

@app.route("/logout")
def logout():

    #Remove all login information from the session
    session.clear()

    #Send the user back to the home page
    return redirect(url_for("home"))

@app.route("/add_task", methods=["POST"])
def add_task():

    #Check weather the user is logged in
    if "user_id" not in session:
        return redirect(url_for("login"))

    #get the task from submitted form
    task = request.form.get("task", "").strip()
    priority = request.form.get("priority", "Medium")

    if priority not in ["Low", "Medium", "High"]:
        priority = "Medium"

    #don't save an empty task
    if not task:
        return redirect(url_for("dashboard"))

    #Save the task in the database
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO tasks (user_id, task, priority)
            VALUES (?, ?, ?)
        """, (session["user_id"], task, priority))

    return redirect(url_for ("dashboard"))


#Registration page
@app.route("/register", methods= ["GET", "POST"])
def register():

    #Check wether the user subbmitted the form
    if request.method == "POST":

        #Get username and password from the form
        username = request.form["username"].strip()
        password = request.form["password"]

        #check if fields are empty
        if not username or not password:
            return render_template(
                "register.html",
                message= "Username and password is required"
            )

        #Check password lenght
        if len(password) < 8:
            return render_template(
                "register.html",
                message = "Password must be at least 8 characters."
            )

        #Hash the password
        password_hash = generate_password_hash(password)

        try:
            #connect to SQLite database
            with get_connection() as connection:

                #insert the new account
                connection.execute("""
                    INSERT INTO users( username, password_hash)
                    VALUES (?, ?)
                """, (username, password_hash))

            return render_template(
                "register.html",
                message = "Account created successfully!"
            )
        except sqlite3.IntegrityError:
            return render_template(
                "register.html",
                message = "This username is already taken."
            )

    #Display registration page
    return render_template("register.html")


@app.route("/complete_task/<int:task_id>", methods=["POST"])
def complete_task(task_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    with get_connection() as connection:

        connection.execute("""
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 0 THEN 1
            ELSE 0
        END
        WHERE id = ? AND user_id = ?
        """, (task_id, session["user_id"]))

    return redirect(url_for("dashboard"))

@app.route("/delete_task/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    with get_connection() as connection:

        connection.execute("""
            DELETE FROM tasks
            WHERE id = ? AND user_id = ?
        """, (task_id, session["user_id"]))

    return redirect(url_for("dashboard"))

@app.route("/edit_task/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    #check wether the user ir logged in
    if "user_id" not in session:
        return redirect(url_for("login"))

    with get_connection() as connection:

        #find the task, but only if it belongs to this user
        task = connection.execute("""
            SELECT task, priority
            FROM tasks
            WHERE id = ? AND user_id = ?
        """, (task_id, session["user_id"])).fetchone()

        #check wether the task exists
        if task is None:
            return redirect(url_for("dashboard"))

        #udate the task when the form is submitted
        if request.method == "POST":

            new_task = request.form.get("task", "").strip()
            new_priority = request.form.get("priority", "Medium")

            if new_priority not in ["Low", "Medium", "High"]:
                new_priority = "Medium"

            if new_task:
                connection.execute("""
                    UPDATE tasks 
                    SET task = ?, priority = ?
                    WHERE id = ? AND user_id = ?
                """, (new_task, new_priority, task_id, session["user_id"]))

                return redirect(url_for("dashboard"))

#Display the edit page
    return render_template(
    "edit_task.html",
    task=task[0],
    priority=task[1],
    task_id=task_id
    )




if __name__ == '__main__':
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")