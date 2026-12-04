class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecturer(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    # def rate_hw(self, student, course, grade):
    #     if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
    #         if course in student.grades:
    #             student.grades[course] += [grade]
    #         else:
    #             student.grades[course] = [grade]
    #     else:
    #         return 'Ошибка'

class Lecturer(Mentor):
    # pass  # к заданию 1
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}



class Reviewer(Mentor):
    # pass # к заданию 1
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecturer(lecturer, 'Python', 7))   # None
print(student.rate_lecturer(lecturer, 'Java', 8))     # Ошибка
print(student.rate_lecturer(lecturer, 'С++', 8))      # Ошибка
print(student.rate_lecturer(reviewer, 'Python', 6))   # Ошибка

print(lecturer.grades)  # {'Python': [7]}
# print(isinstance(lecturer, Mentor)) # True к заданию 1
# print(isinstance(reviewer, Mentor)) # True к заданию 1
# print(lecturer.courses_attached)    # [] к заданию 1
# print(reviewer.courses_attached)    # [] к заданию 1


# best_student = Student('Ruoy', 'Eman', 'your_gender')
# #best_student.finished_courses += ['Git']
# best_student.courses_in_progress += ['Python']
# #best_student.grades['Git'] = [10, 10, 10, 10, 10]
# #best_student.grades['Python'] = [10, 10]
#
# # print(best_student.finished_courses)
# # print(best_student.courses_in_progress)
# # print(best_student.grades)
#
# cool_mentor = Mentor('Some', 'Buddy')
# cool_mentor.courses_attached += ['Python']
# #print(cool_mentor.courses_attached)
#
# cool_mentor.rate_hw(best_student, 'Python', 10)
# cool_mentor.rate_hw(best_student, 'Python', 10)
# cool_mentor.rate_hw(best_student, 'Python', 10)
#
# print(best_student.grades)



