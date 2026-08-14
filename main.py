import json
from abc import ABC,abstractmethod
from pathlib import Path

database="school_data.json"
data={"students" : [],"teachers" : []}

if Path(database).exists():
    with open(database,'r') as f:
        content = f.read()
        if content:
            data=json.loads(content)

def save():
     with open(database,"w") as f:
          json.dump(data,f,indent=4)

class Persons(ABC):

    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def register(self):
            pass

    @abstractmethod
    def show_details(self):
            pass

    @staticmethod
    def validate_email(email):
         if "@" in email and "." in email:
              return True
         else:
              return False
    

class Student(Persons):

     def get_roles(self):
          return "student"
     def register(self):
          name = input("tell your name:-")
          age = int(input("tell your age:-"))
          email = input("tell your email:-")
          roll_no = input("tell your roll number:-")

          if not Persons.validate_email(email):
               print("invalid Email")
               return

          for i in data['students']:
               if i['roll_no'] == roll_no:
                    print("student already exist")
                    return

          data['students'].append({
               "name" : name,
               "age" : age,
               "email" : email,
               "roll_no":roll_no,
               "grades": {}
          })
          save()
          print(f"Student {name} registered")

     def show_details(self):
          roll_no = input("tell your roll number:-")
          for i in data['students']:
               if i['roll_no'] == roll_no:
                    print(f"Name: {i['name']}")
                    print(f"Age: {i['age']}")
                    print(f"Email: {i['email']}")
                    print(f"Roll Number: {i['roll_no']}")
                    print(f"Grades: {i['grades']}")
                    return
          print("student not found")

     def add_grades(self):
          roll_no = input("tell your roll number:-")
          subject = input("tell your subject:-")
          marks = float(input("tell your marks:-"))

          for i in data['students']:
               if i['roll_no'] == roll_no:
                    i['grades'][subject] = marks
                    save()
                    print("grade added successfully")
                    return
               print("student not found")

class Teacher(Persons):
     def get_roles(self):
          return "teacher"
     
     def register(self):
               name = input("tell your name:-")
               age = int(input("tell your age:-"))
               email = input("tell your email:-")
               subject = input("tell your subject:-")
               emp_id = input("tell your employee ID:-")

               if not Persons.validate_email(email):
                 print("invalid Email")
                 return
               
               for i in data['teachers']:
                    if i['emp_id'] == emp_id:
                         print("teacher already exist")
                         return

               data['teachers'].append({
                              "name" : name,
                              "age" : age,
                              "email" : email,
                              "subject":subject,
                              "emp_id":emp_id,
                              "grades": {}
                         })
               save()
               print(f"Teacher {name} registered")

     def show_details(self):
               emp_id = input("tell your employee ID:-")
               for i in data['teachers']:
                    if i['emp_id'] == emp_id:
                         print(f"Name: {i['name']}")
                         print(f"Age: {i['age']}")
                         print(f"Email: {i['email']}")
                         print(f"Subject: {i['subject']}")
                         print(f"Employee ID: {i['emp_id']}")
                         return
               print("teacher not found")

stud = Student()
tech = Teacher()
        
print("press 1 to register a student")
print("press 2 to register a teacher")
print("press 3 to add grades")
print("press 4 to show a student detail")
print("press 5 to show a teacher detail")

choice=int(input("please tell your choice :-"))

if choice == 1:
    stud.register()
elif choice == 2:
    tech.register()
elif choice == 3:
    stud.add_grades()
elif choice == 4:
    stud.show_details()
elif choice == 5:
    tech.show_details()