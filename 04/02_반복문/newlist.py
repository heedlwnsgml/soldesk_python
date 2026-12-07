file_lists = ['hello.py', 'ex01.py', 'ex02.py', 'ch02.py', 'intro.hwp']
name_lists = []

for i in file_lists:
    name_lists.append(i.split('.')[0])

print(name_lists)