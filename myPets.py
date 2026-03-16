myPets = ['Zophie', 'Pooka', 'Fat-tail']

print('Enter a pet name:')

name = input()

if name not in myPets:
    print("I do not have a pet named {0}".format(name))
else:
    print("{0} is my pet.".format(name))