#salam >>> slm
#a,e,i,o,u    # حروف صدادار توی کلمات حذف می شوند.
vowls = ["a","e","i","o","u"]
word = input("input: ")
for i in word:
    if i.lower() in vowls:
        word = word.replace(i," ")
print("output: ",word)