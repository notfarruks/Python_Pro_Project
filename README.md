# Taskboard — Flask To-Do List App

Small task management web app built with **Flask** and plain HTML/CSS.

## Description

Taskboard lets you create, complete, and delete daily tasks in your browser. All tasks are saved to a local `todos.json` file so your data persists between sessions.

## Features

- Add new tasks via a simple input form
- Mark tasks as done / undone with a single click
- Delete individual tasks
- Clear all completed tasks at once
- Filter tasks by: **All**, **Active**, or **Done**
- Live counter showing total, active, and done task counts
- Data persisted in a local JSON file (no database needed)

## Functions

| Route | Method | Description |
|---|---|---|
| `/` | GET | Show all todos |
| `/add` | POST | Add a new todo |
| `/toggle/<id>` | GET | Toggle done/undone status |
| `/delete/<id>` | GET | Delete a todo |
| `/clear-done` | GET | Remove all completed todos |

## Project Structure

```
todo_app/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── todos.json          # Auto-created on first run (data storage)
└── templates/
    └── index.html      # Jinja2 HTML template
```

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the app:**
   ```bash
   python app.py
   ```

3. **Open in your browser:**
   ```
   http://127.0.0.1:5000
   ```

## Requirements

- Python 3.8+
- Flask 3.0+
