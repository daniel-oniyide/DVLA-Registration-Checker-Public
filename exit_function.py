def user_exit_function(activity):
    # Once a function has been completed, the user is sent here to figure out whether they want to continue using the function or return to the main menu
    while True:
        options = ["C","M"]
        user_choice = input(f"Enter 'C' to continue {activity} or 'M' to return to the main menu: ").strip().upper()
        if user_choice in options:
            if user_choice == "C":
                print(f"\nYou've chosen to not exit the function, returning to {activity}.")
                return user_choice
            if user_choice == "M":
                print("\nReturning to the main menu...")
                return user_choice
        else:
            print("Invalid option. Please enter 'C' to continue or 'M' to return to the main menu.")
if __name__ == "__main__": # Only executes the user_exit_function function when this file is run directly
    user_exit_function(activity=None)
