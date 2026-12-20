def user_exit_program():
    # User enters 'Y' to exit the program, 'N' to return to the main menu
    while True:
        try:
            user_exit_choice = input("Are you sure you want to exit? (Y/N): ").strip().upper()
            if user_exit_choice == "Y": # User has chosen to exit the program
                print("Thank you for using the DVLA Valid Registration Checker. Goodbye!")
                return True
            elif user_exit_choice == "N": # User has chosen not to exit the program
                print("You've chosen not to exit the program, returning to the main menu...")
                return False
        except ValueError:
            print("Invalid input. Please enter a whole number.")

if __name__ == "__main__": # Only executes the user_exit_program function when this file is run directly
    user_exit_program()
