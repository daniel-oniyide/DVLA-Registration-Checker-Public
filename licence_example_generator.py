import random
import time
from string import ascii_uppercase
from exit_function import user_exit_function
from dvla_regions import DVLA_Regions

# I learnt that random.choice() selects a random element from a sequence.
# Converting DVLA_Regions into a list allows me to randomly select a dictionary key.
# random.randint() generates a random integer between two inclusive boundaries.
# random.choices() selects multiple random elements from a sequence.
# ascii_uppercase contains all 26 uppercase English letters.
# k=3 specifies the number of characters to select.
# "".join() combines the selected characters into a single string without spaces.
# I learnt that sleep() temporarily pauses program execution
# for a specified number of seconds before continuing.

# 4
def user_generate_license():
    while True:
        region = random.choice(list(DVLA_Regions))
        age = random.randint(10,26)
        letters = "".join(random.choices(ascii_uppercase, k=3))
        print(f"Example of registration number: {region}{age}{letters}")
        # An f-string allows me to combine variables into a single formatted string without manually converting integers into strings or using concatenation.

        time.sleep(0.5)
        if user_exit_function("generate registration numbers") == "M":
            return

if __name__ == "__main__": # Only executes the user_generate_license function when this file is run directly
    user_generate_license()
