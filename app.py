from flask import Flask, request, jsonify
from task_repository import TaskRepository

app = Flask(__name__)

EXPORT_FILE = "tasks_export.txt"

tasks = TaskRepository.load_tasks()


@app.route("/")
def home():
    return "Smart Task Organizer API is running"


# GET ALL TASKS
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


# CREATE TASK
@app.route("/tasks", methods=["POST"])
def create_task():

    data = request.get_json()

    task = {
        "id": len(tasks) + 1,
        "title": data.get("title"),
        "description": data.get("description"),
        "deadline": data.get("deadline"),
        "priority": data.get("priority"),
        "status": "ToDo"
    }

    tasks.append(task)

    TaskRepository.save_tasks(tasks)

    return jsonify({
        "message": "Task added successfully",
        "task": task
    }), 201


# UPDATE TASK
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    data = request.get_json()

    for task in tasks:

        if task["id"] == task_id:

            task["title"] = data.get("title", task["title"])
            task["description"] = data.get("description", task["description"])
            task["deadline"] = data.get("deadline", task["deadline"])
            task["priority"] = data.get("priority", task["priority"])
            task["status"] = data.get("status", task["status"])

            TaskRepository.save_tasks(tasks)

            return jsonify({
                "message": "Task updated successfully",
                "task": task
            })

    return jsonify({
        "message": "Task not found"
    }), 404


# DELETE TASK
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    for task in tasks:

        if task["id"] == task_id:

            tasks.remove(task)

            TaskRepository.save_tasks(tasks)

            return jsonify({
                "message": "Task deleted successfully"
            })

    return jsonify({
        "message": "Task not found"
    }), 404


# COMPLETE TASK
@app.route("/tasks/<int:task_id>/complete", methods=["GET"])
def complete_task(task_id):

    for task in tasks:

        if task["id"] == task_id:

            task["status"] = "Completed"

            TaskRepository.save_tasks(tasks)

            return jsonify({
                "message": "Task marked as completed",
                "task": task
            })

    return jsonify({
        "message": "Task not found"
    }), 404


# SORT TASKS
@app.route("/tasks/sort/<sort_type>", methods=["GET"])
def sort_tasks(sort_type):

    if sort_type == "deadline":

        sorted_tasks = sorted(
            tasks,
            key=lambda task: task["deadline"]
        )

        return jsonify(sorted_tasks)

    elif sort_type == "priority":

        priority_order = {
            "High": 1,
            "Medium": 2,
            "Low": 3
        }

        sorted_tasks = sorted(
            tasks,
            key=lambda task: priority_order.get(
                task["priority"].strip(),
                4
            )
        )

        return jsonify(sorted_tasks)

    return jsonify({
        "message": "Invalid sort type"
    }), 400


# FILTER TASKS
@app.route("/tasks/filter/<filter_type>", methods=["GET"])
def filter_tasks(filter_type):

    if filter_type == "completed":

        filtered_tasks = [
            task for task in tasks
            if task["status"].strip().lower() == "completed"
        ]

        return jsonify(filtered_tasks)

    elif filter_type == "not-completed":

        filtered_tasks = [
            task for task in tasks
            if task["status"].strip().lower() != "completed"
        ]

        return jsonify(filtered_tasks)

    elif filter_type == "high-priority":

        filtered_tasks = [
            task for task in tasks
            if task["priority"].strip().lower() == "high"
        ]

        return jsonify(filtered_tasks)

    return jsonify({
        "message": "Invalid filter type"
    }), 400


# EXPORT TASKS
@app.route("/tasks/export", methods=["GET"])
def export_tasks():

    with open(EXPORT_FILE, "w") as file:

        for task in tasks:

            file.write(f"ID: {task['id']}\n")
            file.write(f"Title: {task['title']}\n")
            file.write(f"Description: {task['description']}\n")
            file.write(f"Deadline: {task['deadline']}\n")
            file.write(f"Priority: {task['priority']}\n")
            file.write(f"Status: {task['status']}\n")
            file.write("-------------------------\n")

    return jsonify({
        "message": "Tasks exported successfully",
        "file": EXPORT_FILE
    })


# TEST ROUTE
@app.route("/add-test")
def add_test():

    priorities = ["High", "Medium", "Low"]

    task = {
        "id": len(tasks) + 1,
        "title": f"Task {len(tasks) + 1}",
        "description": "Test Task",
        "deadline": f"2026-05-{10 + len(tasks)}",
        "priority": priorities[len(tasks) % 3],
        "status": "ToDo"
    }

    tasks.append(task)

    TaskRepository.save_tasks(tasks)

    return jsonify(task)


if __name__ == "__main__":
    app.run(debug=True)