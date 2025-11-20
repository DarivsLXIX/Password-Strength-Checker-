#Loop it
while True:
    #Ask for password
    password = input("Enter your password: ")

    #Set up a score
    score = 0

    #Check for uppercase
    if any(char.isupper() for char in password):
        score += 1

    #Check for lowercase
    if any(char.islower() for char in password):
        score += 1

    #Check for digits
    if any(char.isdigit() for char in password):
        score += 1

    #Check for special characters
    specials = '!@#$%^&*()_+-={}[]|;:"<>,./?'
    if any(char in specials for char in password):
        score += 1

    #Check for length
    if len(password) >= 8:
        score += 1

    #Determine strength
    if score <= 2:
        strength = 'Weak'
    elif score == 3 or score == 4:
        strength = 'Moderate'
    else:
        strength = 'Strong'

    #Print results
    print("Score:", score, "/5")
    print("Strength:", strength)

    #Ask if user wants to check another password
    again = input("Check another password? (y/n): ")
    if again.lower() != 'y':
        break