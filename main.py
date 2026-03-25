
## Finn det største tallet i listen — uten å bruke max()


numbers = [4, 7, 2, 9, 1, 5]
biggest = numbers[0]

for num in numbers[1:]:
    if num > biggest:
        biggest = num
print(biggest)


## Finn det nest største tallet i listen

numbers = [4,7, 2, 9, 1, 5]
biggest = numbers[0]
second = numbers[1]

for num in numbers[1:]:
    if num > biggest:
        second = biggest
        biggest = num
    elif num > second and num < biggest:
        second = num
print(biggest, second)




