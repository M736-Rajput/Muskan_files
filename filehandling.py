# while True:
#         print("1:student add:")
#         print("2:view std")
#         choice=input("enter choice")
#         if choice=="1":
#             name=input("enter name")
#             with open("student.txt","a")as f:
#                 f.write(name+"\n")
#         elif choice=="2":
#             with open("student.txt","r")as f:
#                 print(f.read())
#         else:
#             break
while True:
    print("\n1.Add Data\n2.View Data\n3.Search Data\n4.Exit")
    ch=input("enter choice:")
    if ch=="1":
        data=input("enter data:")
        with open("file.txt","a") as f:
         f.write(data+"\n")
    elif ch=="2":
      try:
         with open ("file.txt","r")as f:
            print(f.read())
      except:
            print("No file Found!")
    elif ch=="3":
         word=input("enter word to search:")
         found=False
         with open("file.txt","r")as f:
            for line in f:
               if word in line:
                  print("Found:",line)
            found=True
         if not found:
            print("Not Found!")
    else:
     break
            