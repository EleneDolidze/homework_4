# #9 მომხმარებელი შეჰყავს ნებისმიერი ტექსტი, მოძებნე, რომელი სიტყვა მეორდება ტექსტში ყველაზე
# მეტჯერ. მაგ: "Python is great and python is easy" → ყველაზე ხშირია "python".
# თუ ორი ან მეტი სიტყვაა ტოლი, დააბრუნე ყველა.

string = input("Enter your string: ")
words = string.split()

for i in range(len(words)):
    words[i] = words[i].lower()


count_dictionary = {}
for word in words:
    if word in count_dictionary:
        count_dictionary[word] += 1
    else:
        count_dictionary[word] = 1

print(count_dictionary)


max_count = 0
for count in count_dictionary.values():
    if count > max_count:
        max_count = count

most_frequent = []
for word, count in count_dictionary.items():
    if count == max_count:
        most_frequent.append(word)

print("Most frequent word(s):", most_frequent)
