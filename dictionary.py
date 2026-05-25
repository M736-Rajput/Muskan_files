students={}
while True:
        print("\n 1.Add Student 2.Add Marks 3.View 4.Topper 5.Exit") 
        choice=input("enter choice:")

        if choice=="1":
                roll=input("enter roll no:")
                
                if roll in students:
                    print("Student already exists!")
                else:
                    name=input("enter name:")
                    age=int(input("enter age:"))
                    course=input("enter course:")

                    students[roll]={
                          "name":name,
                          "age":age,
                          "course":course,
                          "marks":{}
                    }
                    print("student added!")
        elif choice=="2":
              roll=input("enter roll no:")

              if roll in students:
                    subject=input("enter subject:")
                    marks=int(input("enter marks:"))

                    students[roll]["marks"][subject]=marks
                    print("marks added!")
              else:
                    print("student not found!")
        elif choice=="3":
              roll=input("enter roll no:")
              if roll in students:
                    print(students[roll])
              else:
                    print("student not found!")
        elif choice=="4":
              max_total=0
              topper=""
              for roll in students:
                        total=sum(students[roll]["marks"].values())
              if total>max_total:
                        max_total=total
                        topper=students[roll]["name"]
                        print("Topper:",topper,"|Marks:",max_total)
        elif choice=="5":
         break
        else:
         print("invalid")
