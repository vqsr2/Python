students={}
def add_student():
    student_id = input("enter student ID: ")
    name = input("enter student name: ") 
    grade = float(input("enter student grade: "))  
    students[student_id]={  
        "name": name,
        "grade": grade}
    print("student added")

def show_students():
    for studentId, info in students.items():
        print("ID",studentId)
        print("name",info["name"])

def search_student():
        student_id = input("enter student ID")
        if student_id in students:
            print("ID",student_id)
            print("name",students[student_id]["name"])
            print("grade",students[student_id]["grade"])
        else:
            print("student not found")

def delete_student():
                sum=0
                for student in students:
                    sum = sum + students[student]["grade"]
                    average = sum / len(students)
                    print("average grade =",average)
def update_grade():
        student_id = input("enter student ID to update grade: ")
        if student_id in students:
            new_grade = float(input("enter new grade: "))
            students[student_id]["grade"] = new_grade
            print("grade updated")
        else:
            print("student not found")
def average_grade():
        if len(students) == 0:
            print("no students in the system")
            return
        sum=0
        for student in students:
            sum = sum + students[student]["grade"]
        average = sum / len(students)
        print("average grade =",average)                                

def best_student():
                best_grade =0
                for student_id, info in students.items():
                    if info["grade"] > best_grade:
                        best_grade = info["grade"]
                        Id = student_id
                        print("id",Id)
                        print("name", students[Id]["name"])
                        print("grade",students[Id]["grade"])

def worst_student():
       worst_student =0
       for student_id, info in students.items():
              if info["grade"] < worst_grade:
                     worst_grade = info["grade"]
                     Id = student_id
                     print("id",Id)
                     print("name", students[Id]["name"])
                     print("grade", students[Id]["grade"])
def total_students():
       print(len(students))

def passed_student():
       for ID, info in students.items():
              if info["grade"] >= 60:
                     print(ID, info["name"], info["grade"])       

def failed_students():
       for ID, info in students.items():
              if info["grade"] < 60:
                     print(ID, info["name"],info["grade"])
while True:
       print("1/add student")
       print("2/ show all students")
       print("3/search for student")
       print("4/ update student grade")
       print("5/ delete student")
       print("6/average grade")
       print("7/best student")
       print("8/worst student")
       print("9/total number of students")
       print("10/passed student")
       print("11/failed student")
       print("12/ EXIT")
       choice = int(input("enter your choice"))

       if choice ==1:
              add_student()
              input("\nPress Enter to continue...")
       elif choice ==2:
              show_students()
              input("\nPress Enter to continue...")
       elif choice ==3:
              search_student()
              input("\nPress Enter to continue...")
       elif choice ==4:
              update_grade()
              input("\nPress Enter to continue...")
       elif choice ==5:
              delete_student()
              input("\nPress Enter to continue...")
       elif choice ==6:
              average_grade()
              input("\nPress Enter to continue...")
       elif choice ==7:
              best_student()
              input("\nPress Enter to continue...")
       elif choice ==8:
              worst_student()
              input("\nPress Enter to continue...")
       elif choice ==9:
              total_students()
              input("\nPress Enter to continue...")
       elif choice ==10:
              passed_student()
              input("\nPress Enter to continue...")
       elif choice ==11:
              failed_students()
              input("\nPress Enter to continue...")       
       elif choice ==12:
              break
       else:
              print("invalid choice")              
                                  
                                                                                               