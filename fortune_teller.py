# Geraldine Gallegos Romero     4/5/2026

# Functions
def get_positive_age(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a positve number.")
        except ValueError:
            print("That is not a valid number.")

def get_length(prompt):
    return len(prompt)
    

# User input
# Title
print ("\n" + "*" *47)
print ('%-15s %-15s %15s' % ("*", "FORTUNE TELLER", "*"))
print ("*" *47)

full_name = input("Enter your full name: ")
age = get_positive_age("Enter your age: ")
favorite_color = input("Enter your favorite color: ")

length_name = get_length(full_name)

# Output
print ("\n" + "!" *47)
print ('%-15s %-15s %15s' % ("!", "YOUR FORTUNE", "!"))
print ("!" *47)
print('%10s %15s' % ("Name: ", full_name.upper()))
print('%17s %17s' % ("Name Length: ", str(length_name) + "  characteres"))
print('%9s %13s' % ("Age: ", age))
print('%20s %4s' % ("Favorite color: ", favorite_color.lower()))

