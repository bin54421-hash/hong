#include <iostream>

using namespace std;

int add(int a, int b);
int subtract(int a, int b);
int multiply(int a, int b);
double divide(int a, int b);

int add(int a, int b) { return a + b; }
int subtract(int a, int b) { return a - b; }
int multiply(int a, int b) { return a * b; }
double divide(int a, int b) { return b != 0 ? static_cast<double>(a) / b : 0.0; }

int main()
{

    int a = 10;

    int b = 20;

    cout << "결과의 합은 " << add(a, b) << " 입니다." << endl;
    cout << "결과의 마이너스는 " << subtract(a, b) << " 입니다." << endl;
    cout << "결과의 곱하기는 " << multiply(a, b) << " 입니다." << endl;
    cout << "결과의 나누기는 " << divide(a, b) << " 입니다." << endl;
}