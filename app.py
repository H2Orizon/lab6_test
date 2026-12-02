
from flask import Flask, request, jsonify

app = Flask(__name__)

tasks = {}
next_id = 1


@app.route("/tasks", methods=["POST"])
def create_task():
    global next_id

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Title is required"}), 400

    task = {
        "id": next_id,
        "title": title.strip(),
        "status": "pending"
    }

    tasks[next_id] = task
    next_id += 1

    return jsonify(task), 201



@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(list(tasks.values())), 200


@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = tasks.get(task_id)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(task), 200


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = tasks.get(task_id)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    status = data.get("status")
    allowed_statuses = ["pending", "in_progress", "completed"]

    if status not in allowed_statuses:
        return jsonify({"error": "Invalid status"}), 400

    task["status"] = status

    return jsonify(task), 200


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404

    del tasks[task_id]

    return jsonify({"message": "Task deleted"}), 200


if __name__ == "__main__":
    app.run(debug=False)

