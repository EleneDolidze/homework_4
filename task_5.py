# #5 ზედმეტსახელების გენერატორი
# მომხმარებელს შემოაქვს მხოლოდ ერთი სიტყვა(სხვა შემთხვევები დაბლოკე) და შენ სთავაზობ 5
# ზედმეტსახელს ამ სიტყვასთან კავშირში.


import random

def nickname_generator(word):
    for i in range(5):
        number = random.randint(1, 100)
        nickname = word + str(number)
        print(nickname)

while True:
    word = input("Enter a single word: ")
    if word.isalpha() and " " not in word:   #მხოლოდ ერთი სიტყვა უნდა შემოიტანოს
        nickname_generator(word)
        break
    else:
        print("Invalid input! Please enter only one word with letters.")

