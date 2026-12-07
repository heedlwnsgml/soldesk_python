# #!/usr/bin/python3
#
# def cities_len(list1):
#     # * input: list(list1)
#     # * output: list(list2)
#     # * functions:
#     #   - list1을 받아서 글자 수를 가지는 list2를 생성하기
#     list2 = []
#     for word in list1:
#         # print(word, len(word))
#         list2.append(len(word))
#
#     return list2
#
#
# def cities_max_min(list1):
#     return max(list1), min(list1)
#
#
# def deploy_list(list, max_num, min_num):
#     max_list = [city for city in list if len(city) == max_num]
#     min_list = [city for city in list if len(city) == min_num]
#
#
#     return max_list, min_list
#
#
# def main():
#     cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
#     # 1) 새로운 리스트 만들기
#     # * cities_len = [5, 7, 5, 8, 5]
#     cities_len_list = cities_len(cities)
#     print(cities_len_list)
#
#     # 2) 큰 값(max_len), 작은 값(min_len)
#     # * max_len = 8
#     # * min_len = 5
#     max_num, min_num = cities_max_min(cities_len_list)
#     print(max_num, min_num)
#
#     # 3) 2개의 list에 나누어 담기
#     # * max_len_cities = []
#     # * min_len_cities = []
#     max_len_cities, min_len_cities = deploy_list(cities, max_num, min_num)
#     print(f'Long Name city : {''.join(max_len_cities)}')
#     print(f'Short Name city : {', '.join(min_len_cities)}')
#
# if __name__ == '__main__':
#     main()