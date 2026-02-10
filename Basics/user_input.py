# taking the user input by using input statement

name = input("Enter Your Name: ")
print("Welcome ", name)

# python intrepreter always takes the user input as string
age = input("Enter age")
print(type(age), age)

# to make the interpreter to take input as int or float we must give the int or float along with input statement
age = int(input("Enter your Age")) 
print(type(age), age)

grade = float(input("Enter your grade"))
print(type(grade), grade)