
import os
if not os.path.exists("users.txt"):
   open("users.txt","w").close()
while True:
   print("\n1.Register")
   print("2.Login")
   print("3.Search User")
   print("4.Update Password")
   print("5.Exit")
   ch=input("Enter choice:")
    #🔷REGISTER
   if ch=="1":
      user=input("Username:")
      pwd=input("Password:")
        
      found=False
      with open("users.txt","r")as f:
         for line in f:
            data=line.strip().split(",")
            if len(data)>=2 and user==data[0]:
               found=True
               break
            
      if found:
         print("user exists")
      else:
         with open("users.txt","a")as f:
            f.write(user+","+pwd+"\n")
         print("registered successfully")
    #🔷LOGIN
   elif ch=="2":
      user=input("Username:")
      pwd=input("Password:")
        
      found=False
      with open("users.txt","r")as f:
         for line in f:
            data=line.strip().split(",")
            if len(data)>=2 and user==data[0]and pwd==data[1]:
               print("Login Successful✅")
               found=True
               break
            
      if not found:
         print("Invalid Login❎")
    #🔷SEARCH
   elif ch=="3":
      user=input("enter username to search:")
      found=False
      with open("users.txt","r")as f:
         for line in f:
            data=line.strip().split(",")
            if len(data)>=2 and user==data[0]:
               print("User found")
               print("Username",data[0])
               found=True
               break
             
      if  not found:
         print("User not Found")
                 #🔷UPDATE PASSWORD
   elif ch=="4":
      user=input("enter username:")
      new_pwd=input("Enter new password:")
      with open("users.txt","r")as f:
         lines=f.readlines()
         found=False
      with open("users.txt","w")as f:
             
         for line in lines:
            data=line.strip().split(",")
            if len(data)>=2 and user==data[0]:
              
               f.write(user+","+new_pwd+"\n")
               print("password update")
               found=True
            else:
               f.write(line)
      if not found:
         print("user not found")
    
   elif ch=="5":
      print("Program closed")
      break
   else:
      print("INVALID CHOICE")
                 
                                              