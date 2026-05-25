# class Muskan:
#     name="Aman"
#     age=22
# s1=Muskan()
# print(s1.name)

# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# s1=Student("Muskan",88)
# print(s1.name)

# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def introduce(self):
#         print("My name is",self.name)
#         print("My age is",self.age)
# s1=Student("Muskan",19)
# s1.introduce()

# import keyword
# print(keyword.kwlist)
#name   ---> public
#_name  ---> protected
#__name ---> private


# ENCAPSULATION COVERING

# class bank:
#     def __init__(self):
#         self.__balance=0
#     def depo(self,amount):
#         if amount>0:
#             self.__balance+=amount
#     def withdraw(self,amount):
#         if amount>0 and amount<=self.__balance:
#             self.__balance-=amount
#     def get_bal(self):
#         return self.__balance
# b=bank()
# b.depo(2000)
# print(b.get_bal())

# b.withdraw(500)
# print(b.get_bal())

# print(end="\n\n")
# print(b.__dict__)

# print(bank.__dict__)

# class ATM:
#     def __init__(self):
#         self.__pin=1234

#     def check_pin(self,pin):
#         if pin==self.__pin:
#             return"Access Granted"
#         else:
#             return "wrong PIN"
# a=ATM()
# print(a.check_pin(1234) 






