import sys 
from PySide6.QtWidgets import QApplication
from gui.main_window import MainWindow

app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())

#checks to see if your guess was right, if not it adds a body part
"""
def check_guess(guess, word, guess_word, h):
    if len(guess) == 1:
        #put the letter into the right spot and checks if its in the word more than once
        if guess in word:
            n = 0
            for i in word:
                if i == guess:
                    guess_word[n] = guess                    
                n +=1
            
        else:
            h.add_part()
    else:
        if word == guess:
            guess_word.clear()
            for i in range(len(word)):
                guess_word.append(guess[i])
        else:
            h.add_part()

#checks if "_" is in the list, if so you have not won
def check_win(guess_word):
    if "_" in guess_word:
        return False
    else:
        return True


#I could make so you can play again if you win/lose, but D2L said to end the program after a win/lose
def main():
    guess_word = [] #list of _ for word
    guess_list = [] #list of guessed letters 
    
        
    word = get_word(dif, guess_word)
    #print(word)#for testing only
    while True:
        h.print_man()
        print(*guess_word) #prints word blanks 
        print(f"letters guessed: {' '.join(guess_list)}") # prints letters guessed 
        while True: #user input vaildation 
            #get guess from GUI
            guess = guess.lower()
            if len(guess) > 1: #checks weather you guessed a word or letter
                break
            elif guess not in guess_list: #adds you guess to the gueesed letter list
                if guess not in word:
                    guess_list.append(guess)
                break

        check_guess(guess, word, guess_word, h) #check if you won
        if check_win(guess_word):
            h.print_man()
            print(*guess_word)
            print("You win")
            break
        if h.check_lose(): #checks if you lost through class method 
            h.print_man()
            print(*guess_word)
            print("you lose")
            print(f"The word was {word}")
            break

    


if __name__ == "__main__":
    main()
"""