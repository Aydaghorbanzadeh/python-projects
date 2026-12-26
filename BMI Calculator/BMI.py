
print("----- BMI Calculator -----")

weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

if weight <= 0 or height <= 0:
    print("Invalid weight or height")

else:
    bmi = weight / (height ** 2)

    print("Your BMI:", round(bmi, 2))

    if bmi < 18.5:
        print("Underweight")

    elif bmi < 25:
        print("Normal weight")

    elif bmi < 30:
        print("Overweight")

    else:
        print("Obese")
