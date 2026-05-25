attendance={}
def load_data():
    try:
        with open("attendance.txt","r")as f:
            for line in f:
                vid,name,date,status=line.strip().split(",")
                if vid not in attendance:
                    attendance[vid]={"name":name,"records":{}}
                    attendance[vid]["records"][date]=status
    except:
        pass
def save_data():
    with open("attendance.txt","w")as f:
        for vid,data in attendance.items():
            for date,status in data["records"].items():
                line=vid+","+data["name"]+","+date+","+status+"\n"
                f.write(line)
        print("Data Saved")
def register():
    vid=input("enter ID:")
    if vid in attendance:
        print("already exists!")
        return
    name=input("enter name:")
    attendance[vid]={
        "name":name,
        "records":{}
    }
    print("Registered")        
def mark_attendance():
    date=input("enter data(DD-MM-YYYY):")
    for vid,data in attendance.items():
        print(f"\n{vid}-{data['name']}")
        status=input("Present(P)/Absent(A):").upper()
        if status not in["P","A"]:
            print("Invalid! Marked Absent")
            status="A"
            data["records"][date]=status
        print("Attendance Marked")
def show_report():
    vid=input("Enter ID:")
    if vid in attendance:
        data=attendance[vid]
        print("\nName:",data["name"])
        for date,status in data["records"].items():
            print(date,":",status)
        else:
            print("Not Found")
def full_report():
    for vid,data in attendance.items():
        print("\nID:",vid,"|Name:",data["name"])
        print("Records:",data["records"])
load_data()
while True:
    print("\nATTENDANCE SYSTEM")
    print("1.Register")
    print("2.Mark Attendance")
    print("3.Show Individual Report")
    print("4.Full Report")
    print("5.Save & Exit")
    ch=input("enter choice:")
    if ch=="1":
        register()
    elif ch=="2":
        mark_attendance()
    elif ch=="3":
        show_report()
    elif ch=="4":
        full_report()
    elif ch=="5":
        save_data()
        print("Exiting...")
        break
    else:
        print("Invalid choice")