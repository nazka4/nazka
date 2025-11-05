#import sys
#print(sys.argv)
# وقتی برنامه رو باز می‌کنی و چندتا چیز بهش می‌دی (مثلاً توی خط فرمان)، با sys.argv اون‌ها رو می‌تونی بخونی.

from pyfiglet import Figlet #figlet:ابزار خط فرمان در سیستم عامل های یونیکس/لینوکس.
import sys #pyfiglet:کتابخانه پایتون است که همان قابلیت‌های فیگلِت را در محیط پایتون فراهم میکند.
import random #کاربردpyfiglet:مناسب برای برنامه‌نویسانی است که می‌خواهند متن‌های هنری را در اسکریپت‌های پایتون تولید کنند.
figlet = Figlet()
fonts_list = figlet.getFonts() #getFonts:لیستی از فونت هایی که وجود دارند.
if len(sys.argv) == 1: #وقتی آرگومان نداری  برنامه به جای گرفتن فونت از آرگومان خودش یک فونت تصادفی انتخاب می‌کنه و چاپ می‌کنه.
    font = random.choice(fonts_list) #یعنی خروجی برنامه اسم فونت است نه اسم اسکریپت.
    print(font)
if len(sys.argv) == 3:
    if sys.argv[1] == "-f" or sys.argv == "--font":
        if sys.argv[2] in fonts_list:
            font = sys.argv[2]
        else:
            sys.exit("invalid command-line argument")
    else:
        sys.exit("provide -f or --font as second command-line argument")
if len(sys.argv) == 2:
    sys.exit("too many command-line arguments")
#اگر فقط می‌خواهید در ترمینال متن هنری تولید کنید فیگلِت کافی است اما اگر در حال توسعه یک برنامه پایتونی هستید و می‌خواهید این قابلیت را درون برنامه داشته باشید پای فیگلِت انتخاب مناسبتری است چون انعطاف‌ پذیرتر و قابل برنامه‌ریزی است:نکته.
s = input("type: ")
f = figlet.setFont(font=font)
print(figlet.renderText(s))