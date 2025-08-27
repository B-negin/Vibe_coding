import random

WORDS = ["python","vibe","coding","negin","chatgpt","programming","future"]
word = random.choice(WORDS)
hidden = ["_"] * len(word)
tries = 6

print("🎲 word guess game (like Hangman)\n")

while tries>0 and "_" in hidden:
    print("word:"," ".join(hidden)," | chance:",tries)
    guess = input("Guess One Alphabet: ").lower()
    if len(guess)!=1 or not guess.isalpha():
        print("Please enter a valid data!\n"); continue
    if guess in word:
        for i,ch in enumerate(word):
            if ch==guess: hidden[i]=ch
    else:
        tries -= 1
        print("❌ False!\n")

if "_" not in hidden:
    print("🏆 Great! Right Word!:", word)
else:
    print("U lose! The Word was:", word)
