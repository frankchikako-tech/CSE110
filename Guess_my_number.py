import random
play_again = "yes"
while play_again.lower() == "yes":
    guess = 0
    guess_count = 0
    guess_number = random.randint(1, 100)
    while guess!= guess_number:
      guess = int(input("Guess a number between 1 and 100: "))
      if guess < guess_number:
        print("Too low! Try again.")
      elif guess > guess_number:
        print("Too high! Try again.")
      else:
        print("Congratulations! You've guessed the number.")  
      guess_count += 1   
    print(f"You took {guess_count} attempts to guess the number.")
    play_again = input("Do you want to play again? (yes/no): ")

    
