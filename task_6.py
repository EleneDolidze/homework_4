# #6 სორტირება
# მომხმარებელს შემოჰყავს რიცხვები თითო გამოტოვებით, (ულიმიტოდ რამდენიც უნდა) პროგრამა
# სთავაზობს როგორ უნდა რომ დაუსორტირდეს აღნიშნული: კლებადობით, ზრდადობით, random-ად,
# მხოლოდ უნიკალური მონაცემები დატოვოს. რომელსაც აირჩევს უნდა გამოვიდეს ზუსტად ისე
# დალაგებული სია.


import random
while True:
    numbers = []


    while True:
        user_input = input("Enter a number (or type 'stop' to finish): ")
        if user_input.lower() == "stop":
            break
        if user_input.isdigit():
            numbers.append(int(user_input))
        else:
            print(f"'{user_input}' is not a number! Please enter a valid number.")

    print("You entered:", numbers)


    if not numbers:
        print("No numbers entered. Let's try again.")
        continue


    print("How do you want to sort your numbers?")
    print("1 - Ascending")
    print("2 - Descending")
    print("3 - Random")
    print("4 - Unique only")

    choice = input("Enter 1, 2, 3, or 4: ")

    if choice == "1":
        print("Ascending order:", sorted(numbers))
    elif choice == "2":
        print("Descending order:", sorted(numbers, reverse=True))
    elif choice == "3":
        random_order = list(numbers)
        random.shuffle(random_order)
        print("Random order:", random_order)
    elif choice == "4":
        unique_numbers = list(set(numbers))
        print("Unique numbers:", unique_numbers)
    else:
        print("Invalid choice!")


    again = input("Do you want to enter new numbers? (Yes/No): ").lower()
    if again != "yes":
        print("Goodbye!")
        break
