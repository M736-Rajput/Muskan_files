# def hello(a):
#     return "anurag"+a  DEFAULT ARGUMENT
# print(hello("star"))

# def ff():
#     print("hello")
# ff()
# def add(a,b):
#     return a+b,a-b,a*b,b/a      POSITINAL ARGUMENT
# print(add(2,3))
# def greet(name="guest"):      KEYWORD ARGUMENT
#     return "hello " +name
# # print(greet())
# print(greet("shivam"))
def input_data():
    return int(input("enter no."))
def process(n):
    return n+n,n*n
def output(result):
    print(result)                         
n=input_data()
r=process(n)
output(r)
    