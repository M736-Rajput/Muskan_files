
users=[ 
     ["nishi","n@34"],
     ["mahi","m@5"],
     ["neha","n@78"],
     ["nobi","m@79 "]
 ]
max_attempts=5
attempts=0
while attempts<max_attempts:
    username=input("enter username ")
    password=input("enter password ")
    login_success=False
    for user in users:
        if user[0]==username and user[1]==password:
            login_success=True                                                                                                                                                
            break
    if login_success:
        print("login sucessful, welcome",username)
        break
    else:
        attempts+=1
        print("Invalid username or password")
        print("Attempts fails , remaining: ",max_attempts-attempts)
    if attempts==max_attempts:
        print("account locked")