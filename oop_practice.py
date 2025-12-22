# Create a class Car with a method drive() that prints "Car is moving".
# Create an object of Car and call drive().
# class Car:
#     def __init__(self,name,drive):
#         self.name = name
#         self.moving = drive

# a = Car('BMW','car is moving')
# print(a.name,a.moving)

# class Car:
#    driving ='car is moving'

# print(Car.driving)
        
# Create a class Person with a constructor (__init__) that accepts name and age as arguments and stores them as instance attributes.
# Create an object and print the person’s name and age.  
# class Person:
#     def __init__(self,name,age):
#         self.name= name
#         self.age = age   

# person_1 = Person('mike','33')
# person_2 = Person('miya','34')

# print(person_1.name,person_1.age)
# print(person_2.name,person_2.age)
'''
Create a base class Animal with a method sound() that prints "Some sound".
Create a derived class Dog that overrides sound() to print "Bark!".
Create an object of Dog and call sound().
'''
'''
class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        return "some sound"

class Dog(Animal):
    def sound(self):
        parent_sound=super().sound()
        return parent_sound+"\nBark"

a = Dog("bruno")
print(a.sound()) 
'''