import random
from words import easy_words, normal_words, hard_words



class Hangman:
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.word = ""
        self.blanks = []
        self.guess_letters = []
        self.mistakes = 0
        self.max_mistakes = 6
        self.get_word()
        
    
    def print_man(self):
        pass

        
    def add_part(self):
        pass

    def check_lose(self):
        if self.mistakes == 6:
            print("you lose")
            return True
        else:
            return False
        
    def check_win(self):
        if "_" in self.blanks:
            return False
        else:
            print("you win")
            return True
            



    def get_word(self):
        if self.difficulty == 1:
            self.word = random.choice(easy_words)
        elif self.difficulty == 2:
            self.word = random.choice(normal_words)
        else:
            self.word = random.choice(hard_words)
        for i in self.word:
            self.blanks.append("_")
        print(self.word)




    def check_guess(self, guess, game):
        #if len(guess) == 1 and guess not in self.word:#move this to game.py
            #self.guess_letters.append(guess)
        if len(guess) == 1:
            #put the letter into the right spot and checks if its in the word more than once
            if guess in self.word:
                n = 0
                print("guessed right")
                for i in self.word:
                    if i == guess:
                        
                        self.blanks[n] = guess                   
                    n +=1
                
            else:
                self.mistakes +=1
                self.guess_letters.append(guess)
        else:
            if self.word == guess:
                self.blanks.clear()
                for i in range(len(game.word)):
                    game.blanks.append(guess[i])
            else:
                self.mistakes +=1
        
