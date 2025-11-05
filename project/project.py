print("👋 یدموا شوخ تیصخش تست هب")
print("نک فشک ور تتیصخش ، هداس لاوس دنچ هب خساپ اب طقف😉")

logic = 0
emotion = 0
extrovert = 0
introvert = 0

print("1.؟ینک یم راکیچ ، یراد دازا تقو")
print("a) مر یم نوریب مناتسود اب")
print("b) منوخیم باتک هنوخ رد")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

print("2.مهم میمصت اب ههجاوم رد")
print("a) مریم ولج یقطنم لیلحت اب")
print("b) منک یم دامتعا مینورد سح هب")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    logic += 1
elif answer == "b":
    emotion += 1

print("3.یریگ یم رارق  عمج رد یتقو")
print("a) ینک یم عورش ور وگ و تفگ")
print("b) یدب شوگ ید یم حیجرت")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

print("4.یتسه تحاران یتقو")
print("a) یایم رانک تتاساسحا اب")
print("b) ینک شلح یقطنم ینکیم شالت")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    emotion += 1
elif answer == "b":
    logic += 1

print("5.؟یدب ماجنا یراک عون هچ ید یم حیجرت")
print("a) دایز لماعت اب یهورگ یاهراک")
print("b) یزکرمت و لقتسم یاهراک")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

print("6.یش یم فالتخا راچد یسک اب یتقو")
print("a) سحاینک کرد ور شتاسا ینک یم یعس")
print("b) ینک یم دروخرب عوضوم اب یقطنم")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    emotion += 1
elif answer == "b":
    logic += 1

print("7.هنازور یزیرهمانرب رد")
print("a) ینک یم یدنب نامز تقد اب ور زیچ همه")
print("b) ینک دامتعا تاهظحل ساسحا هب ید یم حیجرت")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    logic += 1
elif answer == "b":
    emotion += 1

print("8.؟یرب یم تذل رتشیب تیلاعف مودک زا")
print("a) داش یاه عمج رد تکش")
print("b) تعیبط رد ییاهنت یورهدایپ")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

print("9.یش یم هجاوم دیدج تاعالطا اب یتقو")
print("a) یتسه شتشپ قطنم لابند و ینک یم نوش لیلحت")
print("b) هرت مهم تارب شیساسحا ریثات و یلک سح")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    logic += 1
elif answer == "b":
    emotion += 1

print("10. نارگید اب تبحص رد")
print("a) ینک یم تبحص رتشیب")
print("b) ید یم شوگ رتشیب")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

print("✅ امش تیصخش لیلحت:")
if logic >= emotion and logic >= extrovert and logic >= introvert:
    print(" اه هداد ساسا رب ریگ میمصت ، رگ لیلحت :یقطنم پیت")
elif emotion >= logic and emotion >= extrovert and emotion >= introvert:
    print(" بلق اب یریگ میمصت ، لدمه : یساسسحا پیت")
elif extrovert >= introvert:
    print(" لماعت قشاع ف یعامتجا : ارگ نورب پیت")
else:
    print(" تولخ هب دنم هقالع ، مارا : ارگ نورد پیت")

print(" یدرک تکرش تست وت هک نونمم😊")