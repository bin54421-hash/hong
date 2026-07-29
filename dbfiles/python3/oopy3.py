class student:
    def __init__(self, name='학생', age=18):
        self.__name = name
        self.__age = age

    @property
    def name(self):
        return self.__name
    
    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        self.__age = value

    @name.setter
    def name(self, value):
        self.__name = value

# main
hong = student()
hong.name = '홍길동'
hong.age = 30
print(hong.name)
print(hong.age)
        
print                       