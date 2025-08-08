# function taking two inputs -> only integers
# if both inputs are equal
# return 3 times their sum
# if they are not equal
# return the sum of two inputs

# num_1 = int(input("Enter the first number"))
# num_2 =int(input("Enter the second number"))

# def func(num_1, num_2):
#     if(num_1 == num_2):
#         return(3 * (num_1 + num_2))
#     else:
#         return(num_1 + num_2)
    
# result = func(num_1,num_2)
# print(result) 


# function taking 5 numbers as input -> either int or float
# function should compare the numbers and return the 
# biggest/max number

# input: 5 numbers 
# either int or float
# Assuming number at index 0 is biggest number and
# keeping it in avariable max.
# comparing it with other numbers
# if the other number is bigger then i am moving that
#number to max
# I need to iterate this for all the numbers
# finally print the maxvariable

# input_list = [12,45,34,8,0]

# max = input_list[0] #12

# i =1

# while(i<5):
#     print('max', max)
#     print(input_list[i])
#     if(max < input_list[i]): #12>45
#         max = input_list[i] # max = 45
#     i = i + 1 # i=2


# print(f'Max no: {max}')



input_string = "hello"

count = 0

for letter in input_string:
    if(letter in ['a','e','i','o','u']):
        count = count + 1

print(count)

