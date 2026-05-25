import os
file="stdd.txt"
if not os.path.exists(file):
    open(file,"w").close()

while True:
    print("\n1.add student")
    print("2.view students")
    print("3.search")
    print("4.update")
    print("5.delete")
    print("6.exit")
    ch=input("enter choice:")
    # add
    if ch=="1":
        name=input("Enter name:")
        m=int(input("Maths:"))
        s=int(input("Science:"))
        e=int(input("English:"))

        with open(file,"a")as f:
            f.write(f"{name};{m},{s},{e}\n")
        print("student added")
        # view
    elif ch=="2":
        with open(file,"r")as f:
            print(f.read())
        # search
    elif ch=="3":
        name=input("enter name:")
        found=False
        with open(file,"r")as f:
            for line in f:
                data=line.strip().split(",")
                if len(data)==6 and data[0]==name:
                    print("Found")
                    print("Name:",data[0])
                    print("marks:",data[1:])
                    found=True
                    break
        if not found:
            print("not found")
                    #  update
    elif ch=="4":
        name=input("enter name:")
        with open(file,"w")as f:
            for line in lines:
                data=line.strip().split(",")
                if len(data)==6 and data[0]==name:
                    m=int(input("New maths:"))
                    s=int(input("New science:"))
                    e=int(input("new english:"))
                    f.write(f"{name},{m},{s},{e}\n")
                    found=True
                else:
                    f.write(line)
        if found:
            print("update")
        else:
            print("Not found")
            # delete
    elif ch=="5":
        name=input("enter name:")
        with open(file,"r")as f:
            lines=f.readlines()
        found=False
        with open(file,"w")as f:
            for line in lines:
                data=line.strip().split(",")
                if len(data)==6 and data[0]==name:
                    found=True
                else:
                    f.write(line)
        if found:
            print("deleted")
        else:
            print("not found")
            # exit
    elif ch=="7":
        print("program closed")
        break
    else:
        print("invalid choice")
