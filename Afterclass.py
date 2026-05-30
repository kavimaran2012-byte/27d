class dog:
    breed = "Labrador"
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.color = "Yellow"
dog1 = dog("Buddy", 5)
dog2 = dog("Max", 3)
print("Buddy is a {}".format(dog1.breed))
print("Max is a {}".format(dog2.breed))
print("Buddy is {}".format(dog1.color))
print("Max is {}".format(dog2.color))
print("{} is {} years old".format(dog1.name, dog1.age))
print("{} is {} years old".format(dog2.name, dog2.age))
