#include <iostream>
using namespace std;

class shape{
    public:
    virtual void draw() = 0;//순수 가상 함수
};
class Circle : public shape {
public:
    void draw() override {
        cout << "Circle" << endl;
    }
};

int main()
{
  Circle circle;
    return 0;
}