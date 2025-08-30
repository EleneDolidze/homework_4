# #10 მომხმარებელს შეჰყავს წინადადება, ამოცანა: გამოიანგარიშე თითოეული სიტყვის სიგრძე და
# დააბრუნე dictionary
# მაგალითად: "Python is fun" → {"Python": 6, "is": 2, "fun": 3}



def function(sentence):
    sentence_list = sentence.split()
    dic = {}
    for i in sentence_list:
        dic[i] = len(i)
    return dic


while True:
    sentence = input("Enter your sentence (or type 'exit' to quit): ")
    if sentence.lower() == "exit":
        break

    result = function(sentence)
    print(result)
