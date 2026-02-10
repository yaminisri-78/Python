# string is a data type used to store sequence of characters 
# strings are immutable we can't change after execution
#we can represent strings in 3 ways 

# 1. using double quotes " hello "

# 2. using single quotes ' hello '

# 3. using triple quotes """ hello """

# escape characters used to give spaceing inside a string e.g. \n \t

# string concatination using +
str1 = "Yamini"
str2 = "Sri"
print(str1 + " " + str2)

# finding length of string using len function
print(len(str1))
print(len(str2))

# len function calculate space also as a character
final_string = str1 + " " + str2
print(len(final_string))

# indexing -- finding the index of a character in a string index start from 0 and represented with []
str = "Yamini"
print(str[0])


# slicing -- accessing a part of string 
# representation str[star_value : end_value]
str = "Yamini Sri"
print(str[2:7])
print(str[:6]) # starts from 0 [0:6]
print(str[5:]) # ending [5:len(str)]

#reverse indexing or negative indexing starts from -1
print(str[-5:-1])

# String Functions
str = "i am learning python"
print(str.endswith("thon")) # checks weather str end with 'thon' or not and return true or false value

str = "i am learning python"
print(str.capitalize()) # used to captlize first element

str = "i am learning python"
print(str.replace("python","javascript")) # replaces old word with new word

str = "i am learning python"
print(str.find("o")) # returns the 1 index 1 occurance

str = "i am learning python"
print(str.count("am"))  # count the no.of occurance of substring

# programs on strings
# find length of user input string 
str = input("Enter a string ")
print("Length of your string is ", len(str))

# counting no.of occurences 
str = "I am yamini and I am learing python"
print(str.count("am"))