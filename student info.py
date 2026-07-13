# student infobot   (python console application )

# duration :-[june  2025 to july 2025]

# key highlites:-
# --> 25 built function  and concepts:-
#--> user defined functions
#--> implemeting  fillering & analytics
#--> strong control flow & input handling 


# uses of title:- real time
#--> adding the student details:-
#--> modifiing infobot
#--> detete data
#--> searching
#-->filtering by marks
#--> generating basic report:-



# concepts used:-

# all data tupes  (int,float,complex,str,list,tuple,range,dist,set,bytes,memoryview,none type, bool)

# operator:-
# arithmetic, relational , logical, bitwise, memebership ,identity 


# function 
#print input()


#all major belt function methods   ( pre_define functions)

 # flow controls (if, elif ,else ,loops )


# user define functons  (return type)


#   features

#1, add student details
#2.display all students
#3.search by rool no
# 4.update student info
# 5.delete student info 
# 6.filler students by marks
# 7.topper details
#8 exit


# design:-
#list ,dist, str, list of dicts



# how to use map:-

# marks=["90","80","75"]
# l=list(map(int,marks))
# print(l)
# print(marks)




#  adavntages


#--> saves time 
#--> quick access to student information 
#--> reduces manual work 
#-->  improves communication between students and insitution 




print ("Title Name:- Student Info Bot")
print("______________________________")
students=[]
def add_student():
    print("***students details***")
    print("--------------------------------")
    roll=int(input("Enter roll no:-"))
    name=input("Enter Name:-")
    branch=input("Enter branch:-")
    marks=input("Enter 3 subject marks separated by space :-").split()
    marks=list(map(int,marks))
    email=input("Enter Email:-")
    student={"roll":roll,"name":name,"branch":branch,"marks":marks,"email":email}
    students.append(student)
    print("student added successfully!\n")
def display_all():
    if not students:
        print("no student records avilable.\n")
        return
    for student in students:
        print("-" * 40) 
        print(f"roll no  :-  {student['roll']}")
        print(f"name     :-  {student['name']}")
        print(f"branch   :-  {student['branch']}")
        print(f"marks    :-  {student['marks']}")
        print(f"email    :- {student['email']}")
        print(f"total    :-  {sum(student['marks'])}")
        print(f"average  :-  {sum(student['marks'])/len(student['marks']):2f}")
    print()  


def search_student():
    rno=int(input("Enter roll no to search:-"))
    for student in students:
        if student['roll']==rno:
            print(f"\n student found :{student}\n")
            return
    print("student not found.\n") 


def update_student():
    rno=int(input("Enter roll no to update"))
    for student in students:
        if student ['roll']==rno:
            print("what do you want to update?")
            print("1,name\n2.branch\n3.marks\n4.email")
            choice=input("Enter choice:-")
            if choice=="1":
                student["name"]=input("enter new name:-")
            elif choice=="2":
                student["branch"]=input("enter new branch:-")
            elif choice=="3":
                marks=input("Enter 3 new marks:-").split()
                student["marks"]=list(map(int,marks))
            elif choice=="4":
                student["email"]=input("enter new email:-") 
            else:print("invalid choice!")
            print("update successful!\n")

            return
    print("student not found\n")

def delete_student(): 
    rno=int(input("Enter Roll no to delete:-"))
    global students
    original_length=len(students)
    students=[s for s in students if s["roll"] !=rno]
    if len(students)<original_length:
        print("student deleted successful.\n")
    else:
        print("student not found.\n")


def filter_by_marks():
    threshold=int(input("Enter mark threshold (total):-"))
    print(f"\n students scoring above {threshold}:-")
    for student in students:
        total=sum(student["marks"])
        if total >=threshold:
            print(f"{student['name']} | total:{total}")
    print()

def show_topper():
    if not students:
        print("no student records.\n")
        return
    topper=max(students,key=lambda s:sum(s["marks"]))
    print(f"\n topper is : {topper["name"]} with total {sum(topper['marks'])} \n") 

def menu():
    while True:
        print("==== student infobot ====")
        print("1.add student")
        print("2.Display all students")
        print("3.search by roll no")
        print("4. update student")
        print("5.delete student")
        print("6.Filter by total marks")
        print("7.show topper")
        print("8.Exit")
        choice=input("enter your choice=")
         

        if choice=="1":
            add_student()
        elif choice=="2":
            display_all()
        elif choice=="3":
           search_student()
        elif choice=="4":
            update_student()
        elif choice=="5":
            delete_student()
        elif choice=="6":
            filter_by_marks() 
        elif choice=="7":
            show_topper()
        elif choice=="8":
            print("Exiting... Thank you")
            break
        else:
            print("Invalid choice. try again .\n")

menu()



                              
                   


                 


