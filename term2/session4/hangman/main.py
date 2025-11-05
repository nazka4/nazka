from data import *
from actions import *
import random
word = random.choice(words) ##random.choice:یعنی انتخاب تصادفی.
print(word)
fill_line(word)
print(line)
c = 0
while True:
    letter = input("enter a letter ")
    indexces = find_letter_in_word(word,letter)
    if len(indexces) == 0:
        print(HANGMANPICS[c])
        c += 1
    else:
        replace_letter(letter,indexces)
    if lose(c) == False:
        print("YOU LOSE")
        break
    if win():   #یا.    if win() == True:
        print("YOU WIN")
        break
    print(line)