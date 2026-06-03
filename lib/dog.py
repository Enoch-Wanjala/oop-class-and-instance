# define the class
class Dog:
    
    # define the constructor
    def __init__(self, name, breed, age, last_checkup = None):
        self.name = name
        self.breed = breed 
        self.age = age 
        self.last_checkup = last_checkup
    
    # define a method to update the last checkup date
    def checkup(self, date):
        self.last_checkup = date
        print(f"Check up with {self.name} on {date}")
    
    # define a method to celebrate the dog's birthday
    def birthday_celebration(self):
        self.age += 1
        print(f"{self.name} is turning {self.age}!!")
    
    # define a getter method to get the age of the dog  
    def get_age(self):
        return self._age
    
    # define a setter method to set the age of the dog
    def set_age (self, value):
        if type(value) is int and 0 <= value:
            self._age = value
        else:
            print("Not a valid age")
    
    #  define a property to access the age of the dog using the getter and setter methods
    age = property(get_age, set_age)
 
 
        
fido = Dog( "Fido", "Golden Retriever", 3)

clifford = Dog(
    name = "Clifford",
    breed = "Big Red Dog",
    age = 2
)

# print(fido.age)
# fido.birthday_celebration()
# print(fido.age)


# print(clifford.last_checkup)
# clifford.checkup("03/02/2024")
# print(clifford.last_checkup)


barney = Dog("Barney", "Bulldog", "not valid")
steele = Dog("Steele", "German Shepherd", -5)