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
