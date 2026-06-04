#print("Hello World"); print("I am learning"); print("I am saving the Lines")
"""
print("Hello" , end= " ")
print("World")
"""
#Global Variables
"""
num1=20

def add(b):
     global num1
     num1=29

     return num1+ b
     
result=add(10)
print(result)
"""

#force Data-type input
"""
def Check():
    x=int(input("Enter a Number \n"))
    if type(x)==int:
        print(x)
    else:
        print("Please enter a valid integer")
Check()
"""

#1.Positive or Negative
"""
x=int(input("Enter a number \n"))

if(x==0):
    print("0 is neither Positive nor Negative")
elif(x<0):
    print("Number is Negative")

else:
     print("Number is Positive")

"""
#LArgest of three numbers
"""
x=int(input("Enter First Number \n"))
y=int(input("Enter Second Number\n"))

def check(x, y, z):

    if x >= y and x >= z:
        return x

    elif y >= x and y >= z:
        return y

    else:
        return z

res = check(23, 45, 12)
print("Largest number:", res)
"""

#Divisible by 3 and 5
"""
x=int(input("Enter a Number "))

def Check(num):
    if(num% 3 ==0 and num%5 ==0):
        print("Number is divisible by both 3 and 5")
    
    else:
        print('number  is not divisible by both 3 and 5')
Check(8)
"""
#Printing numbers by using range
"""
for i in range(1,11):
    print(i)

"""
#even numbers from 1 to 20 using range
"""
for a in range(2,21,2):
    print(a)
"""

#count of even numbers between 1 to 20
"""
num=20
i=2
count=0
while(i<21):
    cnt=i%2==0
    count=count+cnt
    i+=1
print(count)"""

#sum of given number
"""
num=20
i=5
total=0
while(i<num):
    total=total+i
    i +=1
print(total)"""

#divisible count by 3
"""
num = 50
i = 1
count = 0

while i <= num:
    
    if i % 3 == 0:
        count += 1

    i += 1

print("Count:", count)
"""
"""
print("We are the so-called \"Vikings\" from the north.")
print("I am the so called \"Developer\" of this team ")
print("I was the \"Tester\" in Tieto")
"""

#Basic Inheritance
"""
class Base():
    def Base(self):
        print ("Base class")
class Derived(Base):
    def Derived():
        print("Derived Class")
d1=Derived()
d1.Base()

"""
class Vehicle:
    def __init__(self):
        pass
    def start(self):
        print("Vehicle Started")
    def stop(self):
        print("Vehicle stopped")

class Cycle(Vehicle):
    def __init__(self):
        super().__init__()
    def move(self):
        print("Cycle moved")
    def stop_move(self):
        print("Cycle Stopped moving")
    def start(self):
        self.move()
    def stop(self):
        self.stop_move()

class Bike(Vehicle):
    def __init__(self):
        super().__init__()
    def startEngine(self):
        print("Bike Engine Started")
    def stopEngine(self):
        print("Bike Engine Stopped")
    def start(self):
        self.startEngine()
    def stop(self):
        self.stopEngine()
b=Bike()
b.start()
b.stop()