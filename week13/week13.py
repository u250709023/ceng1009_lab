# # Example 1
# Dictionary = {}
# string = input("Please enter a sentence: ")
# print(string)
# def lettertable(string, Dictionary):
#     for char in string:
#         char_l = char.lower()
#         if char == " ":
#             continue
#         if char_l in Dictionary:
#             Dictionary[char_l] += 1
#         else:
#             Dictionary[char_l] = 1
#     for key, value in sorted(Dictionary.items()):
#         print(key, value)
# lettertable(string, Dictionary)

# #Example 2
# inventory = {}
# def add_fruit(inventory, fruit, quantity=0) :
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#     print(fruit in inventory)
#     print(inventory[fruit])
# while True:
#     fruit_i = input("Please enter a fruit: ")
#     count = input("Please enter a count: ")
#     add_fruit(inventory, fruit_i, int(count))

# #Example 3
# dictionary = {"sir": "matey", "hotel": "fleabag inn", "student": "swabbie",
#               "boy": "matey", "madam": "proud beauty", "professor": "foul blaggart", "hello": "avast",
#               "students": "swabbies"}
# def translator(str, dictionary):
#     str = str.lower()
#     list = str.split(" ")
#     for word in list:
#         if word in dictionary:
#             list[list.index(word)] = dictionary[word]
#     return " ".join(list)
# print(translator("hello sir", dictionary))

# #Example 4
# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#  "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
# def average(scores):
#     sum_all = 0
#     scr_count = 0
#     for person in scores:
#         sum = 0
#         for grade in scores[person]:
#             sum += grade
#             scr_count += 1
#         sum_all += sum
#         print(person, "'s average is", sum / len(scores[person]))
#     print("The avarage score for class is ",sum_all / scr_count)
# def reportCard(scores):
#     for person in scores:
#         sum = 0
#         for grade in scores[person]:
#             sum += grade
#         avg_score = sum / len(scores[person])
#         if avg_score >= 90:
#             grade = "A"
#         elif avg_score >= 80:
#             grade = "B"
#         elif avg_score >= 70:
#             grade = "C"
#         elif avg_score >= 60:
#             grade = "D"
#         else:
#             grade = "F"
#         print(person, f"{avg_score:.2f}", grade)
# def topStudent(scores):
#     top = ""
#     sum_high= 0
#     for person in scores:
#         sum = 0
#         for grade in scores[person]:
#             sum += grade
#         if sum > sum_high:
#             top = person
#             sum_high = sum
#     print(top, sum_high / len(scores[top]))
# average(grades)
# reportCard(grades)
# topStudent(grades)

# #Example 5
# text = "Anna ve Ali kayak yaptı ve Anna çok güldü ve kayak bitti"
# def wordCount(text):
#     list = text.split()
#     occur = {}
#     for word in list:
#         if word in occur:
#             occur[word] += 1
#         else:
#             occur[word] = 1
#     return occur
# def mostCommon(counts):
#     most = 0
#     word_m = ""
#     for word in counts:
#         if counts[word] > most:
#             most = counts[word]
#             word_m = word
#     return word_m
# def palindromeWords(counts):
#     palindrome = []
#     for word in counts:
#         if word[::-1].lower() == word.lower():
#             if not word.lower() in palindrome:
#                 palindrome.append(word.lower())
#     return palindrome
# counts = wordCount(text)
# print(counts)
# print("Most common:", mostCommon(counts))
# print("Palindromes:", palindromeWords(counts))


