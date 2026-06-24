# WEEK 1 ASSIGNMENTS

print("===== WEEK 1 PYTHON ASSIGNMENTS =====")
print("1. Temperature Converter")
print("2. Student Grade Calculator")
print("3. Even/Odd & Prime Number Checker")

choice = input("Enter your choice (1-3): ")

# Assignment 1
if choice == "1":
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32

    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = celsius_to_fahrenheit(celsius)

    print("Temperature in Fahrenheit:", fahrenheit)

# Assignment 2
elif choice == "2":
    mark1 = float(input("Enter Mark 1: "))
    mark2 = float(input("Enter Mark 2: "))
    mark3 = float(input("Enter Mark 3: "))

    average = (mark1 + mark2 + mark3) / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("Average:", average)
    print("Grade:", grade)

# Assignment 3
elif choice == "3":
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

    if num > 1:
        is_prime = True

        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print("Prime Number")
        else:
            print("Not a Prime Number")
    else:
        print("Not a Prime Number")

else:
    print("Invalid Choice")
