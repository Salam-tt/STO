import json
import os

FILE_NAME = "tasks.json"


class TaskRepository:

    @staticmethod
    def load_tasks():

        if os.path.exists(FILE_NAME):

            with open(FILE_NAME, "r") as file:

                try:
                    return json.load(file)

                except json.JSONDecodeError:
                    return []

        return []

    @staticmethod
    def save_tasks(tasks):

        with open(FILE_NAME, "w") as file:

            json.dump(tasks, file, indent=4)