# TaskFlow

A small web-based task manager where each user has their own private task list.

**Status:** work in progress.

## Why I built it

This is my first project. I built it to learn more about backend development and to find out whether I really like it. I had a lot of struggles, but I did it.

## Features

- Register, log in and log out
- Passwords are stored as hashes, not plain text
- Create, view, edit and delete tasks
- Mark tasks as completed, or undo it
- Users can only see and change their own tasks

## Built with

Python, Flask, SQLite, Jinja2, HTML and CSS.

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

This setup is for local development only. It is not ready to be put online: debug mode is on, the secret key has a public fallback value and there is no CSRF protection.

## Still to do

- [ ] Choose and change task priority (the database already stores it, and new tasks default to Medium)
- [ ] Turn off debug mode by default
- [ ] Require a real secret key
- [ ] Add CSRF protection