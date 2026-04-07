
# ## Finn det største tallet i listen — uten å bruke max()
#
# numbers = [4, 7, 2, 9, 1, 5]
# biggest = numbers[0]
#
# for num in numbers[1:]:
#     if num > biggest:
#         biggest = num
# print(biggest)
#
#
# ## Finn det nest største tallet i listen
#
# numbers = [4, 7, 2, 9, 1, 5]
# biggest = numbers[0]
# second = numbers[1]
#
# for num in numbers[1:]:
#     if num > biggest:
#         second = biggest
#         biggest = num
#     elif num > second and num < biggest:
#         second = num
# print(biggest, second)

#
# ## Mer realistisk finn topp 2 elever
#
# students = [
#     ["Anna", 85],
#     ["Per", 92],
#     ["Jonas", 78],
#     ["Maria", 95],
#     ["Sara", 88]
# ]
#
# best = students[0]
# secondBest = students[1]
#
# for student in students[1:]:
#     if student[1] > best[1]:
#         secondBest = best
#         best = student
#     elif student[1] > secondBest[1] and student[1] < best[1]:
#         secondBest = student
# print(f"{best[0]} har høyest poengsum med {best[1]} poeng 🥇"
#       f"\n{secondBest[0]} er nummer 2 med {secondBest[1]} poeng 🥈")



