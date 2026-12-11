from PySide6.QtWidgets import QMainWindow, QLabel, QPushButton, QWidget, QVBoxLayout, QLineEdit
from PySide6.QtCore import Qt
from game import Hangman
import game


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Hangman")
        self.setGeometry(100, 100, 600, 400)
        self.label = QLabel("Guess The Word")
        self.play_button = QPushButton("Play Game")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.label)
        layout.addWidget(self.play_button)
        self.setCentralWidget(central_widget)
        self.play_button.clicked.connect(self.start_game)


        self.difficulty_prompt = QLabel("Select Difficulty")
        self.difficulty_prompt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.easy_button = QPushButton("Easy")
        self.normal_button = QPushButton("Normal")
        self.hard_button = QPushButton("Hard")

        layout.addWidget(self.difficulty_prompt)
        layout.addWidget(self.easy_button)
        layout.addWidget(self.normal_button)
        layout.addWidget(self.hard_button)

        self.easy_button.clicked.connect(lambda: self.choose_difficulty(1))
        self.normal_button.clicked.connect(lambda: self.choose_difficulty(2))
        self.hard_button.clicked.connect(lambda: self.choose_difficulty(3))

        self.word_label = QLabel("")
        self.word_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        

        self.guess_input = QLineEdit()
        self.guess_input.setPlaceholderText("Type a letter or word")

        self.enter_guess_button = QPushButton("Enter")
        
        self.enter_guess_button.clicked.connect(self.enter_guess)

        self.guesses = QLabel("")
        self.guesses.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.mistakes_label = QLabel("")
        self.mistakes_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(self.word_label)
        layout.addWidget(self.mistakes_label)
        layout.addWidget(self.guesses)
        layout.addWidget(self.guess_input)
        layout.addWidget(self.enter_guess_button)



        self.difficulty_prompt.hide()
        self.easy_button.hide()
        self.normal_button.hide()
        self.hard_button.hide()
        self.word_label.hide()
        self.guess_input.hide()
        self.enter_guess_button.hide()
        self.guesses.hide()
        self.mistakes_label.hide()

    def start_game(self):
        self.play_button.hide()
        self.label.hide()

        self.difficulty_prompt.show()
        self.easy_button.show()
        self.normal_button.show()
        self.hard_button.show()

    def choose_difficulty(self, diff):
        self.game = Hangman(diff)
        print(self.game.blanks)

        self.word_label.setText(" ".join(self.game.blanks))

        self.word_label.show()
        self.guesses.show()
        self.guess_input.show()
        self.enter_guess_button.show()
        self.mistakes_label.show()
        

        self.difficulty_prompt.hide()
        self.easy_button.hide()
        self.normal_button.hide()
        self.hard_button.hide()


    def enter_guess(self):

        guess = self.guess_input.text().strip().lower()
        self.guess_input.clear()

        if guess not in self.game.guess_letters:
            if len(guess) == 1 and guess not in self.game.word:
                self.game.guess_letters.append(guess)
        
        
            self.game.check_guess(guess, self.game) #check if you won
            self.word_label.setText(" ".join(self.game.blanks))
            self.guesses.setText(f"Letters Guessed: {" ".join(self.game.guess_letters)}")
            self.mistakes_label.setText(f"{self.game.mistakes}/6 Mistakes")
            if self.game.check_win():
                #do what happens if you win the game
                pass
            if self.game.check_lose(): #checks if you lost through class method 
                #do what happens if player lost
                pass
        