weight = float(input("What is your weight in kg? "))
height = float(input("What is your height in cm? "))

height_in_meter = height/100
bmi = weight / (height_in_meter ** 2)

if(bmi < 18.5):
    print(f"Your BMI is {bmi} and You are underweight");
elif(bmi < 25):
    print(f"Your BMI is {bmi} andYou are normal");
elif(bmi < 30):
    print(f"Your BMI is {bmi} andYou are obese");
else:
    print("You are obese");