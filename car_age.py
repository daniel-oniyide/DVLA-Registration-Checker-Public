from datetime import datetime
from exit_function import user_exit_function
from dvla_regions import DVLA_Regions

# 2
def user_car_age():
    # User inputs a valid registration number, if invalid must keep inputting till a set criteria is met, registration number is used to calculate the vehicle year of manufacture and age.
    while True:
        user_registration = input("Enter the registration number to estimate the vehicle's age: ").strip().upper()
        valid_registration = all([
                len(user_registration) == 7,
                user_registration[:2] in DVLA_Regions,
                user_registration[2:4].isdigit(),
                user_registration[4:7].isalpha()])
        current_year = datetime.now().year
        if valid_registration:
            age_identifier_year = int(user_registration[2:4])
            if age_identifier_year >= 50:
                registration_year = 2000 + (age_identifier_year % 50)
                print(f"The estimated age of vehicle: {current_year - registration_year}\nThe vehicles manufacture year: {registration_year}")
            else:
                registration_year = 2000 + age_identifier_year
                if registration_year > current_year:
                    print("Invalid registration number: future age identifier.")
                else:
                    print(f"The estimated age of vehicle: {current_year - registration_year}\nThe vehicles manufacture year: {registration_year}")
        else:
            print(f"The registration number: {user_registration} is invalid. Please try again using the correct format.")
        if user_exit_function("determine vehicle ages") == "M":
            return

if __name__ == "__main__": # Only executes the user_car_age function when this file is run directly
    user_car_age()
