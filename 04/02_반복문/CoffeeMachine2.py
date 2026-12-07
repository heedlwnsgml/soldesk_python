from decimal import Decimal           # 부동소수점 오차를 방지하고 정밀한 소수점 계산 및 비교
from decimal import InvalidOperation  # Decimal의 잘못된 변환 및 연산에서 발생하는 예외 처리

coffee = 5                  # 자판기의 커피 개수
coffee_in = 0               # 커피 보충 개수
coffee_out = 0              # 커피 구매 개수
coffee_price = 300          # 커피 한 잔 가격

money = Decimal('0')        # 고객의 현재 잔액
adm_money = Decimal('100000')  # 자판기 보유 금액

while True:
    num = input(f'''
    원하시는 번호를 선택하세요
    {'-' * 20}
    1 - 커피 구매
    2 - 잔돈 반환
    3 - 종료
    {'-' * 20}
    현재 잔액 : {money}원
    선택 : ''').strip()

    try:
        if num == '1':
            if not coffee:
                print("커피가 다 떨어졌습니다.")
                continue

            coffee_out = int(input("커피를 몇 잔 구매하시겠습니까? "))

            if coffee_out <= 0:
                print("잘못된 수량입니다.")
                continue

            if coffee_out > coffee:
                print("커피 재고가 부족합니다.")
                continue

            price = coffee_price * coffee_out

            print(f"구매 금액 : {price}원")
            print(f"현재 잔액 : {money}원")

            if money < price:
                deposit = Decimal(input("돈을 넣어 주세요: ").strip())

                if not deposit.is_finite() or deposit <= 0:
                    print("잘못된 금액입니다.")
                    continue

                money += deposit

            if money >= price:
                print(f"커피 {coffee_out}잔을 줍니다.")

                coffee -= coffee_out
                money -= price
                adm_money += price

            else:
                print("금액이 부족합니다.")

            print(f"남은 커피 : {coffee}개")
            print(f"현재 잔액 : {money}원")

        elif num == '2':
            if money > 0:
                print(f"{money}원을 반환하였습니다.")
                money = Decimal('0')
            else:
                print("잔돈 없음")

        elif num == '3':
            if money > 0:
                print(f"{money}원을 반환하였습니다.")
                money = Decimal('0')

            print("자판기를 종료합니다.")
            break

        elif num == '9':
            while True:
                adm_num = input(f'''
                관리자 메뉴
                {'-' * 20}
                1 - 커피 보충
                2 - 금액 충전
                3 - 금액 반환
                4 - 종료
                {'-' * 20}
                커피 재고 : {coffee}개
                보유 금액 : {adm_money}원
                선택 : ''').strip()

                if adm_num == '1':
                    coffee_in = int(input("커피를 몇 잔 보충하시겠습니까? "))

                    if coffee_in > 0:
                        coffee += coffee_in
                        print(f"현재 커피 재고 : {coffee}개")
                    else:
                        print("잘못된 수량입니다.")

                elif adm_num == '2':
                    deposit = Decimal(input("입금 금액 : ").strip())

                    if deposit.is_finite() and deposit > 0:
                        adm_money += deposit
                        print(f"보유 금액 : {adm_money}원")
                    else:
                        print("잘못된 금액입니다.")

                elif adm_num == '3':
                    withdraw = Decimal(input("반환 금액 : ").strip())

                    if withdraw.is_finite() and 0 < withdraw <= adm_money:
                        adm_money -= withdraw
                        print(f"{withdraw}원을 반환하였습니다.")
                    else:
                        print("반환할 수 없는 금액입니다.")

                elif adm_num == '4':
                    break

                else:
                    print("잘못된 번호입니다.")

        else:
            print("잘못된 번호입니다.")

    except (ValueError, InvalidOperation):
        print("잘못된 입력입니다. 숫자를 입력해 주세요.")