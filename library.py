
book_name={
    "d":"3",
    "r":"6",
    "k":"9"
}

while True:
    print("--LIBRARY MANAGEMENT---")

    name=input("enter book name")
    ser=input("enter book serial number")

    if name in book_name and book_name[name]==ser:
        print("correct")

        std=input("enter student name")
        issue=input("enter book issues date")
        ret=input("enter return date")

        print("book issues susscesfully")
    else:
        print("❎not issues")
        break