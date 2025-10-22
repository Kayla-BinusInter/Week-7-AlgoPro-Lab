class Student:
    def __init__(self, name):
        self.__name = name
        self.__grades = {}
    
    def add_grade(self, subject, score):
        if 0 <= score <= 100:
            self.__grades[subject] = score
            print(f"Your added grade for {subject}: {score}")
        else:
            print(f"Sorry, your score is should be between 0-100. Anything beyond that doesn't work.")
        
    def calculate_average(self):
        if not self.__grades:
            return 0.0
        total_score = sum(self.__grades.values())
        num_subjects = len(self.__grades)
        average = total_score / num_subjects
        return average
    
    def get_info(self):
        average = self.calculate_average()
        print("=====================================")
        print(f"Name: {self.__name}")
        print(f"Current Average (GPA): {average:.2f}")

student1 = Student(name="bob the buidler")
student1.add_grade("Math", 85)
student1.add_grade("Science", 92)
student1.add_grade("PE", 78)
student1.add_grade("Art", 105)
student1.get_info()