راهنمای راه‌اندازی فقط با گوشی اندروید

پیش‌نیاز:
- Chrome روی گوشی
- حساب GitHub
- حساب Render
- کلید API از داشبورد Agnes

۱) فایل ZIP را در گوشی دانلود و از حالت فشرده خارج کنید.
۲) در Chrome وارد GitHub شوید و یک مخزن جدید (New repository) بسازید.
۳) فایل‌های index.html، server.py و requirements.txt را از داخل پوشه استخراج‌شده به مخزن اضافه کنید. README_FA.txt اختیاری است.
   در صفحه مخزن از Add file > Upload files استفاده کنید.
۴) وارد Render شوید و با GitHub ثبت‌نام/اتصال را انجام دهید.
۵) در Render گزینه New > Web Service را بزنید و مخزن GitHub را انتخاب کنید.
۶) تنظیمات سرویس:
   - Runtime: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: uvicorn server:app --host 0.0.0.0 --port $PORT
   - Instance Type: Free
۷) در بخش Environment Variables یک متغیر اضافه کنید:
   Key: AGNES_API_KEY
   Value: کلید API خودت
   کلید را فقط همین‌جا در Render وارد کن، نه در GitHub، نه در HTML و نه در چت.
۸) روی Deploy بزن و صبر کن تا سرویس آماده شود. Render بهت یک آدرس HTTPS می‌دهد؛ آن را با Chrome گوشی باز کن.

ملاحظات:
- Render Free ممکن است پس از ۱۵ دقیقه بی‌کاری خاموش/خواب شود و اولین درخواست بعدی حدود یک دقیقه یا بیشتر طول بکشد.
- اعتبار، قیمت، سهمیه و رایگان‌بودن مدل ویدیویی Agnes ممکن است تغییر کند. قبل از تولید، داشبورد Agnes را بررسی کن.
- مدل پیش‌فرض این بسته agnes-video-2.5-flash با خروجی 720P است.
- اگر حساب یا مدل اجازه تولید ندهد، خطا در صفحه نشان داده می‌شود.
- فایل APK نیست؛ وب‌اپ است و در Chrome اجرا می‌شود.
