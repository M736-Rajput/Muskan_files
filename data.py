# data stores in memory
volunteers={}
def register():
    vid=input("enter ID:")
    if vid in volunteers:
        print("volunteer already exists!")
        return
    name=input("enter name:")
    phone=input("enter phone:")
    volunteers[vid]={
        "name":name,
        "phone":phone,
        "activities":[]
    }
    print("Registered successfully")
def add_activity():
    vid=input("enter ID:")
    if vid in volunteers:
        act=input("enter activity:")
        volunteers[vid]["activities"].append(act)
        print("activity added")
    else:
        print("volunteer not found")
def search():
    vid=input("enter ID:")
    if vid in volunteers:
        v=volunteers[vid]
        print("\nName:",v["name"])
        print("Phone:",v["phone"])
        print("Activities:",v["activities"])
    else:
        print("not found")
def show_all():
    if not volunteers:
        print("no data available")
        return
    for vid,v in volunteers.items():
        print("\nID:",vid)
        print("Name:",v["name"])
        print("Phone:",v["phone"])
        print("Activities:",v["activities"])
def save_file():
    with open("data.txt","w")as f:
        for vid,v in volunteers.items():
            line=vid+","+v["name"]+","+v["phone"]+","+"|".join (v["activities"])+"\n"
            f.write(line)
        print("data saved")
def load_file():
    try:
        with open("data.txt","r")as f:
            for line in f:
                vid,name,phone,acts=line.strip().split(",")
                volunteers[vid]={
                "name":name,
                "phone":phone,
                "activities":acts.split("|")if acts
else[]
                }
    except:
        pass
load_file()
while True:
    print("\n===NGO volunteer tracker===")
    print("1.Register")
    print("2.Add activity")
    print("3.Search")
    print("4.Show all")
    print("5.Save data")
    print("6.Exit")
    ch=input("Enter choice:")
    if ch=="1":
        register()
    elif ch=="2":
        add_activity()
    elif ch=="3":
        search()
    elif ch=="4":
        show_all()
    elif ch=="5":
        save_file()
    elif ch=="6":
        save_file()
        print("exiting...")
        break
    else:
        print("invalid choice")