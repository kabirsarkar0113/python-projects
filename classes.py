"""Classes. Run this file and pick a program by number."""


def bus():
    # PART 1: Create the parent class with shared vehicle details
    class Vehicle:
        def __init__(self, brand, max_speed):
            self.brand = brand
            self.max_speed = max_speed

        def show_details(self):
            print("Brand:", self.brand)
            print("Max Speed:", self.max_speed, "km/h")

    # PART 2: Create the child class that inherits from Vehicle
    class Car(Vehicle):

        # PART 3: Give Car its own details, plus the inherited vehicle details
        def __init__(self, model, seats, brand, max_speed):
            self.model = model
            self.seats = seats
            super().__init__(brand, max_speed)

        # PART 4: Override show_details to add the car's own details too
        def show_details(self):
            print("Model:", self.model)
            print("Seats:", self.seats)
            super().show_details()

        # PART 5: Add a brand new method that only Car has
        def fuel_type(self, fuel):
            print(self.model, "uses", fuel)

    # PART 6: Create a Car object with real vehicle values
    my_car = Car("City Rider", 5, "Honda", 180)

    # PART 7: Call the overridden method and the new method
    my_car.show_details()
    my_car.fuel_type("petrol")

    # PART 8: Check whether Car is really a subclass of Vehicle
    print("Is Car a subclass of Vehicle?", issubclass(Car, Vehicle))


def petprofile():
    # Pet Profile Builder

    # PART 1: Create a simple class
    class Pet:
        print("Hi, I am a pet profile class!")

    # PART 2: Create an object from the class
    pet_object = Pet()

    # PART 3: Create a class with the __init__ method
    class PetProfile:

        # class attribute
        category = "pet"

        # instance attributes
        def __init__(self, name, animal_type, age, favourite_food):
            self.name = name
            self.animal_type = animal_type
            self.age = age
            self.favourite_food = favourite_food

    # PART 4: Create objects from the PetProfile class
    pet1 = PetProfile("Buddy", "Dog", 4, "Biscuits")
    pet2 = PetProfile("Milo", "Cat", 3, "Fish")

    # PART 5: Access class attributes
    print("Buddy is a {}".format(pet1.category))
    print("Milo is also a {}".format(pet2.category))

    # PART 6: Access instance attributes
    print("{} is a {} and is {} years old.".format(pet1.name, pet1.animal_type, pet1.age))
    print("{} likes eating {}.".format(pet1.name, pet1.favourite_food))

    print("{} is a {} and is {} years old.".format(pet2.name, pet2.animal_type, pet2.age))
    print("{} likes eating {}.".format(pet2.name, pet2.favourite_food))


PROGRAMS = [
    bus,
    petprofile,
]


for number, program in enumerate(PROGRAMS, start=1):
    print(number, program.__name__.replace("_", " "))
PROGRAMS[int(input("Pick a number: ")) - 1]()
