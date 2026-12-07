# 다음과 같이 도시 이름을 저장하고 있는 리스트가 있을 때,
# 이름이 가장 긴 도시 이름과 가장 짧은 도시 이름을 출력하는 프로그램을 작성하라.

cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']

max_len = len(max(cities, key=len))
min_len = len(min(cities, key=len))

max_city = [city for city in cities if len(city) == max_len]
min_city = [city for city in cities if len(city) == min_len]

print(max_city)
print(min_city)
