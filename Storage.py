import json
import os
from models import Assignment, Exam

# Get the directory where this file is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(SCRIPT_DIR, "data.json")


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

            courses = raw.get("courses", [])
            course_colors = raw.get("course_colors", {})

            return assignments, exams, courses, course_colors

    except (FileNotFoundError, json.JSONDecodeError):
        return [], [], [], {}


def save_data(assignments, exams, courses, course_colors):
    with open(FILE_NAME, "w") as file:
        json.dump(
            {
                "assignments": [a.to_dict() for a in assignments],
                "exams": [e.to_dict() for e in exams],
                "courses": courses,
                "course_colors": course_colors,
            },
            file,
            indent=4
        )