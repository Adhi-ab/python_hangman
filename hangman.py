import random
import sys

list_of_words = [# Classics, Mystery & Books
    "Sherlock Holmes",
    "The Murder of Roger Ackroyd",
    "And Then There Were None",
    "The Lord of the Rings",
    "Harry Potter",
    "Nineteen Eighty Four",
    "The Metamorphosis",
    "Dune",
    # Cinema & Sci-Fi
    "Interstellar",
    "Inception",
    "The Prestige",
    "Memento",
    "Parasite",
    "The Usual Suspects",
    "Knives Out",
    "Back to the Future",
    "Avengers",
    "Spider Man",
    # Motorsport & Cars
    "Ferrari",
    "Mercedes Benz",
    "Red Bull Racing",
    "McLaren",
    "Porsche",
    "Formula One",
    "Charles Leclerc",
    "Ayrton Senna",
    # Football & Sports
    "Football",
    "Lionel Messi",
    "Cristiano Ronaldo",
    "FC Barcelona",
    "Real Madrid",
    "Champions League",
    "Volleyball",
    # Games & Worlds
    "Red Dead Redemption",
    "Minecraft",
    "Rusty Lake"]
word = random.choice(list_of_words)
for i in word:
    if i == " ":
        print("/ ", end="")
        continue
    print(f"_ ", end="")
print()
hangman = ["""         _____
        |     |
              |
              |
              |
            ____""",
           """         _____
        |     |
        O     |
              |
              |
            ____""",
           """         _____
        |     |
        O     |
        |     |
              |
            ____""",
           """         _____
        |     |
        O     |
       /|     |
              |
            ____""",
           """         _____
        |     |
        O     |
       /|\\    |
              |
            ____""",
           """         _____
        |     |
        O     |
       /|\\    |
       /      |
            ____""",
           """         _____
        |     |
        O     |
       /|\\    |
       / \\    |
            ____"""]

count1 = 0
print(hangman[0])

guessed_letter = []
incorrect = []
l = len(word)
while True:
    correct = False
    if count1 == 6:
        print("YOU LOSE!!")
        print(f"The word was {word}!!")
        sys.exit()
    try:
        letter = input("Guess a letter: ").strip().lower()
        letter = letter[0]
    except IndexError:
        print("Please Enter a Letter:")
        continue
    count2 = 0
    if letter in guessed_letter or letter in incorrect:
        print("Letter already used")
        continue
    for i in range(l):
        if word[i].lower() in guessed_letter:
            print(word[i], end=" ")
            count2 += 1
        elif letter == word[i].lower():
            print(word[i], end=" ")
            if letter not in guessed_letter:
                guessed_letter.append(letter)
            count2 += 1
            correct = True
        elif word[i] == " ":
            print("/ ", end="")
            if word[i] not in guessed_letter:
                guessed_letter.append(" ")
        else:
            print("_ ", end=" ")

    print()
    if correct == False:
        incorrect.append(letter)
        count1 += 1

    print(hangman[count1])
    if count2 == l:
        print("YOU WIN!!")
        print(f"The word was {word}!!")
        sys.exit()

