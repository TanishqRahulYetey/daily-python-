# object oriented programming 
# way of programming that focuses on creating objects 

# classes and objects
# class college:
#     name = 'your college name'

#     def trauma(self):
     
#      return('100%')

# print(college.name)

# a=college()
# print(a.trauma())

# b = college()
# print(b.trauma())

# simple class
# class College:
#     # class attribute
#     type = "Engineering College"

#     # constructor: runs when you create a new object
#     def __init__(self, name, city):
#         # instance attributes
#         self.name = name
#         self.city = city

#     # instance method
#     def trauma(self):
#         return "100%"

   
#     def info(self):
#         return f"{self.name} in {self.city}"

# # Create objects (instances)
# college1 = College("Zand Institute", "Pune")
# college2 = College("ABC College", "Mumbai")

# #  class attribute vs instance attributes
# # class attribute (same for all colleges)
# print(College.type)          
# print(college1.type)         
# print(college2.type)       

# # instance attributes (different per object)
# print(college1.name)         
# print(college2.name)         
# print(college1.city)         
# print(college2.city)         

# # Call methods
# print(college1.trauma())     
# print(college2.trauma())     

# print(college1.info())       
# print(college2.info())       

# constructor
# class college:
#     room_number = '101'
#     def __init__(self,name,roll_call):
#         self.name = name
#         self.roll_call = roll_call
  
# s1 = college("a", 34)   
# s2 = college("b", 67)

# print(s1.name, s1.roll_call)  
# print(s2.name, s2.roll_call)  

# Inheritance & Super
class Animal:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed
    def speak(self):
        print("barking")
    
class Dog(Animal):
    def speak(self):
        super().speak()
        print('woof')

dog_2 = Dog('boy', 'bulldog')  
dog_2.speak()


