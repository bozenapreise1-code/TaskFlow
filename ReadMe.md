# TaskFlow

A web-based task manager where each user has their own private task list.

**Try it live:** https://bozenapreise.pythonanywhere.com

## Screenshots

<img width="1470" height="956" alt="Screenshot 2026-12-28 at 23 27 28" src="https://github.com/user-attachments/assets/008767a7-5444-47e4-95ff-85df6fd391dd" />
<img width="1470" height="956" alt="Screenshot 2026-12-28 at 23 30 26" src="https://github.com/user-attachments/assets/446dc0c2-ea9c-4e2f-8729-f854e9cb0ac7" />
<img width="1470" height="956" alt="Screenshot 2026-12-28 at 23 28 21" src="https://github.com/user-attachments/assets/050fe4fc-4bf5-43d9-b86e-4b577678489d" />


## Why I built it

This is my first project. I built it to learn more about backend development and to find out whether I really like it. I had a lot of struggles, but I did it.

## Features

- Register, log in and log out
- Create, view, edit and delete tasks
- Give each task a Low, Medium or High priority
- Mark tasks as completed, or undo it
- Users can only see and change their own tasks

## Security

- Passwords are stored as hashes, not plain text
- Forms are protected against CSRF attacks
- Debug mode is off by default
- The secret key is not stored in the code

## Built with

Python, Flask, Flask-WTF, SQLite, Jinja2, HTML and CSS. Tested with pytest and hosted on PythonAnywhere.

## Run it locally

You need Git and Python 3 (I used Python 3.14.7). These commands are for macOS and Linux.

```bash
git clone https://github.com/bozenapreise1-code/TaskFlow.git
cd TaskFlow
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Then open http://127.0.0.1:5000 in your browser. The database is created automatically on first start.

To turn on debug mode while developing, run `FLASK_DEBUG=1 python3 app.py`.

If you don't set a `SECRET_KEY` environment variable, the app makes a random one on each start, so you have to log in again after a restart.

## Run the tests

```bash
pip install pytest
python3 -m pytest
```

The tests check logging in, adding and editing tasks, and that users can't delete each other's tasks. They use a temporary database, so your own tasks are safe.
