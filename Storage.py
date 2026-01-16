import json
from models import Assignment, Exam

FILE_NAME = "data.json"


def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            raw = json.load(file)
            assignments = [
                Assignment.from_dict(item)
                for item in raw.get("assignments", [])
            ]
            exams = [
                Exam.from_dict(item)
                for item in raw.get("exams", [])
            ]

            return assignments, exams

    except (FileNotFoundError, json.JSONDecodeError):
        return {
            "assignments": [],
            "exams": []
        }


def save_data(assignments, exams):
    with open(FILE_NAME, "w") as file:
        json.dump(
            {
                "assignments": [a.to_dict() for a in assignments],
                "exams": [e.to_dict() for e in exams]
            },
            file,
            indent=4
        )