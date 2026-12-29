import os
from uuid import uuid4

import redis
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

db = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=6379,
    decode_responses=True,
    socket_connect_timeout=3,
    socket_timeout=3,
)

PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Task Tracker</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 650px;
            margin: 60px auto;
            padding: 0 20px;
            background: #f4f6f8;
            color: #172033;
        }
        main {
            background: white;
            padding: 28px;
            border-radius: 12px;
        }
        form { display: flex; gap: 10px; }
        input { flex: 1; min-width: 0; padding: 10px; }
        button { padding: 10px 14px; cursor: pointer; }
        ul { padding: 0; list-style: none; }
        li {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 15px;
            padding: 14px 0;
            border-bottom: 1px solid #ddd;
        }
        li span { overflow-wrap: anywhere; }
    </style>
</head>
<body>
    <main>
        <h1>Task Tracker</h1>
        <p>A simple Flask application powered by Redis.</p>
        <form action="{{ url_for('add_task') }}" method="post">
            <input name="title" placeholder="Enter a task"
                   maxlength="200" required aria-label="Task title">
            <button type="submit">Add task</button>
        </form>
        <ul>
            {% for task_id, title in tasks %}
            <li>
                <span>{{ title }}</span>
                <form action="{{ url_for('delete_task', task_id=task_id) }}"
                      method="post">
                    <button type="submit">Delete</button>
                </form>
            </li>
            {% else %}
            <li>No tasks yet. Add your first task above.</li>
            {% endfor %}
        </ul>
    </main>
</body>
</html>
"""


@app.get("/")
def index():
    tasks = sorted(db.hgetall("tasks").items())
    return render_template_string(PAGE, tasks=tasks)


@app.post("/tasks")
def add_task():
    title = request.form.get("title", "").strip()
    if not title or len(title) > 200:
        return "Task must contain between 1 and 200 characters.", 400

    db.hset("tasks", uuid4().hex, title)
    return redirect(url_for("index"))


@app.post("/tasks/<task_id>/delete")
def delete_task(task_id):
    db.hdel("tasks", task_id)
    return redirect(url_for("index"))


@app.errorhandler(redis.exceptions.RedisError)
def redis_error(error):
    app.logger.error("Redis connection failed: %s", error)
    return "Task storage is unavailable. Please try again shortly.", 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
