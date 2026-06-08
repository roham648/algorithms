# یک دیکشنری خالی بیرون از تابع می‌سازیم تا تاریخچه پیام‌های همه کاربرها را ذخیره کند
# شکل این دیکشنری اینطوری خواهد شد: { user_id: [timestamps] }
user_history = {}

def is_allowed(user_id, timestamp):
    # قدم اول: اگر این کاربر اولین بار است که پیام می‌دهد، یک لیست خالی برایش می‌سازیم
    if user_id not in user_history:
        user_history[user_id] = []
    
    # دسترسی به لیست زمان‌های همین کاربر خاص
    timestamps_list = user_history[user_id]
    
    # قدم دوم: پاک کردن زمان‌های قدیمی (سوخت شده)
    # تا زمانی که لیستی وجود دارد و زمانِ اولین پیامِ لیست قدیمی‌تر از ۱۰ ثانیه است...
    while len(timestamps_list) > 0 and (timestamp - timestamps_list[0] > 10):
        # با دستور pop(0) اولین و قدیمی‌ترین زمان را از ابتدای لیست حذف می‌کنیم
        timestamps_list.pop(0)
        
    # قدم سوم: تصمیم‌گیری برای اجازه دادن یا بلاک کردن
    # حالا که لیست پاک‌سازی شد، چک می‌کنیم ببینیم تعداد پیام‌های ۱۰ ثانیه اخیر چندتاست
    if len(timestamps_list) < 3:
        # اگر کمتر از ۳ تا بود، یعنی مجاز است! زمان جدید را به لیستش اضافه می‌کنیم
        timestamps_list.append(timestamp)
        return True
    else:
        # اگر همین الان ۳ تا پیام توی ۱۰ ثانیه اخیر داشته باشد، پیام جدید رد می‌شود
        return False


# --- 🧪 دیتای تست برای آزمایش کد ---
print(is_allowed(555, 1))   # پیام اول در ثانیه 1 -> True
print(is_allowed(555, 3))   # پیام دوم در ثانیه 3 -> True
print(is_allowed(555, 5))   # پیام سوم در ثانیه 5 -> True
print(is_allowed(555, 7))   # پیام چهارم در ثانیه 7 -> False ❌ (بلاک)
print(is_allowed(555, 9))   # پیام پنجم در ثانیه 9 -> False ❌ (بلاک)
print(is_allowed(555, 12))  # پیام در ثانیه 12 -> True (چون ثانیه 1 منقضی شده)
print(is_allowed(777, 13))  # کاربر جدید مریم -> True