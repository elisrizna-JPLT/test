

##sum_of_numbers = 0
##
##
##for entry in range(3):
##    number = input(f"Please enter your {entry+1} number")
##    number = float(number)
### sum_of_numbers = sum_of_numbers + number
### If the number is even, add it to the total,
### otherwise, just skip that turn. How would you do that?
##    sum_of_numbers += number
##
##print(sum_of_numbers)

secret_word = "beans"

for guess_number in range(5):
    user_guess = input("Guess the word!")

    if user_guess == secret_word:
        print("You guessed it.")
        break

    print (f"You didn't get it! You have {4-guess_number} guesses left")
