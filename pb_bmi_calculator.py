"""
This python script calculate BMI of person based on height and weight

"""

def calculate_bmi():
    user_height = float(input("Enter your height in meters (e.g 1.24): "))
    user_weight = float(input("Enter your height in kilograms (e.g 70): "))

    # Calculating BMI
    bmi_index = user_weight /(user_height **2)

    if bmi_index < 18.5:
        category ="Underweight"
    elif bmi_index < 25:
        category ="Normal weight"
    elif bmi_index < 30:
        category ="Overweight"
    else:
        category ="Obese"

    # displaying result 
    print()
    print(f'Your BMI is {bmi_index:.1f}')
    print(f'Category: {category}')


if __name__ =="__main__":
    calculate_bmi()