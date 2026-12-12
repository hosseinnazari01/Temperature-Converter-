# 🌡Temperature-Converter-

A command-line application built with Python 3 that allows users to convert temperatures between Celsius, Fahrenheit, and Kelvin.

This project provides an interactive menu where users can select a conversion type, enter a temperature, and receive the calculated result. It also includes temperature validation to prevent physically invalid values below absolute zero.

---

📌 About The Project

The Temperature Converter is a beginner-level Python project developed to practice fundamental programming concepts through a practical application.

The program runs in a continuous loop, displays a menu of available conversions, processes the user's selection, and calculates the corresponding temperature.

The application continues running until the user chooses the Exit option.

---

✨ Features

- Convert Celsius to Fahrenheit.
- Convert Fahrenheit to Celsius.
- Convert Celsius to Kelvin.
- Convert Kelvin to Celsius.
- Convert Fahrenheit to Kelvin.
- Convert Kelvin to Fahrenheit.
- Validate temperature inputs using absolute zero limits.
- Interactive command-line menu.
- Continuous execution using a "while" loop.
- Exit functionality.

---

🔄 Supported Conversions

No.| Conversion
1| Celsius → Fahrenheit
2| Fahrenheit → Celsius
3| Celsius → Kelvin
4| Kelvin → Celsius
5| Fahrenheit → Kelvin
6| Kelvin → Fahrenheit

---

🧮 Conversion Formulas

The application uses the following mathematical formulas:

1. Celsius to Fahrenheit

"F = (C × 9/5) + 32"

2. Fahrenheit to Celsius

"C = (F - 32) × 5/9"

3. Celsius to Kelvin

"K = C + 273.15"

4. Kelvin to Celsius

"C = K - 273.15"

5. Fahrenheit to Kelvin

"K = (F - 32) × 5/9 + 273.15"

6. Kelvin to Fahrenheit

"F = (K - 273.15) × 9/5 + 32"

---

🛡️ Temperature Validation

The program checks temperature values against the physical limit known as Absolute Zero.

Temperature Unit| Absolute Zero
Celsius| -273.15 °C
Fahrenheit| -459.67 °F
Kelvin| 0 K

If the user enters a temperature below these limits, the program displays:

Invalid Temperature!

---

🖥️ Example Output

================================
TEMPERATURE CONVERTER
================================
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Celsius to Kelvin
4. Kelvin to Celsius
5. Fahrenheit to Kelvin
6. Kelvin to Fahrenheit
7. Exit

Choose an option (1-7): 1
Enter Celsius: 25
Result: 77.0

---

⚙️ Technologies Used

- Programming Language: Python 3
- Development Environment: Visual Studio Code
- Operating System: Ubuntu Linux

---

📂 Project Structure

Temperature-Converter/
│
├── main.py
└── README.md

---

🚀 How to Run

1. Clone the repository

git clone YOUR_REPOSITORY_URL

2. Open the project directory

cd Temperature-Converter

3. Run the application

python3 main.py

No external Python libraries are required.

---

📚 Concepts Practiced

This project helped me practice the following Python fundamentals:

- Variables and data types
- User input and output
- Type conversion ("int", "float")
- Conditional statements ("if", "elif", "else")
- Loops ("while")
- Basic mathematical operations
- Input validation
- Program flow control ("break")

---

🎯 Project Status

Completed ✅

Beginner Python Project – Project 05

---

👨‍💻 Author

Hossein Nazari

Computer Engineering Student | Python Learner

