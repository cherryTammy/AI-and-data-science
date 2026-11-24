def intro(name):
  print("my name is",name)
user=input("enter your name: ")
intro(user)
 
#fuctorial
def recur_factorial(n):
    if n==1:
        return n
    else:
        return n*recur_factorial(n-1)
num = int(input("Enter a number: "))
 
if num <0:
   print("Sorry, functorial does not exist for negative numbers") 
elif num ==0:
    print("The factorial of 0 is 1") 
else:
    print("The factorial of", num,"is", recur_factorial(num))
    
#Calculator
def add(x,y):
    return x+y

def multiply(x,y):
    return x*y
    
def subtract(x,y):
    return x-y

def div(x,y):
    return x/y

num1=int(input("enter Number 1: "))
num2=int(input("enter number 2:"))

print("sum :",add(num1, num2))
print("difference :", subtract(num1,num2))
print("product :",multiply(num1,num2))
print("quotient :", div(num1,num2))
