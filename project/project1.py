print("👋 یدموا شوخ تیصخش تست هب")
print("نک فشک ور تتیصخش ، هداس لاوس دنچ هب خساپ اب طقف😉\n")


#امتیاز هر تیپ شخصیتی
logic = 0
emotion = 0
extrovert = 0
introvert = 0

#سوال‌ها
# سوال 1
print("1.؟ینک یم راکیچ ، یراد دازا تقو")
print("a) مر یم نوریب ناتسود اب")
print("b) منوخیم باتک هنوخ رد")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

# سوال 2
print("\n2. مهم میمصت اب ههجاوم رد...")
print("a) مریم ولج یقطنم لیلحت اب")
print("b) منک یم دامتعا مینورد سح هب")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    logic += 1
elif answer == "b":
    emotion += 1

# سوال 3
print("\n3. یریگ یم رارق  عمج رد یتقو...")
print("a) ینک یم عورش ور وگ و تفگ")
print("b) یدب شوگ ید یم حیجرت")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

# سوال 4
print("\n4. یتسه تحاران یتقو...")
print("a) یایم رانک تتاساسحا اب")
print("b) ینک شلح یقطنم ینکیم شالت")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    emotion += 1
elif answer == "b":
    logic += 1
# کارهای مستقل و تمرکزی
# سوال 5
print("\n5. ؟یدب ماجنا یراک عون هچ ید یم حیجرت")
print("a) دایز لماعت اب یهورگ یاهراک")
print("b) یزکرمت و لقتسم یاهراک")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

# سوال 6
print("\n6. یش یم فالتخا راچد یسک اب یتقو...")
print("a) سعی می‌کنی احساساتش رو درک کنی")
print("b) ینک یم دروخرب عوضوم اب یقطنم")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    emotion += 1
elif answer == "b":
    logic += 1

# سوال 7
print("\n7. هنازور یزیرهمانرب رد...")
print("a) ینک یم یدنب نامز تقد اب ور زیچ همه")
print("b) ینک دامتعا تاهظحل ساسحا هب ید یم حیجرت")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    logic += 1
elif answer == "b":
    emotion += 1

# سوال 8
print("\n8. ؟یرب یم تذل رتشیب تیلاعف مودک زا...")
print("a) داش یاه عمج رد تکش")
print("b) تعیبط رد ییاهنت یورهدایپ")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

# سوال 9
print("\n9. یش یم هجاوم دیدج تاعالطا اب یتقو...")
print("a) یتسه شتشپ قطنم لابند و ینک یم نوش لیلحت")
print("b) هرت مهم تارب شیساسحا ریثات و یلک سح")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    logic += 1
elif answer == "b":
    emotion += 1

# سوال 10
print("\n10. نارگید اب تبحص رد...")
print("a) بیشتر صحبت می‌کنی")
print("b) ید یم شوگ رتشیب")
answer = input("امش باختنا(a/b): ")
if answer == "a":
    extrovert += 1
elif answer == "b":
    introvert += 1

#مرحله نتیجه‌گیری
print("\n✅ امش تیصخش لیلحت:")
if logic >= emotion and logic >= extrovert and logic >= introvert:
    print("🎯 اه هداد ساسا رب ریگ میمصت ، رگ لیلحت :یقطنم پیت")
elif emotion >= logic and emotion >= extrovert and emotion >= introvert:
    print("💖 بلق اب یریگ میمصت ، لدمه : یساسسحا پیت")
elif extrovert >= introvert:
    print("🌐 لماعت قشاع ف یعامتجا : ارگ نورب پیت")
else:
    print("🌙 تولخ هب دنم هقالع ، مارا : ارگ نورد پیت")

print(" یدرک تکرش تست وت هک نونمم😄")