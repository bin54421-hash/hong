#include <iostream>
using namespace std;

class Circle
{
public:
    int radius;
    double getArea();
    Circle();
    ~Circle();
};

double Circle::getArea()
{
    return 3.14159265358979323846 * radius * radius;
}

Circle::Circle()
    : radius(0)
{
}

Circle::~Circle()
{
}

int main()
{
    Circle donut;
    donut.radius = 1;
    double area = donut.getArea();
    cout << "면적은 :" << area << endl;

    return 0;
}