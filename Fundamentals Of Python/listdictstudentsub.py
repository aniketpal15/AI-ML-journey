# Given a list of tuples with info (name, subject):
# - list all unique courses
# - list students enrolled in English
# - create a dictionary (student, set of courses)

info = [
    ("Alice", "Math"),
    ("Bob", "Science"),
    ("Alice", "Science"),
    ("Charlie", "Math"),
    ("Bob", "Math"),
    ("Alice", "English"),
    ("Charlie", "English"),
]


def uniquecourse(info):
    courses = set()
    for name, course in info:
        courses.add(course)
    return courses


def englishenroll(info):
    students = set()
    for name, course in info:
        if course == "English":
            students.add(name)
    return students


def createdict(info):
    student_dict = {}
    for name, course in info:
        if name not in student_dict:
            student_dict[name] = set()
        student_dict[name].add(course)
    return student_dict


print(uniquecourse(info))
print(englishenroll(info))
print(createdict(info))
