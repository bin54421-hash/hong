# # #1~20 사이의 짝수 리스트 만들기

# # evens = [x*2 for x in range(1,11)]
# # print(evens)

# # #합격여부를 알려주세요(60점이상 합격)

# # scores = [55,80,43,90,72,61]
# # results = ['합격' if x>=60 else '불합격' for x in scores]
# # print(results)


# # #불량제품 찾아내기 

# # inspection = [0,1,0,0,1,1,0,1]
# # #[1,4,5,7]
# # temps = [i for i, x in enumerate(inspection) if x == 1]
# # print(temps)





# words = ['python', 'sql', 'ai', 'streamlit', 'db', 'factory']
# result([w.upper() for w in words if len(w)>=5])
# print(result)
import turtle
import time

# --- 1. 화면 및 환경 설정 ---
screen = turtle.Screen()
screen.title("터틀봇 자동차 도로 서킷")
screen.bgcolor("darkgreen")  # 도로 밖은 초록색 잔디밭
screen.setup(width=800, height=600)

# --- 2. 도로 그리기 전용 터틀 (road_painter) 설정 ---
road_painter = turtle.Turtle()
road_painter.hideturtle()  # 그리는 동안 거북이는 숨김
road_painter.speed(0)      # 가장 빠른 속도
road_painter.penup()

# --- 3. 도로 모양 그리기 함수 정의 ---
def draw_road():
    # A. 도로 바닥 (회색 아스팔트) 그리기
    road_painter.goto(0, -250)  # 원의 아래쪽 시작점
    road_painter.color("gray")
    road_painter.pensize(100)   # 도로의 폭
    road_painter.pendown()
    road_painter.circle(250)    # 반지름 250인 원형 도로
    road_painter.penup()

    # B. 중앙 차선 (하얀색 점선) 그리기
    road_painter.goto(0, -250)  # 다시 시작점
    road_painter.color("white")
    road_painter.pensize(5)     # 차선 두께

    # 점선 그리기 루프
    # 원의 둘레를 조금씩 이동하며 펜을 내렸다 올렸다 합니다.
    for _ in range(36):         # 36번 반복
        road_painter.pendown()
        road_painter.circle(250, 5)  # 5도만큼 펜을 내리고 이동 (실선)
        road_painter.penup()
        road_painter.circle(250, 5)  # 5도만큼 펜을 올리고 이동 (빈 공간)

# --- 4. 터틀봇 (자동차) 설정 ---
turtlebot = turtle.Turtle()
turtlebot.shape("turtle")  # 기본 거북이 모양 (원하면 자동차 이미지를 등록해 쓸 수도 있음)
turtlebot.color("red")     # 빨간색 자동차
turtlebot.pensize(3)
turtlebot.speed(0)         # 이동 속도 설정 (0이 가장 빠름)

# 터틀봇을 도로의 시작 위치(중앙 차선 위)로 이동
turtlebot.penup()
turtlebot.goto(0, -250)
turtlebot.setheading(0)    # 동쪽(오른쪽)을 바라보게 함
turtlebot.pendown()        # 지나간 자리에 흔적(타이어 자국)을 남기기 위해 펜을 내림

# --- 5. 실행 실행 ---
# 먼저 도로를 그립니다.
print("도로를 그리는 중입니다...")
draw_road()
print("도로 완성! 터틀봇 주행 시작!")

# 터틀봇 무한 주행 루프
while True:
    # circle(반지름, 이동할각도) 명령어를 사용하여
    # 중앙 차선(반지름 250)을 따라 1도씩 계속 이동합니다.
    turtlebot.circle(250, 1)

# turtle.done() # 무한 루프이므로 이 코드는 실행되지 않음

#english_dict={}

#english_dict['1']='하나'
#english_dict['2']='둘'
#english_dict['3=']='셋'

#word=input('단어를 입력하시오:');
#print(english_dict[word])