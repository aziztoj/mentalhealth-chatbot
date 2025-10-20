# # import necessary libraries
# import getpass

# # use getpass for hidden input
# # modify the word so that case doesn't matter

# # Optional:
# # instead of 6 lives, fill up the word 'Hangman' letter by letter whenever a letter is not guessed
# # once the word is filled, the game is lost

# # make sure the loop doesn't continue forever
# playagain = "True"

# while playagain == "True":
#     secret_word = getpass.getpass("Enter a word: ").lower()
#     word = list(secret_word)
#     hint = input("Enter a hint: ")
#     guessed_letters = []
#     guessed = ""
#     hidden = ""
#     correct = 0
#     wrong_guesses = 0
#     max_wrong = 6
#     for i in range(len(secret_word)):
#         display = "_"
#         hidden = hidden + display
#     correct2 = 0
#     while correct != len(secret_word):
#     # show as many underscores as letters in the word


#     # fill the display with letters that have been guessed correctly
#     # place the letters in the correct position

#         print("Word:", hidden)
#         print("Hint:", hint)
#         print("Guessed so far:", guessed_letters)

#         guessed = input("Enter a letter: ").lower()
#         guessed_letters.append(guessed)
#         for i in range(len(secret_word)):

#             if guessed == word[i]:
#                 print("Correct!")
#                 hidden = hidden[:i] + guessed + hidden[i+1:]
#                 correct += 1

#         if correct2 == correct:
#                 wrong_guesses += 1
#                 print(wrong_guesses)
#         print("Guessed letters:", guessed_letters) 

#         correct2 = correct

#         if wrong_guesses == 5:
#             print("Game over!")
#             print("The word was:", secret_word)
#             break
#     # add the correct condition to check if the word has been guessed

#         # make sure to break the loop



#     # write code to check if the letter has already been guessed
#         if False:
#             pass

#     # add the letter to the list of guessed letters

#     # check if the letter is in the secret word
#     # if the letter is not in the word, add it to the wrong guesses
#     # and print the number of lives left
#         if False:
#             pass
        
# # if you've run out of lives, print the game over message

#     if correct == len(secret_word):
#         print("Word:", secret_word)
#         print("You win!")
#     playagain = input("Do you want to play again? y/n ").lower()  
#     if playagain == "y":
#         playagain = "True"
#     else:
#         playagain = "False"  
#     # make sure to tell the user what the secret word was

# # Optional:
# # add a 'play again' option


import random
guess_number = 0
number_list = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
name = input("Enter your name: ")
print ("Hello", name, "welcome to the game")
print("")
print("Please guess a number between 1 and 20")
print("")
comp_choice = random.choice(number_list)
while True:
      guess_number = int(input("Enter your guess: "))
      if guess_number == comp_choice:
        print("Correct")




      elif guess_number < comp_choice:
        print("Too low")
      elif guess_number > comp_choice:
        print("Too high")

      playagain = input("Do you want to play again? (yes/no): ")
      if playagain.lower() == "no":
        break
