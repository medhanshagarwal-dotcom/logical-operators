height=float(input("Enter your height in m: "))
weight=float(input("Enter your height in kg: "))
bmi=weight / height**2

print("Your BMI is ", bmi)

if bmi<=18.4:
    print("You are under wieght")
elif bmi<=24.4:
    print("You are healthy")
elif bmi<=29.4:
    print("You are overweight")
elif bmi<=34.4:
    print("You are very overweight")
elif bmi<=39.4:
    print("You are obese")
else:
    print("You are very obese")