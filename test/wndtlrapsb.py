from itertools import count

nudles=['짜장면', '짬봉', '우동', '울면']
rice=['짜장밥', '짬봉밥', '볶음밥']
set_menu=[['탕수육', '짜장면', '짜장면'], ['탕수육', '잡채',' 물만두']]

print(f"면류 : {nudles}")
print(f"식사류: {rice}")
print(f"세트 메뉴: {set_menu}")

nudles.append('간짜장')
print(f"Q2 : {nudles}")

nudles[nudles.index('우동')] = '사천짜장'
print(f"Q2 : {nudles}")

print(f"Q3 : {len(nudles)+len(rice) }")

nudles.sort(reverse=True)
rice.sort(reverse=True)

print(f"Q4 면류 : {nudles}")
print(f"Q4 식사류 : {rice}")

set_menu.append(['탕수육', '고추잡채', '짬봉'])
print(f"Q5 : {set_menu}")