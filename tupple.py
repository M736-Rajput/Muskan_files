users={
        "shivam":{"password":"1234","role":"admin"},
        "rahul":{"password":"pass","role":"student"}
}
username=input("enter username:")
password=input("enter password:")
if username in users:
    if users[username]["password"]==password:
        print("login successful✅")
        print("role:",users[username]["role"])
    else:
        print("wrong password❎")
else:
    print("user not found❎")