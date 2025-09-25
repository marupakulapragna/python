def greet():
    print("welcome to python functions!")
greet()

def greet_user(name):
    print("hello,",name)
greet_user("hero")

def add(a,b):
    print("sum is:",a+b)
add(5,10)

def introduce(name,age):
    print(f"my name is {name} and i am {age} years old")
introduce(age=29,name="hero")

def greet(name = "guest"):
    print("hello,",name)
greet()
greet("ram")


x = 100
def func():
    #local variable
    y=50
    print("Inside function,x=",x)
    print("Inside function,y =",y)
func()
print("outside function,x=",x)
