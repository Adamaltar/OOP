
# x = 42 # int
# y = 42.2 # float
# z = "42" # string

# Conversion functions: int(), str(), float()



# print("Hello World!")

# name = input("What is your name?")

# text_to_display = "Hello " + name

# print(text_to_display)

# logical operators: and (equivalent to && in C++), or (equivalent to || in C++)

# print("Hello and welcome to our awesome calculator!")

# repeat = "Yes"

# while repeat == "Yes":

#     first_number = input("Please enter the first number: ")
#     second_number = input("Please enter the second number: ")
#     operation = input("Please input the operation: ")

#     first_number_int = int(first_number)
#     second_number_int = int(second_number)

#     if operation == "+":
#         result = first_number_int + second_number_int
#         to_display = "The sum of the two numbers is " + str(result)
#     elif operation == "*":
#         result = first_number_int * second_number_int
#         to_display = "The product of the two numbers is " + str(result)
#     elif operation == "-":
#         result = first_number_int - second_number_int
#         to_display = "The difference of the two numbers is " + str(result)
#     elif operation == "/" and second_number_int != 0:
#         result = first_number_int / second_number_int
#         to_display = "The ratio of the two numbers is " + str(result)
#     else:
#         to_display = "The operation is not valid!"

#     print(to_display)

#     repeat = input("Do you want to continue? (Yes/No)")



# int, float, str, bool

# list

# empty_list = []

# my_list_of_numbers = [4, 1, -2, 5, 10, 2]

# print(empty_list)
# print(my_list_of_numbers)


# # len - returns the size of the list

# print(len(empty_list))
# print(len(my_list_of_numbers))

# #accessing elements

# print(my_list_of_numbers[2]) # prints the element on position 2, which is the third element of the list
# print(my_list_of_numbers[4]) # prints the element on position 4, which is the fifth element of the list
# print(my_list_of_numbers[len(my_list_of_numbers)-1]) # prints the last element of the list


n = int(input("How many numbers would you like to input? "))

numbers = [0] * n # initializes a list of n elements, all with the value 0

print(numbers)

index = 0

while index < len(numbers): # while index is still a valid index
    numbers[index] = int(input("Please enter the number on position " + str(index) + ": "))    
    index = index + 1

print(numbers)


# !!!! list traversal - looping through each element of the list:

# index = 0
# while index < len(numbers): # while index is still a valid index
#     # processing each element
#     index = index + 1 # move on to the next element

# traversal for printing:

index = 0
while index < len(numbers): # while index is still a valid index
    print(numbers[index]) # processing in this case represents printing
    index = index + 1 # move the index to the next element

# traversal for calculating the sum of the elements of the list

sum = 0
index = 0
while index < len(numbers): # while index is still a valid index
    sum = sum + numbers[index] # processing in this case represents adding each element to the sum
    index = index + 1 # move the index to the next element

print("The sum of the elements of the list is " + str(sum))

# traversal in reverse (from last element to first element)

# index = len(numbers) - 1 # index is set to the last position of the list

# while index >= 0: # when going in reverse, the last valid index is 0
#     # processing
#     index = index - 1

# traversal in reverse for displaying the numbers in reverse order

print("Elements in reverse order: ")
index = len(numbers) - 1 # index is set to the last position of the list

while index >= 0: # when going in reverse, the last valid index is 0
    print(numbers[index])
    index = index - 1

















































