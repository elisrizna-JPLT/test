#Greet the User
#Ask the user for their name and print a greeting message.

user_name = input("Hello! What is your name?")
greeting = print("Hello",user_name, "Nice to meet you. Wish you have a lovely day.")

#Add Two Numbers
#Ask the user for two numbers and print their sum.

a = int(input("Insert first number : "))
b = int(input ("Insert second number : "))
sum = a + b
sum = print(f"The sum of {a} and {b} is {sum}")

#Subtract two numbers
#Ask the user for two numbers and print the result of subtracting the second from the first.
difference = a - b
difference = print(f"The difference of {a} and {b} is {difference}")


#Multiply Two Numbers
#Ask the user for two numbers and print their product.
product = a*b
product = print(f"The product of {a} and {b} is {product}")

#Divide Two Numbers
#Ask the user for two numbers and print the result of dividing the first by the second.
quotent = a/b
quotent = print(f"The quotent is {quotent}")

#Calculate Area of a Rectangle
#Ask for width and height, then print the area.
height = int(input("Height of Rectangle:"))
width = int(input("Width of Rectangle:"))
area_rectangle = print("The area of rectangle is", height * width)



#Convert Celsius to Fahrenheit
#Ask for a temperature in Celsius and convert it to Fahrenheit using the formula:
#Fahrenheit = (Celsius x 9/5) + 32
celsius = float(input("Insert temperature in celsius:"))
fahrenheit = (celsius * 9/5) + 32
fahrenheit = print("The temperature in Fahrenheit is" , fahrenheit)

                

#Simple Interest Calculator
#Ask for principal, rate, and time, then calculate simple interest:
#Interest = (Principal x Rate x Time) / 100
principal = float(input("Principal: "))
rate = float(input("Rate of interest: "))
time = float(input("Time: "))
interest = (principal * rate * time)/ 100
interest = print("Interest = ", interest)
        
#Calculate the Square of a Number
#Ask for a number and print its square.
number = float(input("Insert a number: "))
square = number ** 2
square = print(f"The square of {number} is {square}")

#Calculate the cube of a Number
#Ask for a number and print its cube
cube = number ** 3
cube = print(f"The cube of {number} is {cube}")


#Calculate the Average of Three Numbers
#Ask for three numbers and print their average.
#Remember that an average is the sum of all the numbers divided by how many there are.
a = int(input("Insert first number: "))
b = int(input("Insert second number: "))
c = int(input("Insert third numebr: "))
average = (a+b+c) / 3
average = print("The average is", average)


#Swap Two Variables
#Ask for two values and swap them using a third
a = input("Enter the first value: ")
b = input("Enter the second value: ")

third = a
a = b
b = third
print(f"After swapping: a = {a}, b = {b}")
      
