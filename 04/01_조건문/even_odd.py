num1=int(input(f"입력1 : "))
num2=int(input(f"입력2 : "))

if num1 > num2:
    print(f"큰수 : {num1}")
    bignum = num1
elif num1 < num2:
    print(f"큰수  : {num2}")
    bignum = num2
else:
    print("동일한 값")
    bignum = num1

if  bignum % 2 == 0:
    print('짝홀수 : even number')
elif bignum % 2 != 0:
    print('짝홀수 : odd number')
else:
    print("기이한 수")