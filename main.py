#E-Learning System
#Build a simple E-Learning System that can manage courses and students. 
#The system should allow adding courses, enrolling students into courses, and displaying available courses and enrolled students.

class Course:
    def __init__(self, title:str, instructor:str):
        self.title:str = title
        self.instructor:str = instructor
        self.student:list[str] = []
        
    def add_student(self, student)->str:
        self.student.append(student)
        print(f"{student} added in {self.title}")

    def show_students(self)->str:
        print(f"Students in {self.title}:")
        for s in self.student:
            print(" -", s)

#We created a class that will store all the available courses.
class ELearningSystem(Course):
    def __init__(self)->str:
        self.courses = []
        

    def add_course(self, course)->str:
        self.courses.append(course)
        
    def list_courses(self):
        print("\nAvailable Courses:")
        for c in self.courses:
            print(f"- {c.title} (Instructor: {c.instructor})")

    



course1 = Course("Python Basics", "Mr. Alice")
course2 = Course("Web Development", "Ms. Ada")

# Create system and add courses
system = ELearningSystem()
system.add_course(course1)
system.add_course(course2)


# Show available courses
system.list_courses()
print("\nAdding courses to the system...")
course1.add_student("James")
course1.add_student("Jerry")
print()
course2.add_student("Mary")
course2.add_student("John")

print("\nDisplaying enrolled students in Python Basics:")
course1.show_students()
course2.show_students()