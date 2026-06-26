pet = input("Enter a pet (dog or cat): ").lower()
pet_age = int(input("Enter your pet's age: "))

if pet == "dog":
    human_age = pet_age * 7
elif pet == "cat":
    human_age = pet_age * 6
else:
    print("Invalid pet type.")
    exit()

print("Your pet age as a human age is", human_age)
