#فرمول بی اِم آی: bmi = weight / (height**2)
def bmi(height,weight):
    results = float(weight)/(float(height)**2)

    return results

def analysis(results):
    if results > 18 and results < 25:
        return "normal weight"
    elif results > 25:
        return "Over weight"
    elif results < 18:
        return "Under weight"
height = input("Enter your height (m): ")
weight = input("Enter your weight (kg): ")
final = bmi(height,weight)
print(f"your bmi is {final:.2f}, you are {analysis(final)}")
# return کارش خروج دادن مقدار است.
# print کارش نمایش دادن مقدار است.
#اگر تابع شما رِتِرن نداشته باشد مقدار بازگشتی آن به طور پیش‌فرض هیچی خواهد بود.
