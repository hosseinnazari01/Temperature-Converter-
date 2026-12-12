while True:
    print("================================")
    print("TEMPERATURE CONVERTER")
    print("================================")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")
    choice = int(input("Choose an option (1-7): "))
  
    if choice == 1:
        celsius = float(input("Enter Celsius: "))

        if celsius < -273.15:
            print("Invalid Temperature!")
        else:
            fahrenheit = (celsius * 9 / 5) + 32
            print("Result:", fahrenheit)

    elif choice == 2:
        fahrenheit = float(input("Enter Fahrenheit: "))

        if fahrenheit < -459.67:
            print("Invalid Temperature!")
        else:
            celsius = (fahrenheit - 32) * 5 / 9
            print("Result:", celsius)

    elif choice == 3:
        celsius = float(input("Enter Celsius: "))

        if celsius < -273.15:
            print("Invalid Temperature!")
        else:
            kelvin = celsius + 273.15
            print("Result:", kelvin)

    elif choice == 4:
        kelvin = float(input("Enter Kelvin: "))

        if kelvin < 0:
            print("Invalid Temperature!")
        else:
            celsius = kelvin - 273.15
            print("Result:", celsius)

    elif choice == 5:
        fahrenheit = float(input("Enter Fahrenheit: "))

        if fahrenheit < -459.67:
            print("Invalid Temperature!")
        else:
            kelvin = (fahrenheit - 32) * 5 / 9 + 273.15
            print("Result:", kelvin)

    elif choice == 6:
        kelvin = float(input("Enter Kelvin: "))

        if kelvin < 0:
            print("Invalid Temperature!")
        else:
            fahrenheit = (kelvin - 273.15) * 9 / 5 + 32
            print("Result:", fahrenheit)

    elif choice == 7:
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")
