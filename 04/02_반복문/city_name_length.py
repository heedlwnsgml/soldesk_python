# 다음과 같이 도시 이름을 저장하고 있는 리스트가 있을 때,
# 이름이 가장 긴 도시 이름과 가장 짧은 도시 이름을 출력하는 프로그램을 작성하라.
from pickle import LONG

cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
# cityies = [5, 7, 5, 8, 5]
cityies_len = [len(ch) for ch in cities]
max_len = max(cityies_len)
min_len = min(cityies_len)
max_city = []
min_city = []

for i in cities:
    if len(i) == max_len:
        max_city.append(i)
    elif len(i) == min_len:
        min_city.append(i)

print(f'Long Name City : {max_city}')
print(f'Short Name City : {min_city}')

# cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
#
# max_len = len(max(cities, key=len))
# min_len = len(min(cities, key=len))
#
# max_city = [city for city in cities if len(city) == max_len]
# min_city = [city for city in cities if len(city) == min_len]
#
# print(f'Long Name City  : {", ".join(max_city)}')
# print(f'Short Name City : {", ".join(min_city)}')