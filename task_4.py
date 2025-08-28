# #4 პალინდრომი
# ამოცანა: შეამოწმე, არის თუ არა შეყვანილი ტექსტი პალინდრომი (მხოლოდ ასოები/ციფრები). თუ
# არაა, შესთავაზე ყველაზე ახლო პალინდრომი ერთი სიმბოლოს ჩასმით/წაშლით.

#word[:-1] -- სიტყვას აშორებს ბოლო letter-ს
#word[::-1] -- სიტყვას აბრუნებს
#word[-1] -- იღებს ბოლო letter-ს სიტყვიდან

def palindrome(word):
    if word == word[::-1]:
        print(f"'{word}' is a palindrome!")
    else:
        print(f"'{word}' is not a palindrome!")
        if word[:-1] == word[:-1][::-1] or word[-1] == word[-1][::-1]:
            ideas = input("I can give you ideas how to make your word palindrome (Yes/No): ")
            if ideas.lower() == "yes":
                if word[:-1] == word[:-1][::-1]:
                    print("Try removing the last character to make it a palindrome.")
                elif word[1:] == word[1:][::-1]:
                    print("Try removing the first character to make it a palindrome.")

while True:
    user_input = input("Enter a word (or type 'exit' to quit): ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    palindrome(user_input)
