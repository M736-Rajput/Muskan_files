
teacher_list=['madhu','neha']
password=['7','6']
while True:
    print("\nSTUDENT MANAGEMENT PROJRCT")
    

    teacher_list=input("enter teacher:")
    teacher_password = input("Enter your password:")
    if teacher_password in password:
        print("correct Password, welcome in school.")
        
        print("student name:")
        std=input("enter student name:")
        cls=input("enter student class:")
        sect=input("enter student section:")
        print("submit,wlcm in schl:")
    else:
         print("teacher not found:")
         break