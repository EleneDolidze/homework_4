# #1 დაწერეთ პაროლის გენერატორი.
# დავალების შესრულებაში დაგეხმარებათ: random მოდული, while ან for ციკლი, list,
# სტრიქონის ფორმატირება.
# input ის მეშვეობით უნდა შეგვეძლოს მითითება რა სიგრძის პაროლი გვინდა და რა
# სიმბოლეობიდან გენერირდება იგი: პაროლის სიგრძეს ირჩევს მომხმარებელი, უნდა თუ
# არა სიმბოლოები, რიცხვები, დიდი/პატარა ასოები (ლათინურად) თუ ქართულს შემოიტანს
# უნდა დაუწერო რომ “შეიყვანე მხოლოდ ლათინური ასოები”

import random

latin_letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
digits = list("0123456789")
symbols = list("!@#$%^&*()?/<>[]|")

chars = []


while True:
    use_letters = input("Use latin letters? (Yes/No): ").lower()
    if use_letters == "yes":
        chars += latin_letters
        break
    elif use_letters == "no":
        break
    else:
        print("Enter Yes or No only!")


while True:
    use_numbers = input("Use numbers? (Yes/No): ").lower()
    if use_numbers == "yes":
        chars += digits
        break
    elif use_numbers == "no":
        break
    else:
        print("Enter Yes or No only!")


while True:
    use_symbols = input("Use symbols? (Yes/No): ").lower()
    if use_symbols == "yes":
        chars += symbols
        break
    elif use_symbols == "no":
        break
    else:
        print("Enter Yes or No only!")


if not chars:
    print("You must choose at least one option!")
else:
    password_length = int(input("Enter password length: "))
    password = ""
    for i in range(password_length):
        password += random.choice(chars)

    print("Your password is:", password)


