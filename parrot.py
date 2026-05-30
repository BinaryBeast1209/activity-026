class Parrot:
    species = "Bird"

    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create instances of class Parrot
parrot1 = Parrot("Blu", 10)
parrot2 = Parrot("Sunny", 5)

# Print Class variable
print("Class variable species:", Parrot.species)

# Print Instance variables
print("Parrot 1 name: {}, age: {}".format(parrot1.name, parrot1.age))
print("Parrot 2 name: {}, age: {}".format(parrot2.name, parrot2.age))