class Assignment:
    def __init__(self, course, name, due_date,priority, status):
        self.course = course
        self.name = name
        self.due_date = due_date
        self.priority = priority
        self.status = status

    def to_dict(self):
        return {
            "type": "assignment",
            "course": self.course,
            "name": self.name,
            "due_date": self.due_date,
            "priority": self.priority,
            "status": self.status
        }
    
    @staticmethod
    def from_dict(data):
        return Assignment(
            course = data["course"],
            name = data["name"],
            due_date = data["due_date"],
            priority = data["priority"],
            status =data["status"]
        )

class Exam:
    def __init__(self, course, date, topics, location="", exam_type="Exam"):
        self.course = course
        self.date = date
        self.topics = topics
        self.location = location
        self.exam_type = exam_type

    def to_dict(self):
        return {
            "course": self.course,
            "date": self.date,
            "topics": self.topics,
            "location": self.location,
            "exam_type": self.exam_type
        }

    @staticmethod
    def from_dict(data):
        return Exam(
            course = data["course"],
            date = data["date"],
            topics = data["topics"],
            location = data.get("location", ""),
            exam_type = data.get("exam_type", "Exam")
        )