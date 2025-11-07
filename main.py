# while True:
#     result = []
#     user_input = input("Введите слова, я проверю их на полиндром: ").lower().split()
#
#     if 'n' in user_input:
#         break
#
#
#     for word in user_input:
#         if word.isalpha():
#             if word == word[::-1]:
#                 result.append(word)
#         else:
#             print("Я жду от вас только буквы")
#
#     if len(result) == 0:
#         print("Полиндромов нет")
#     else:
#         print(f"Полиндромы, которые вы ввели: {", ".join(result)}")

my_list = [1, 2, 3, 4, 3]

my_set = set(my_list)

print(", ".join(my_list))
print(my_set)
