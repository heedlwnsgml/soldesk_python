icecream = {
            'Tankboy': [1200, 5],
            'Pollapo': [1200, 7],
            'Ppangppare': [1800, 6],
            'Worldcorn': [1500, 3],
            'Melona': [1000, 10],
            'Heathunting': [1200, 4]    }

for k,v in icecream.items():
    if k == 'Worldcorn':
        name = k
        print(f"{name} 가격: {v[0]}원")
        print(f"{name} 수량: {v[1]}개")

for k,v in icecream.items():
    if v[1] == 7:
        print(f"남은 수량 7개인 제품: {k}")

for k,v in icecream.items():
    if v[0] == 1200:
        print(f"희망 가격이 1,200원인 제품: {k}")

icecream['바밤바'] = [700, 20]
print(icecream)