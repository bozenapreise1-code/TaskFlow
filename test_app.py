
import pytest

import database
from app import app

#runs before each test: gives an empty, temporary database
@pytest.fixture(autouse=True)
def test_database(tmp_path, monkeypatch):
    monkeypatch. setattr(database, "DATABASE_PATH", tmp_path / "test.db")
    database.create_tables()
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False

#creates an account, logs in, and returns pretend browser
def login_as(username):
    browser = app.test_client()
    account = {"username": username, "password": "password123"}
    browser.post("/register", data=account)
    browser.post("/login", data=account)
    return browser

def test_dashboard_needs_login():
    browser = app.test_client()
    response = browser.get("/dashboard")
    assert response.location == "/login"

def test_wrong_password_is_rejected():
    login_as("anna")
    browser = app.test_client()
    response = browser.post("/login", data={"username": "anna", "password": "wrong"})
    assert "Invalid Username or password." in response.text

def test_user_can_add_a_task():
    anna = login_as("anna")
    anna.post("/add_task", data={"task": "Buy milk", "priority": "High"})
    assert "Buy milk" in anna.get("/dashboard").text

def test_user_can_edit_a_task():
    anna = login_as("anna")
    anna.post("/add_task", data={"task": "Buy milk", "priority": "High"})
    assert anna.get("/edit_task/1").status_code == 200

    anna.post("/edit_task/1", data={"task": "Buy bread", "priority": "Low"})
    assert "Buy bread" in anna.get("/dashboard").text

def test_user_cannot_delete_someone_elses_task():
    anna = login_as("anna")
    anna.post("/add_task", data={"task": "Buy milk", "priority": "High"})

    ben = login_as("ben")
    ben.post("/delete_task/1")

    assert "Buy milk" in anna.get("/dashboard").text

