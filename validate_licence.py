from exit_function import user_exit_function
from dvla_regions import DVLA_Regions

# 1
def user_validate_licence():

    # User inputs licence plate, which is stripped for whitespaces, and forced into all caps, if it means all that's in valid registration then the licence plate is valid, else it output the licence plate is invalid
    while True:
            user_registration = input("Enter the registration number to validate: ").strip().upper()
            valid_registration = all([
                len(user_registration) == 7,
                user_registration[:2] in DVLA_Regions,
                user_registration[2:4].isdigit(),
                user_registration[4:].isalpha()
            ])
            if valid_registration:
                print(f"The registration number: {user_registration} is valid.")
            else:
                print(f"The registration number: {user_registration} is invalid. Please try again using the correct format.")

            if user_exit_function("validate registration numbers") == "M":
                return

if __name__ == "__main__": # Only executes the user_validate_licence function when this file is run directly
    user_validate_licence()
