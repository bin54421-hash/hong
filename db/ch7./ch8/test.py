# 숫자를 입력받아 정수(int)로 변환합니다.
n = int(input())

# 2로 나눈 나머지가 0이면 짝수(even)입니다.
if n % 2 == 0:
    print(f"{n} is even")
# 그렇지 않으면 홀수(odd)입니다.
    print(f"{n} is odd")