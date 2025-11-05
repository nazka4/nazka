amount_due = 50
while amount_due > 0:
    print(f"Amount Due: {amount_due}")
    payment = input("insert coin: ")
    payment = int(payment)    #یا    #payment = int(input("insert coin: "))
    if payment in [25,5,10]:
        amount_due -= payment    #یا     amount_due =  amount_due - payment
    else:
        continue
print(f"Change Owed: {abs(amount_due)}")
#var = -20
#print(var)
#print(abs(var))
# متود آ ب اس مثل قدر مطلق در ریاضی کار میکنه یعنی دستگاه مثبت ساز.