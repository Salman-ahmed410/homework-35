class DogBreed:
    def __init__(self, name, breed, size, other):
        self.name = name
        self.breed = breed
        self.size = size
        self.other = other

richard = DogBreed("richard", "german shepherd", "medium", "want to be in the k9 unit")
bob = DogBreed("bob", "french poodle", "small", "very fluffy")

print("this is {}, he is a {}, he is {} and he {}".format(richard.name, richard.breed, richard.size, richard.other))
print("this is {}, he is a {}, he is {} and he {}".format(bob.name, bob.breed, bob.size, bob.other))