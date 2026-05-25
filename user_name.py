while True:
 user_list= ['mahi','nikita','payal','suman']
 password_list=['123','678','000','111']
 username=input("enter username")

 if username in user_list:
     print("user found")
 else:
     print("user not found")
     password=input("enter password")
     if password in password_list:
         print("login succesful")  
     else:
        print("error")  

