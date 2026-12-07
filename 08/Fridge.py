class Fridge:
    isOpened = False
    foods = []

    def open(self):
        self.isOpened = True
        print('냉장고 문을 열었습니다.')

    def put(self, thing):
        if self.isOpened:
            self.foods.append(thing)
            print(f'[  INFO  ] 냉장고에 {thing} 넣었습니다.')
        else:
            print('[  INFO  ] 냉장고 문이 닫혀 있습니다.')

    def close(self):
        self.isOpened = False
        print('냉장고 문을 닫았어요')

class Food:
    pass