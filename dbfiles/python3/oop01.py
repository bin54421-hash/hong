# def new_func():
#     # # class counter:
# # #     # 생성자가 있다.
# # #     def __init__(self):
# # #         self.count = 0
# # #     def increment(self):
# # #         self.count +=1;
# # # #메인
# # # cnt = counter() #객체생성
# # # cnt.increment()#1 카운트 증가
# # # print(cnt.count)
# # class Counter:
# #     def __init__(self, initvalue=0):
# #         self.count = initvalue
# # a = Counter(100)
# # b = Counter()
# # print(a.count)
#     class student:
#         def __init__(self):
#             self.id = 0
#             self.name = '학생'
#             self.major = '컴퓨터공학'

#         def my_print(self):
#             print(f'id:{self.id}, name:{self.name}, major:{self.major}')

#     hong = student()
#     hong.id = 1
#     hong.name ='홍길동'
#     hong.major ='전자공학'
#     hong.my_print()

class succle:
    def __init__(self, radius=0):
        self.radius = radius
        self.getArea = radius * 3.14
        self.getprimter = 2 * radius * 3.14

my_getArea = succle(10)

print("넓이:", my_getArea.getArea)
print("둘레:", my_getArea.getprimter)