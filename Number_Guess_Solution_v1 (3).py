import random



# Generate the secret number
secret_number = random.randint(1, 20)

# Print the game instructions
print("I'm thinking of a number between 1 and 20. Try to guess it!")


guess = int(input(f"Your guess? "))

if guess == secret_number:
    print("You got it! Nice job.")
else:
    print(f"Sorry! The number was {secret_number}.")
