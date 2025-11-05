#temp = 100
#if temp == 100:
#    print("boiling water")
#elif temp > 50:
#    print("hot water")
#elif temp > 30:
#    print("warm water")
#else:
#    print("cold water")

temp = input("Enter water temp: ")
temp = int(temp)    #چون string با int مقایسه نمیشه باشه پس باید تبدیل به int بشه.
if temp == 100:
    print("boiling water")
elif temp > 50:
    print("hot water")
elif temp > 30:
    print("warm water")
else:
    print("cold water")