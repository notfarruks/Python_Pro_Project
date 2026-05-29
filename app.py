from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "todos.json"


def load_todos():
    """Load todos from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_todos(todos):
    """Save todos to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def get_next_id(todos):
    """Generate the next available todo ID."""
    if not todos:
        return 1
    return max(todo["id"] for todo in todos) + 1


@app.route("/")
def index():
    """Home page: display all todos."""
    todos = load_todos()
    filter_by = request.args.get("filter", "all")

    if filter_by == "active":
        filtered = [t for t in todos if not t["done"]]
    elif filter_by == "done":
        filtered = [t for t in todos if t["done"]]
    else:
        filtered = todos

    total = len(todos)
    done_count = sum(1 for t in todos if t["done"])
    active_count = total - done_count

    return render_template(
        "index.html",
        todos=filtered,
        filter_by=filter_by,
        total=total,
        done_count=done_count,
        active_count=active_count,
    )


@app.route("/add", methods=["POST"])
def add():
    """Add a new todo."""
    title = request.form.get("title", "").strip()
    if title:
        todos = load_todos()
        todos.append({
            "id": get_next_id(todos),
            "title": title,
            "done": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })
        save_todos(todos)
    return redirect(url_for("index"))


@app.route("/toggle/<int:todo_id>")
def toggle(todo_id):
    """Toggle the done status of a todo."""
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = not todo["done"]
            break
    save_todos(todos)
    return redirect(url_for("index"))


@app.route("/delete/<int:todo_id>")
def delete(todo_id):
    """Delete a todo by ID."""
    todos = load_todos()
    todos = [t for t in todos if t["id"] != todo_id]
    save_todos(todos)
    return redirect(url_for("index"))


@app.route("/clear-done")
def clear_done():
    """Remove all completed todos."""
    todos = load_todos()
    todos = [t for t in todos if not t["done"]]
    save_todos(todos)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
