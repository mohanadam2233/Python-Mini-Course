def greeting(name):
    return f"Hello, {name}!"    
print(greeting("Mohamed Adam Ahmed"))

def add(a,b):
    return a+b  
print(add(5,10))



def sum(*numbers):
    total=0
    for number in numbers:
        total+=number
    return total    
print(sum(1,2,3,4,5))
# or print(sum([10,20,30])) not using *

def  getname(**person):
    return f"{person['first_name']} {person['last_name']}"  
print(getname(first_name="Mohamed",last_name="Adam"))


def data(**info):
    for key,value in info.items():
        print(f"{key}:{value}")         
data(name="Mohamed Adam",age=23,country="Somalia")          