# n = int(input("How many numbers would you like to input? "))

# numbers = [0] * n # initializes a list of n elements, all with the value 0

# print(numbers)

# index = 0

# while index < len(numbers): # while index is still a valid index
#     numbers[index] = int(input("Please enter the number on position " + str(index) + ": "))    
#     index = index + 1

# print(numbers)


# for statement


names = ["John", "Peter", "Mary", "Mike", "Lilly"]


for name in names:    
    print(name)


# list(range(n)) -> [0,1,2,3,..,n-1]

print(list(range(7)))

# list(range(k,n)) -> [k,k+1,k+2,..,n-1]

print(list(range(3,7)))

# list(range(k,n,step)) -> [k,k+step,k+2*step,..,k+r*step (where (k+(r+1)*step > n-1))]


print(list(range(3,21,5)))

# traversal of a list with indexes, using for

for index in range(len(names)):        
    print(names[index])


# accessing the elements in steps of two
print("Traversal in steps of two: ")
for index in range(0,len(names),2):        
    print(names[index])


# In Python, a list is an iterable

# An iterable is a data type that provides multiple elements

# For any iterable, we can use the for statement to access each element

# A string is also an iterable where each element is a character inside the String

# In Python, a string behaves very similarly to a list, in which each element is a character



text = "How are you?"

print("Accessing each character of a string: ") # traversal of a string
for character in text:
    print(character)

# each character in a string has an index which we can use to access it

# the first character of a string is on position 0
# last character of a string is on position len() = 1


print("-------------------")
print(text[0]) # prints the first character of the text
print(text[len(text) - 1]) # prints the last character of the text

# traversal of a string using indexes
# if we want the print function to not add a new line after the print, we can use the end argument
for index in range(len(text)):
    print(text[index], end="-")


# in operator

# the in operator checks whether an element is part of an iterable

print()
print("The in operator")

name = input("Please enter a name: ")

if name in names:
    print("The name is part of the list")
else:
    print("The name is not part of the list")

# for strings, the in operator checks whether a string is part of another string

print("The in operator for strings: ")


text_1 = "We are learning Python"
text_2 = input("Please enter a word: ")

if text_2 in text_1:
    print("The word is part of the text")
else:
    print("The word is not part of the text")


# the in operator returns a boolean value - True or False

# FUNCTIONS 
# in order to create a function, we use the def keyword, followed by the name of the function and the list of parameters
# if the function should return a value, we use the "return" keyword



first_text = "Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make a type specimen book. It has survived not only five centuries, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop publishing software like Aldus PageMaker including versions of Lorem Ipsum."

second_text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."


# instead of spaces, we want the words connected with hyphens (-)



#Function definition
def change_spaces_to_hyphens(text):
    new_text = ""
    for character in text:
        if character == " ":
            new_text = new_text + "-"
        else:
            new_text = new_text + character

    print(new_text)


#Function call

change_spaces_to_hyphens(first_text) # calling the function for first_text

change_spaces_to_hyphens(second_text) # calling the function for second_text




























