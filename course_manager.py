class CourseManager:
    def __init__(self, courses=None, colors=None):
        self.courses = sorted({c for c in (courses or []) if c})
        self.filter = set(self.courses)
        self.colors = dict(colors or {})
        self.palette = [
            "#60a5fa",
            "#34d399",
            "#f97316",
            "#a78bfa",
            "#f472b6",
            "#facc15",
            "#22d3ee",
            "#fb7185",
            "#64748b",
        ]

    def ensure(self, course):
        course = course.strip()
        if not course:
            return False
        if course not in self.courses:
            self.courses.append(course)
            self.courses.sort()
            self.filter.add(course)
            return True
        return False

    def remove(self, course):
        if course in self.courses:
            self.courses.remove(course)
        self.filter.discard(course)
        self.colors.pop(course, None)

    def set_filter_all(self):
        self.filter = set(self.courses)

    def set_filter_none(self):
        self.filter = set()

    def is_visible(self, course):
        return course in self.filter

    def color(self, course):
        if not course:
            return "#64748b"
        if course in self.colors:
            return self.colors[course]
        idx = sum(ord(ch) for ch in course) % len(self.palette)
        return self.palette[idx]

    def set_color(self, course, color):
        if course:
            self.colors[course] = color
