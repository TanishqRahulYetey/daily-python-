# print("twinkel,twinkle,little star",'How i wonder what you are',sep="\n")
#variable and data types
# name = "Tanishq"
# age = 20
# height = 173.4
# is_student = True
# print("student name is " +name+ "." )


# typecasting
# num = "45"
# num_int = int(num)
# print(num_int + 10)
# print(type(num_int))

# user input
# food = str(input("Whaat is your favourite food"))

# print('wow i also like\t' +food+'')

#escape sequences
# print('Hello \"Python\" World!','This is on a new line','This is a tab',sep = "\n")

# operator
# x = int(input('ennter your number'))
# print(x**2)
# print(x**3)

#pratice set 2 
# number = int(input('enter your number'))

# if elif match cases for loop while loop   break continue pass  pratice

# if (number<0):
#     print('your number is negative')
# elif(number>0):
#     print('your number is positive')
# else: 
#     print('your entered 0')

# voting_age = int(input('enter your age'))

# if (voting_age>=18):
#     print('you can vote')
# else:
#     print('you still a baby')

# match cases pratice

# a = int(input("enter first number: "))
# b = int(input("enter second number: "))

# num = int(input("press 1 for addition:\n,2 for subtraction:\n3 for division:\n4 for multipication"))

# match num:
#     case 1:
#         print("addition", a + b)
#     case 2:
#         print('substraction',a - b)
#     case 3:
#         print('division', a / b)
#     case 4:
#         print('multiplication', a * b)
#     case _:
#         print('invalid choice')

# for loop
# for number in range (0,101): 
#     print(number)

# a = int(input('enter a number'))

# for b in range(0,100):
#     print(a ,'x',b,'=',a*b)

# for number in range (0,11): 
#     number = number + 1 
#     print(number,'+',+1,'=',number+1)

# for a in range (0,1):
    # print("*", "**", "***", "****", sep='\n')
    

    # while loop pratice 
# a=0
# while a<11:
#     print(a)
#     a = a+1

# password
# correct_password = 123

# password = int(input('enter password: '))
# if password == correct_password:
#     print('password is correct')
# else:
#     while password != correct_password:
#         password = int(input('enter again: '))
#     print('password is correct')
# nuumber = int(input('enter a number'))

# break, conttinues, pass
# for i in range  (1,10):
#     if (i ==7):
#         break
#     print(i)

# for i in range  (1,10):
#     if (i == 5):
#         continue
#     print(i)
# pass
# for i in range (5):
#     i ==3
#     pass
#     print(i)

# seconds = int(input('enter number of seconds'))

# print(seconds // 60,'minutes')
# remaining_seconds = seconds % 60
# print(remaining_seconds,'seconds')

# defining function in python

# def total ():  
#     a = int(input('enter first number'))
#     b = int(input('enter second number'))
#     choice = int(input("1-add, 2-sub, 3-divide, 4-muktiply"))
#     match choice:
#         case 1:
#             print("addition", a + b)
#         case 2:
#          print('substraction',a - b)
#         case 3:
#             print('division', a / b)
#         case 4:
#             print('multiplication', a * b)
#         case _:
#             print('invalid choice')
            
#     total()
# print(total())    

# a = str(input('enter name'))
# choice = int(input("1,2,3,4,5"))
# match choice:
#         case 1:
#             print("upper",a.upper() )
#         case 2:
#          print('lowercase',a.lower())
#         case 3:
#             print('title',a.title())
#         case 4:
#             print (len(a))
#         case 5:
#             print(a[::-1])
#         case _:
#             print('invalid choice')
# define function pratice
# def greet():
#     greeting = print('heollo python leatner')
    
# greet()

# def square():
#     a = int(input('enter 1 number'))
#     b = int(input('enter 2 number'))
#     root = a * b
#     return(root)
# print(square()
# function arguments and return values
# def full_name(first, last):
#       return first + ' ' + last

# print(full_name('sanket','pavse'))          
# def calculate_area(length, width=10):
#     return(length*width)
# print(calculate_area(4,))

# Write a lambda function that adds two numbers and test it.
# addition = lambda x: x+x
# print(addition(4))

# Write a recursive function sum_of_digits(n) that returns the sum of all digits of a given number.
# def sum_of_digits(n):
#     if (n < 1):
#         return 1
#     while(n>1):
#         a = n+1
#         return(a)
# print(sum_of_digits(5))
# def sum_of_digits(n):
#          if n == 1:
#              return 1
#     return n  sum_of_digits(n+1)
# print(sum_of_digits(5)

# 13 december pratice 
# a = int(input('enter number'))

# if a % 2 ==0:
#     print('even')
# else:
#     print('odd')

# 15 dcember pratice questions
# num = int(input('enter a number'))

# if num<0:
#     print('number is negative')
# elif(num>0):
#     print('num is positive')
# else:
#     print('number is zero')

#pratice questions 
'''''
class student:
    college = 'avc college'
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no =  roll_no

class i_d(student):
     
    def __init__ (self,name,roll_no,age,marks):
        super().__init__(name,roll_no)
        self.age = age
        self.marks = marks

a = i_d("Manoj",'32','43 age','54%')
print(a.name,a.roll_no)
print(a.age,a.marks)
'''

class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):  # Getter
        return self._name

    @name.setter
    def name(self, new_name):  # Setter
        self._name = new_name 

p = Person("Alice")
print(p.name)  # Alice (calls the getter)

p.name = "Bob"  # Calls the setter
print(p.name)  # Bob
 