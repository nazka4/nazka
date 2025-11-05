from data import *
def fill_line(word):
    for x in word:
        line.append("-")
def find_letter_in_word(word,letter):
    indexes = []
    c = 0
    for x in word:
        if x == letter:
            indexes.append(c)
        c += 1    #یا    c = c+1
    return indexes
def replace_letter(letter,indexes):
    for x in indexes:
        line[x] = letter
def lose(c):
    if c > 6:
        return False
    else:
        return True
def win():
    for x in line:
        if x == "-":
            return False
    return True