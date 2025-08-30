# #8 პირამიდა
# მომხმარებელი შეჰყავს რიცხვების სია (მაგ. 3,5,7,2).
# ამოცანა: შექმენი “პირამიდა”, სადაც ყოველი ახალი რიგი ზემოთაა წინა ორი რიცხვის ჯამი.
# 3 5 7 2
# 8 12 9
# 20 21
# 41


numbers = input("Enter numbers separated by commas: ")


num_list = numbers.split(",")
new_list = []
for num in num_list:
    num = int(num)
    new_list.append(num)


while len(new_list) > 0:
    for x in new_list:
        print(x, end=" ")
    print()  # ახალი ხაზი


    next_level = []
    for i in range(len(new_list) - 1):
        next_level.append(new_list[i] + new_list[i + 1])

    new_list = next_level  # აქ მნიშვნელოვანია შეცვლა ძველ სიაზე
