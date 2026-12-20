from exit_function import user_exit_function
from dvla_regions import DVLA_Regions

# 3
def user_registration_city():
    # User inputs a valid licence plate, if it doesn't match the set criteria, then code iterates till that criteria is met, uses the DVLA_Regions dictionary to figure out the registration city of the registration number
    while True:
        user_registration = input("Enter the registration number to identify its region: ").strip().upper()
        valid_registration = all([
            len(user_registration) == 7,
            user_registration[:2] in DVLA_Regions,
            user_registration[2:4].isdigit(),
            user_registration[4:7].isalpha(),
        ])
        if valid_registration:
            registration_city = DVLA_Regions[user_registration[:2]]
            print(f"Vehicle is registered in: {registration_city}")
        else:
            print(f"The registration number: {user_registration} is invalid. Please try again using the correct format.")
        if user_exit_function("identify registration regions") == "M":
            return

if __name__ == "__main__": # Only executes the user_registration_city function when this file is run directly
    user_registration_city()
