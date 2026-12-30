# Program 1 :  Create a function that accepts employee details using **kwargs.

# def employee(**kwargs):
    
#     for key,value in kwargs.items() :
        
#         print(key ,":", value)
        
        
# employee(
#     name = "vishal",
#     Age = 23,
#     city = "indore"
# )
        
# def student(*args) : 
#     print(args)
    
# student(10,23,45,56,5)



# =========================================//========================================


# Program 2 :Create a function that accepts any number of salaries using *args and returns total,
# average, highest and lowest salary


# def salary(*args):
#     total = sum(args)
#     average = total/len(args)
#     highest = max(args)
#     lowest = min(args)
    
# #     print(total,average,highest,lowest)
    
# # salary(10000, 20000, 30000, 40000)

#     return total,average,highest,lowest

# result = salary(10000, 20000, 30000, 40000)

# print("total salary" , result[0])
# print("average salary" , result[1])
# print("max salary" , result[2])
# print("min salary" , result[3])

# =========================================//========================================



# program 4 : Create a closure that maintains a running total.


# def total() :
#     result = 0 
    
#     def add(number):
#         nonlocal result
#         result = result + number
#         return result
    
#     return add


# my_total=total()
# print(my_total(10))        
# print(my_total(2))        
# print(my_total(5))        
# print(my_total(3))        



# =========================================//========================================

# Program 5 :Create a decorator named execution_logger that displays the function name, start message, completion
# message and execution time.


# import time

# def execution_logger(func):

#     def wrapper():

#         start = time.time()

#         print("Function Started:", func.__name__)

#         func()

#         end = time.time()

#         print("Function Completed:", func.__name__)

#         print("Execution Time:", end - start)

#     return wrapper


# @execution_logger
# def hello():
#     print("Hello Vishal")


# hello()



# Program 6 : Apply the decorator to at least three functions

import time
def myDecorater(func) :
    
    def wrapper():
        
        print("before funtion")
        
        func()
        
        print("after funtion")
        
    return wrapper


@myDecorater
def helow():
    print("hello Vishal")
    
helow()

@myDecorater
def add() :
    print("additi0on",2+2)
add()
    
