# 주민등록번호 입력 및 유효성 검증 프로그램
j = input("주민등록번호 : ").strip()

# 하이픈을 제거해 숫자 문자열만 추출
digits = j.replace("-", "")

if len(digits) != 13 or not digits.isdigit():
    print("유효하지 않은 주민등록번호입니다. (13자리 숫자 확인)")
else:
    weights = [2, 3, 4, 5, 6, 7, 8, 9, 2, 3, 4, 5]
    total = 0

    for i in range(12):
        total += int(digits[i]) * weights[i]

    check_num = (11 - (total % 11)) % 10
    last_num = int(digits[12])

    print("1차 합계:", total)
    print("계산된 검증번호:", check_num, "/ 입력된 마지막 자리:", last_num)

    if check_num == last_num:
        print("유효한 주민등록번호입니다.")
    else:
        print("유효하지 않은 주민등록번호입니다.")