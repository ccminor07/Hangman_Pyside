from PySide6.QtWidgets import QMainWindow, QLabel, QPushButton, QWidget, QVBoxLayout, QLineEdit, QGridLayout
from PySide6.QtCore import Qt
from game import Hangman
from PySide6.QtGui import QFont


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Hangman")
        self.setGeometry(100, 100, 600, 400)
        self.label = QLabel("Guess The Word")
        font = self.label.font()
        font.setPointSize(30)
        self.label.setFont(font)
        self.play_button = QPushButton("Play Game")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        self.setCentralWidget(central_widget)
        self.play_button.clicked.connect(self.start_game)

        self.difficulty_prompt = QLabel("Select Difficulty")
        font = self.difficulty_prompt.font()
        font.setPointSize(30)
        self.difficulty_prompt.setFont(font)

        self.difficulty_prompt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.easy_button = QPushButton("Easy")
        self.normal_button = QPushButton("Normal")
        self.hard_button = QPushButton("Hard")

        self.easy_button.clicked.connect(lambda: self.choose_difficulty(1))
        self.normal_button.clicked.connect(lambda: self.choose_difficulty(2))
        self.hard_button.clicked.connect(lambda: self.choose_difficulty(3))

        self.word_label = QLabel("")
        self.word_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font = self.word_label.font()
        font.setPointSize(30)
        self.word_label.setFont(font)
        
        self.guess_input = QLineEdit()
        self.guess_input.setPlaceholderText("Type a letter or word")
        self.guess_input.returnPressed.connect(self.enter_guess)


        self.enter_guess_button = QPushButton("Enter")
        
        self.enter_guess_button.clicked.connect(self.enter_guess)

        self.guesses = QLabel("")
        self.guesses.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.win_label = QLabel("You Win")
        self.win_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.play_again_button = QPushButton("Play Again")
        self.play_again_button.clicked.connect(self.start_game)

        self.lose_label = QLabel("")
        self.lose_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.close_button = QPushButton("End Game")
        self.close_button.clicked.connect(self.close)

        self.keyboard_widget = QWidget()
        keyboard_layout = QGridLayout(self.keyboard_widget)

        self.delete_button = QPushButton("Delete")
        self.delete_button.clicked.connect(self.delete_letter)

        
        self.letter_buttons = {}
        for index, letter in enumerate("abcdefghijklmnopqrstuvwxyz"):
            row, column = divmod(index, 7)
            button = QPushButton(letter.upper())
            keyboard_layout.addWidget(button, row, column)
            self.letter_buttons[letter] = button
            button.setStyleSheet("background-color: #333333 ; border-radius: 8px;")
            button.clicked.connect(
                lambda check=False, ch=letter: self.process_guess(ch)#*
            )

        

        



        #start screen
        layout.addWidget(self.label)
        layout.addWidget(self.play_button)

        #difficulty screen
        layout.addWidget(self.difficulty_prompt)
        layout.addWidget(self.easy_button)
        layout.addWidget(self.normal_button)
        layout.addWidget(self.hard_button)

        #game screen
        layout.addWidget(self.word_label)
        layout.addWidget(self.guesses)
        layout.addWidget(self.guess_input)
        layout.addWidget(self.enter_guess_button)
        layout.addWidget(self.delete_button)
        layout.addWidget(self.keyboard_widget)

        #win and lose screen
        layout.addWidget(self.win_label)
        layout.addWidget(self.lose_label)
        layout.addWidget(self.play_again_button)
        layout.addWidget(self.close_button)

        self.hide_widgets()
        self.play_button.show()
        self.label.show()


    def hide_widgets(self):
        self.difficulty_prompt.hide()
        self.easy_button.hide()
        self.normal_button.hide()
        self.hard_button.hide()
        self.word_label.hide()
        self.guess_input.hide()
        self.enter_guess_button.hide()
        self.guesses.hide()
        self.win_label.hide()
        self.play_again_button.hide()
        self.play_button.hide()
        self.label.hide()
        self.lose_label.hide()
        self.close_button.hide()
        self.keyboard_widget.hide()
        self.delete_button.hide()
        

    def start_game(self):
        
        self.hide_widgets()

        self.difficulty_prompt.show()
        self.easy_button.show()
        self.normal_button.show()
        self.hard_button.show()

    def choose_difficulty(self, diff):
        self.hide_widgets()
        self.game = Hangman(diff)

        for button in self.letter_buttons.values():
            button.setStyleSheet("background-color: #333333; border-radius: 8px;") 

        self.word_label.setText(" ".join(self.game.blanks))
        self.guesses.setText(f"{self.game.mistakes}/6 Mistakes\nLetters Guessed: {" ".join(self.game.guess_letters)}")

        self.keyboard_widget.show()
        self.word_label.show()
        self.guesses.show()
        self.guess_input.show()
        self.enter_guess_button.show()
        self.delete_button.show()
        
        
        


    def enter_guess(self):

        guess = self.guess_input.text().strip().lower()
        self.guess_input.clear()

        if not guess:#checks that you have entered something
            return

        if guess not in self.game.guess_letters:
            
        
            
            self.game.check_guess(guess, self.game) #check if you got a letter or word right
            self.word_label.setText(" ".join(self.game.blanks))
            self.guesses.setText(f"{self.game.mistakes}/6 Mistakes\nWrong Letters Guessed: {" ".join(self.game.guess_letters)}")
            if len(guess) == 1:
                if guess in self.game.word:
                    self.letter_buttons[guess].setStyleSheet("background-color: green; border-radius: 8px;")
                else: 
                    self.letter_buttons[guess].setStyleSheet("background-color: red; border-radius: 8px;")
            if self.game.check_win():
                self.hide_widgets()                
                self.win_label.show()
                self.word_label.show()
                self.play_again_button.show()
                self.close_button.show()
                
            elif self.game.check_lose(): 
                self.hide_widgets()

                self.lose_label.setText(f"You Lose \nThe word was {self.game.word.upper()}")
                self.lose_label.show()
                self.word_label.show()
                self.play_again_button.show()
                self.close_button.show()
            
    def process_guess(self, ch):
        self.guess_input.insert(ch)

    def delete_letter(self):
        self.guess_input.backspace()