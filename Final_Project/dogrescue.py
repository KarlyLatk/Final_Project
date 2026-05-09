import prettytable
from prettytable import PrettyTable

class Dog:
    def __init__(self, name, breed, age, weight):
        self.weight = weight
        self.age = age
        self.name = name
        self.breed = breed

def main():
    dogs = []
    menu(dogs)
def menu(dogs):
    print("Dog Rescue")
    print("----------\n")
    print("\t\t1. Add a Dog")
    print("\t\t2. View Dogs")
    print("\t\t3. Find Dog")
    print("\t\t4. Quit\n")

    choice = input("Select a choice: ")

    while True:

        match int(choice):
            case 1:
                addDog(dogs)
            case 2:
                viewDogs(dogs)
            case 3:
                findDog(dogs)
            case 4:
                print("Goodbye")
                break
            case _:
                print("Unknown choice")
        print("Dog Rescue")
        print("----------\n")
        print("\t\t1. Add a Dog")
        print("\t\t2. View Dogs")
        print("\t\t3. Find Dog")
        print("\t\t4. Quit\n")

        choice = int(input("Select a choice: "))
def addDog(dogs):
    name = str(input("Dog Name: "))
    breed = str(input("Dog Breed: "))
    age = int(input("Age: "))
    weight = float(input("Weight: "))

    new_dog = Dog(name, breed, age, weight)
    dogs.append(new_dog)
def viewDogs(dogs):
    print("Rescue Dogs")
    table = PrettyTable()
    table.field_names = ["Dog", "Breed", "Age", "Weight"]
    for dog in dogs:
        table.add_row([dog.name, dog.breed, dog.age, dog.weight])
    print(table)
def findDog(dogs):
    dog_find = str(input("Enter dog name to search: "))
    for dog in dogs:
        if dog_find == dog.name:
            print("Found ", dog_find)
            return
    print("Sorry, unable to find ", dog_find)

main()