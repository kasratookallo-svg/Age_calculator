import datetime

def calculate_age(birth_date_str: str) -> int | str:
    """
    محاسبه سن بر اساس تاریخ تولد و تاریخ مرجع (امروز).
    در صورت نامعتبر بودن فرمت/مقدار تاریخ یا قرار داشتن در آینده، 'WRONG' برمی‌گرداند.
    """
    DATE_FORMAT = "%Y/%m/%d"
    REFERENCE_DATE = datetime.date.today()  # تاریخ مرجع: امروز

    # 1) اعتبارسنجی و تبدیل تاریخ
    try:
        birth_date = datetime.datetime.strptime(birth_date_str.strip(), DATE_FORMAT).date()
    except ValueError:
        return "WRONG"

    # 2) تاریخ تولد نباید در آینده باشد
    if birth_date > REFERENCE_DATE:
        return "WRONG"

    # 3) محاسبه سن
    age = REFERENCE_DATE.year - birth_date.year
    if (birth_date.month, birth_date.day) > (REFERENCE_DATE.month, REFERENCE_DATE.day):
        age -= 1

    return age

# نمونه اجرا: کاربر ورودی می‌دهد
user_input = input("Enter Your Birth_Date : (yyyy/mm/dd) ").strip()  # مثال: 2027/01/01
print(f"Your current Age is {calculate_age(user_input)}")


"""
برنامه‌ای بنوسید که با استفاده از کلاس کتابخانه
datetime
 در پایتون سن یک فرد را بدهد. در صورتی که تاریخ ورودی درست نبود، کلمه‌ی
 Wrong
 را در خروجی چاپ کند. فرمت تاریخ به صورت 
 yyyy/mm/dd 
 می‌باشد. (به طور نمونه در صورتی که برای ماه 15 را وارد کند به دلیل آنکه تنها 12 ماه داریم. در خروجی باید
 Wrong
 چاپ کند. همین موضوع در مورد تعداد روز نیز صدق می کند و حداکثر 31 می باشد)

توجه: ورودی و خروجی نمونه‌ی زیر مربوط به اجرای برنامه در تاریخ 2019/02/01 است.

ورودی نمونه:
1995/02/03
خروجی نمونه: 
24

"""