class Television:
    def __init__(self, channel, volume, on):
        self.channel = channel
        self.volume = volume
        self.on = on

    # 멤버 변수 출력
    def show(self):
        print(f"channel={self.channel}, volume={self.volume}, on={self.on}")


def set_silent_mode(t: Television):
    t.volume = 2


if __name__ == '__main__':
    myTv = Television(11, 10, True)
    set_silent_mode(myTv)
    myTv.show()