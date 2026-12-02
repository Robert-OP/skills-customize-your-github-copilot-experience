# 📘 Assignment: Games in Python

## 🎯 Objective

Build a Hangman word-guessing game using Python strings, loops, user input, and random selection.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Initialize the variables and game state needed to run the Hangman game.

#### Requirements
Completed program should:

- Import the `random` module
- Use a predefined list of possible words
- Randomly select one word as the secret word
- Track guessed letters, incorrect guesses, and the maximum number of incorrect guesses

### 🛠️ Run the Guessing Loop

#### Description
Create a loop that accepts player guesses and updates the game state after each guess.

#### Requirements
Completed program should:

- Ask the player to enter a letter
- Display the current word progress using underscores and guessed letters, such as `_ _ _`
- Add correct letters to the player's guessed letters
- Count each incorrect guess toward the remaining attempts
- Continue until the word is guessed or the attempts are exhausted

### 🛠️ Show the Result

#### Description
End the game with a clear message that tells the player whether they won or lost.

#### Requirements
Completed program should:

- Display a win message when every letter in the secret word has been guessed
- Display a lose message when no attempts remain
- Reveal the secret word if the player loses
