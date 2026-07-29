#include <iostream>
#include <memory>
using namespace std;


class Circle
{
private:
    
public:
    int radius;

    Circle():Circle(1){};
    Circle(int r){

        radius = r;
        cout <<"반지름"<< radius<<"원 생성" <<endl;
    }
  
};



int main()
{
    Circle circle;
    Circle circle2(30);
    Circle* Circle3 = new Circle();
    Circle* Circle4 = new Circle(30);
    delete Circle3;
    delete Circle4;

    unique_ptr<Circle> Circle5 = make_unique<Circle>();
    unique_ptr<Circle> Circle6 = make_unique<Circle>(30);
    return 0;
}