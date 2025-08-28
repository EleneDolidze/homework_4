# #2 პაროლის შეფასება
# ამოცანა: მომხმარებლის შეყვანილი პაროლი შეაფასე 0–10 შკალით: სიგრძე, ციფრები, სიმბოლოები,
# დიდი/პატარა ასოები, განმეორებადი სიმბოლოების არსებობა.
# მოთხოვნები: გამოიტანე “weak/medium/strong”.

def password_score(password):
    score = 0
    symbols = "!@#$%^&*()?{}[]<>/"


    if len(password) >= 8:
        score += 2
    elif len(password) >= 5:
        score += 1


    for char in password:
        if char.isdigit():
            score += 2
            break


    for char in password:
        if char in symbols:
            score += 2
            break


    for char in password:
        if char.isupper():
            score += 1
            break


    if len(password) == len(set(password)):
        score += 2

    return score


while True:
    password = input("Enter your password: ")
    if not password:
        print("Password cannot be empty!")
        continue

    score = password_score(password)
    print("Password score:", score, "/10")

    if score <= 4:
        print("Weak")
    elif score <= 7:
        print("Medium")
    else:
        print("Strong")

    while True:
        again = input("Do you want to enter another password? (Yes/No): ").lower()
        if again == "yes":
            break
        elif again == "no":
            exit()
        else:
            print("Invalid input!")