GitHub: "hosseinnazari01" (https://github.com/hosseinnazari01)

---

Learn Today, Build Tomorrow. 🚀




🌡️ مبدل دما (Temperature Converter)


یک برنامه خط فرمان (Command-Line Application) توسعه‌یافته با زبان برنامه‌نویسی Python 3 که امکان تبدیل دما بین سه واحد سلسیوس، فارنهایت و کلوین را فراهم می‌کند.


این پروژه دارای یک منوی تعاملی است که به کاربران اجازه می‌دهد نوع تبدیل را انتخاب کنند، مقدار دما را وارد کنند و نتیجه محاسبه را دریافت کنند. همچنین، با استفاده از اعتبارسنجی دما، از پذیرش مقادیر غیرمعتبر پایین‌تر از صفر مطلق جلوگیری می‌شود.



📌 درباره پروژه (About The Project)


مبدل دما یک پروژه مقدماتی پایتون است که با هدف تمرین و تقویت مفاهیم پایه برنامه‌نویسی و از طریق ساخت یک برنامه کاربردی توسعه داده شده است.


برنامه در یک حلقه پیوسته اجرا می‌شود، منوی تبدیل دما را نمایش می‌دهد، انتخاب کاربر را دریافت می‌کند و محاسبات مربوط به تبدیل دما را انجام می‌دهد.


اجرای برنامه تا زمانی ادامه پیدا می‌کند که کاربر گزینه خروج (Exit) را انتخاب کند.



✨ امکانات (Features)




تبدیل سلسیوس به فارنهایت


تبدیل فارنهایت به سلسیوس


تبدیل سلسیوس به کلوین


تبدیل کلوین به سلسیوس


تبدیل فارنهایت به کلوین


تبدیل کلوین به فارنهایت


اعتبارسنجی مقادیر دما بر اساس محدودیت صفر مطلق


منوی تعاملی خط فرمان


اجرای مداوم برنامه با استفاده از حلقه while


قابلیت خروج از برنامه





🔄 تبدیل‌های پشتیبانی‌شده (Supported Conversions)




شماره
نوع تبدیل




1
سلسیوس → فارنهایت


2
فارنهایت → سلسیوس


3
سلسیوس → کلوین


4
کلوین → سلسیوس


5
فارنهایت → کلوین


6
کلوین → فارنهایت





🧮 فرمول‌های تبدیل دما (Conversion Formulas)


این برنامه برای تبدیل واحدهای دما از فرمول‌های ریاضی زیر استفاده می‌کند:


۱. سلسیوس به فارنهایت


F = (C × 9/5) + 32


۲. فارنهایت به سلسیوس


C = (F - 32) × 5/9


۳. سلسیوس به کلوین


K = C + 273.15


۴. کلوین به سلسیوس


C = K - 273.15


۵. فارنهایت به کلوین


K = (F - 32) × 5/9 + 273.15


۶. کلوین به فارنهایت


F = (K - 273.15) × 9/5 + 32



🛡️ اعتبارسنجی دما (Temperature Validation)


برنامه مقادیر واردشده را بر اساس یک محدودیت فیزیکی به نام صفر مطلق (Absolute Zero) بررسی می‌کند.




واحد دما
مقدار صفر مطلق




سلسیوس
-273.15 °C


فارنهایت
-459.67 °F


کلوین
0 K




اگر کاربر مقداری کمتر از حد صفر مطلق وارد کند، برنامه پیام زیر را نمایش می‌دهد:


Invalid Temperature!


این قابلیت از انجام محاسبات برای مقادیر دمایی غیرمعتبر جلوگیری می‌کند.



🖥️ نمونه خروجی برنامه (Example Output)


================================
TEMPERATURE CONVERTER
================================
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Celsius to Kelvin
4. Kelvin to Celsius
5. Fahrenheit to Kelvin
6. Kelvin to Fahrenheit
7. Exit

Choose an option (1-7): 1
Enter Celsius: 25
Result: 77.0




⚙️ فناوری‌های استفاده‌شده (Technologies Used)




زبان برنامه‌نویسی: Python 3


محیط توسعه: Visual Studio Code


سیستم‌عامل: Ubuntu Linux





📂 ساختار پروژه (Project Structure)


Temperature-Converter/
│
├── main.py
└── README.md




🚀 نحوه اجرا (How to Run)


۱. دریافت مخزن پروژه (Clone the Repository)


git clone YOUR_REPOSITORY_URL



۲. ورود به پوشه پروژه


cd Temperature-Converter



۳. اجرای برنامه


python3 main.py



برای اجرای این پروژه نیازی به نصب هیچ کتابخانه خارجی پایتون نیست.



📚 مفاهیم تمرین‌شده (Concepts Practiced)


در این پروژه، مفاهیم پایه و کاربردی زبان برنامه‌نویسی پایتون را تمرین کردم:




متغیرها و انواع داده (Variables and Data Types)


دریافت ورودی و نمایش خروجی (Input and Output)


تبدیل نوع داده‌ها (int و float)


دستورات شرطی (if، elif و else)


حلقه‌های تکرار (while)


عملیات و محاسبات ریاضی


اعتبارسنجی ورودی‌ها (Input Validation)


کنترل جریان اجرای برنامه (break)





🎯 وضعیت پروژه (Project Status)


تکمیل‌شده (Completed) ✅


پروژه مقدماتی پایتون – شماره ۰۵



👨‍💻 توسعه‌دهنده (Author)


Hossein Nazari


دانشجوی مهندسی کامپیوتر | علاقه‌مند و یادگیرنده برنامه‌نویسی پایتون


گیت‌هاب: hosseinnazari01



یاد بگیر امروز، بساز برای فردا. 🚀


Learn Today, Build Tomorrow.


