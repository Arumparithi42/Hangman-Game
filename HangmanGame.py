import random

def play():
    print("\n\n--Welcome to Hangman Game--")
    words = ['apple', 'orange', 'mango', 'banana', 'grape', 'lemon', 'cherry', 'papaya', 'kiwi', 'plum']
    word = random.choice(words)
    chances = len(word) + 2
    guessed_letter = []
    win = len(word) #for winning condition
    while chances:
        #Displaying current word
        display = ""
        for letter in word:
            if letter in guessed_letter:
               display += letter
            else:
                display += '_'
        print("\nWord :", display)

        #Guessing word
        print(f"you have {chances} chance(s) more")
        guess = input("Guess a letter : ").strip().lower()
        print()
        #If already guessed letter appared
        if guess in guessed_letter:
            print("You have already guessed the letter! Try Again")
            chances -= 1
            continue
        #Guessed letter is correct or not
        if guess in word:
            print("Superb! Your Guess is Correct")
            win -= 1
        else:
            print("Wrong Guess! Try Again")
            chances -= 1
        guessed_letter.append(guess)
        #All words are guessed (wins)
        if win == 0:
            print("\nThe word is", word)
            print("Congratulations! You Win the Game!!")
            return
        
    #Lose the Game when loop ends
    print("\nChances finished")
    print("The word is", word)
    print("You Lose the Game!")
if __name__ == "__main__":
    p = 'y'
    while p.lower() == 'y':
        play()
        p = input("Want to play again? (y/n): ")
        while p.lower() not in ['y', 'n']:
            p = input("Invalid input. Please enter 'y' or 'n': ")
    print("Exited...")