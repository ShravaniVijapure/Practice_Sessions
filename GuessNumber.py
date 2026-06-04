import random
secret_number=random.randint(1,20)

while True:

    guess=int(input("Enter your guess = "))

    if guess < secret_number:
        print("Number is small")
    elif  guess > secret_number:
        print("Number is greater")
    else:
        print("You guessed the correct number ")
        break