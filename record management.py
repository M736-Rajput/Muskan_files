while True:
    print("\nstudent record management")
    print("1.add student")
    print("2.view student")
    print("3.search student")
    print("4.number update")
    print("5.percent")
    print("6.exit")
    ch=input("enter choice:")
    if ch=="1":
        student=input("enter student name:")
   
        found=False
        try:
            with open("student.txt")
        subjects=["maths","science","sst","hindi"]
        marks_list=[]
        for sub in subjects:
            m=float(input("enter marks:"))
            marks_list.append(m)
        with open("student.txt","a")as r:
            r.write("student+","+m+"\n")
        print("marks add successfully")
        with open("student.txt","r")as r:
            for line in r:
                data=line.strip().split(",")
                if len(data)>=2 and student==data[0]:
                    found=True
                    break
            if found:
                print("student already exists")
            else:
                with open("student.txt",'a')as r:
                    r.write(student+","+m+"\n")
                print("add successfully")
    elif ch=="2":
        student=input("enter view to student:")
        found=False
        with open("student.txt","r")as r:
            for line in r:
                data=line.strip().split(",")
                if len(data)>=2 and student==data[0]:
                    print("student found")
                    print("student",data[0])
                    found=True
                    break
       
            
        if not found:
            print("invalid login")
            
    elif ch=="3":
        student=input("enter studentname to search:")
        found=False
        with open("student.txt","r")as r:
            for line in r:
                data=line.strip().split(",")
                if len(data)>=2 and student==data[0]:
                    print("student found")
                    print("student",data[0])
                    found=True
                    break
             
        if  not found:
            print("student not Found")     
    elif ch=="4":
        student=input("enter student name:")
        number_update=input("enter number for update:")
        with open("student.txt","r")as r:
            lines=r.readliness()
        found=False
        with open("student.txt","w")as r:
            for line in lines:
                data=line.strip().split(",")
                if len(data)>=2 and student==data[0]:
                    r.write(student+","+number_update+"\n")
                    print("update number")
                    found=True
                else:
                    r.write(line)
                if not found:
                    print("student not found")
    elif ch=="5":
        student=input("enter student name:")
        found=False
        with open("student.txt","r")as r:
            for line in r:
                data=line.strip().split(",")
                if len(data)>=2 and student==data[0]:
                    print("student found")
                    print("student",data[0])
                    found=True
                    break     
        total=sum(marks_list)
        percent=total/400*100
        with open("student.txt","r")as r:
            for line in lines:
                data=line.strip().split(",")
                if len(data)>=2 and student==data[0]:
                    r.write(student+","+percent+"\n")
                    print("percent")
                    found=True
                    
    elif ch=="6":
        print("program closed")
        break 
    else:
        print("invalid choice")         
    
