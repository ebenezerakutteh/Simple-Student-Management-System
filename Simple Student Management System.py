'''Below is a simple Python code on a simple student management system.This system helps student to view their total scores as well as to see general remarks.They can also update their marks since it is a self managed student portal.'''

#Defining student clas.Here self is not used as first parameter for the __init__() method, instead 'Person' is used
class Student:
    def __init__(Person,Name,age,studentID,grades):
        Person.Name = Name
        Person.age = age
        Person.studentID =studentID
        Person.grades = grades
    def total_grade(Person):
        sum_grades = sum(Person.grades)
        return sum_grades
    def calculate_average(Person):
        sum_grades = sum(Person.grades)
        num_grades = len(Person.grades)
        average_mark = sum_grades/num_grades
        return average_mark
    def add_grade(Person):
        return Person.grades.append(int(input('Enter new mark here:')))
    def display_info(Person):
        sum_grades = sum(Person.grades)
        num_grades = len(Person.grades)
        average_mark = sum_grades/num_grades
        if average_mark < 75:
            print(f'Hello {Person.Name},your total score is {sum_grades}.\nYour average mark is {average_mark}.\nOur conclusion is that you are a very bright person and so don\'t waste your gifts.\nYour student ID is {Person.studentID}')
        else:
            print(f'Hello {Person.Name},your total score is {sum_grades}.\nYour average mark is {average_mark}.\nOur conclusion is that you are a very bright person and so keep pushing.\nYour student ID is {Person.studentID}')
student1 = Student('Clark Kent',30,'AB1',[90,100,75,50,80])

message = 'Hi there,welcome to your student portal.The following tasks are available for you to do:\n1.View my grades \n2.See total score \n3.View average mark \n4.Read General remarks \n5.Add a new mark.'
print(message)
while True:
        try:
            select = int(input('What would you like to do today?'))

            if select == 1:
                print(student1.grades)
                break
            elif select == 2:
                print(f'Hi {student1.Name}, your total score is', student1.total_grade())
                break
            elif select == 3:
                print(f'Your average score is',student1.calculate_average())
                break
            elif select == 4:
                student1.display_info()
                break
            elif select == 5:
                student1.add_grade()
                break
            else:
                print('Please your entry is not available, check the above info and enter the right option.')
        except ValueError:
            print('Only numbers are allowed.Please enter a number to select an option')
        finally:
            print('Thank you for your time.')
