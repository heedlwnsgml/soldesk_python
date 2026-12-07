numbers = [1, 2, 3, 4, 5, 3, 2, 9, 10, 3]

print(f'default_numbers : {numbers}')

numbers.remove(3)
print(f'output1 : {numbers}')

for i in numbers:
    if i == 3:
        numbers.remove(3)
print(f'output2 : {numbers}')