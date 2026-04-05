# Geraldine Gallegos Romero     4/5/2026

import random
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

def get_length(name):
    return len(name.strip())

def get_fortune(prompt, age):
    lucky_number = random.randint(1,10)
    if 1 <= lucky_number <= 3:        
        if prompt == "pink":
            category = "Professional Growth"
            message = "You are on the right path to success"
        else:
            category = "Adventure"
            message = "Walk the words you talk and talk the words you walk"
    elif 4 <= lucky_number <= 6:
        if prompt == "green":
            category = "Wellness and Mindfulness"
            message = "Calmness will guide you"
        else:
            category = "Cosmic Insight and Wisdom"
            message = "Your path is bright like the stars"
    elif 7 <= lucky_number <= 9:
        if prompt == "red":
            category = "Personal Growth"
            message = "You are one in a million"
        else:
            category = "Unlucky"
            message = "Good luck next time"
    else:
        if prompt == "blue":
            category = "Prosperity"
            message = "Success and abundance will come"
        else:
            category = "Love"
            message = "You will find love soon"
    # I didin't know if we were supposed to use the colors as if's or to make the text
    # mention the color, for me it made sense to make it as if's
    lucky_percentage = lucky_number / age * 100

    print('%-20s %d' % ("Lucky number: ", lucky_number))
    print('%-20s %s' % ("Fortune category: ", category))
    print('%-20s %.3f' % ("Lucky percentage: ", lucky_percentage))
    print()
    print('%-20s' % ("Your fortune: "))
    print('%s' % (message))
    print()

    return category, message

# User input
# Title
print ("\n" + "*" *47)
print ('%-15s %-15s %15s' % ("*", "FORTUNE TELLER", "*"))
print ("*" *47)

full_name = input("Enter your full name: ")
age = get_positive_age("Enter your age: ")
favorite_color = input("Enter your favorite color: ")

length_name = get_length(full_name) # call of function

# Output
print ("\n" + "!" *47)
print ('%-15s %-15s %15s' % ("!", "YOUR FORTUNE", "!"))
print ("!" *47)
print('%-20s %s' % ("Name: ", full_name.upper()))
print('%-20s %s' % ("Name Length: ", str(length_name) + "  characters"))
print('%-20s %s' % ("Age: ", age))
print('%-20s %s' % ("Favorite color: ", favorite_color.lower()))
category, message = get_fortune(favorite_color, age)

# Print to txt file
with open("fortune_output.txt", "w") as f:
    f.write(f"Name: {full_name.upper()}\n")
    f.write(f"Fortune category: {category}\n")
    f.write(f"Your fortune: {message}\n")
print ("\n" + "=" *47)
print ('%-15s' % (" Fortune saved to fortune_output.txt"))
print ("=" *47)
print ("\n" + "=" *47)
print ('%-15s' % (" Goodbye " + full_name + " Have a nice day!"))
print ("=" *47)

