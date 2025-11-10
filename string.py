# state = "Osun"
# Level_of_education = "Undergraduate"
# age = 13
# phone_no = "081521342435"


# name = "adesina mariam temitope"
# name1 = "             adesina mariam temitope         "
# print(name)
# print(name1)
# print(name1.strip())
# print(len(name))
# print(name[-1])
# print(name[15:17])
# print(name[2:])
# print(name[:6])

# print(name + state)
# print(name.capitalize())
# print(name.upper())
# print(name.lower())
# print(name.count('a', 0, 23)) # Count 'an element' from (index to index)
# print("Hello {}.Your highest level of education is {}. \n My age is {}".format(name, Level_of_education, age))  # \n is newline
# print(f"Hello{name}. Your highest level of education is {Level_of_education}. Myy age is {age}")
# print(name.strip())
# print(phone_no.startswith("081"))
      
# score = int(input("Enter your score: "))
# print(f'My score is {score}')
# if (score >=70):
#    print("Your grade is A")
# elif(score >=60):
#     print("Your grade is B")
# elif(score >=50):
#     print("Your grade is C")
# elif(score >=45):
#     print("Your grade is D")
# elif(score >=40):
#     print("Your grade is E")
# else:
#     print("Your grade is F")


# if score > 50:
#     print("your score is more than the average")
    



# else:

# def ryt():


    


# i = 1
# while(i <=100):
#     if(i % 2 == 0):
#         print(f"{i} is an even number.")

# Arbitiary argument
# def my_function(*cars):
#     print(cars{1})
# print(my_function("Toyota", "Benz", "Lexus"))    



# Keyword argument
# def my_work(a, b, c):
#     print(a, b, c)
# print(my_work(a=5, c=9, b=6))

# keyword arbitary argument 
def my_work(**numbers):
    print(numbers["a"])
my_work(a=3,b=5,c=6,d=9,e=5)    



# lambda function

# result = lambda x : x * 3
# y = lambda num, denum : num / denum
# print(y(9, 4))
# print(result(7))

# digits = [45,7,9,10,56]
# solution = [m ** 2 for m in digits if(m < 50)]
# print(solution)

# for n in digits:
#     if(n < 50):
#         print(n ** 2) 

# odd_number = [k for k in range(100) if(k % 2 == 1)]
# print(odd_number)        
# scores = [45, 67, 89, 34, 12, 80]
# grade = [ score if(score > 45) else "You failed" for score in scores]
# print(grade)

# import math

# # h = math.factorial(10)
# h = math.ceil(10.7898)
# h = math.floor(10.7898)
# h = math.trunc(-10.7898)
# h = math.sqrt(12)

# req = int(input("Enter a number: "))
# def factorial_iterative():
#         if req < 0:
#              return "Factorial is not defined for nagative numbers"
#         elif req == 0:
#              return 1
#         else:
#              result = 1
#              for i in range(1, req + 1):
#                   result *=i
#              return result
# print(factorial_iterative())      

# Assignment
numbers : {}
    def _init_(self):
        self.values = []
    def maximum(self):
        max = 999
        for i in self.values:
            if i > max:
                max = i
    print ("Maximum element is", max)          

    def minimum(self):
        min = 0
        for i in self.values:
            if i < min:
                min = i
    print ("minimum element is", min)     

# str = "Hello"
# str = str.lower()
# str1 = reversed(str)

# if list(str) == list(str1):
#     print("palindrome string")

# # increase salary by 10%
# employess = "Micheal smith", "Henry thomas", "Jenifer armstong"