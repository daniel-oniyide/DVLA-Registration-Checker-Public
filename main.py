from exit_program import user_exit_program
from validate_licence import user_validate_licence
from licence_example_generator import user_generate_license
from registration_city import user_registration_city
from car_age import user_car_age

def main_menu():
    # Displays the main menu to the user and shows all available functions.
    while True:
        menu_options = {
            1: user_validate_licence,
            2: user_car_age,
            3: user_registration_city,
            4: user_generate_license,
            5: user_exit_program
        }
        options = ["Validate a registration number",
                    "Determine the vehicle's age",
                    "Identify the registration region",
                    "Generate an example registration",
                    "Exit program"]
        print("""
==============================
DVLA License Checker
==============================""")
        for num, item in enumerate(options, start=1):
            print(f"{num}. {item}")
        print("==============================")
        try:
            user_input = int(input(f"Enter a number between 1-{len(options)} for the service required: "))
            if 1 <= user_input <= 5:
                if user_input in menu_options:
                    menu_options[user_input]()
            else:
                print(f"Invalid option, You've entered an a number outside the accept range of 1-{len(options)}.")
        except ValueError:
            print("Invalid option, please try again and enter a number.")

if __name__ == "__main__":  # Only executes the main_menu function when this file is run directly
    main_menu()
