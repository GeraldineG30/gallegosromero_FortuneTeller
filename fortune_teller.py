# Geraldine Gallegos Romero     4/5/2026

# Functions
def get_positive_age(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a positve number")
        except ValueError:
            print("That is not a valid number")

# User input
# Title
print ("\n" + "*" *40)
print ('%-15s %-15s %15s' % ("*", "FORTUNE TELLER", "*"))

full_name = input("Enter your full name: ")
age = get_positive_age("Enter your age: ")
favorite_color = input("Enter your favorite color: ")

print(favorite_color.lower())
