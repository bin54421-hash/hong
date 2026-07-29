#include <iostream>

using namespace std;

int plus(int a, int b);
int minus(int a, int b);
int multiple(int a, int b);
double divide(int a, int b);

int plus(int a, int b) { return a + b; }
int minus(int a, int b) { return a - b; }
int multiple(int a, int b) { return a * b; }
double divide(int a, int b) { return b != 0 ? static_cast<double>(a) / b : 0.0; }

int main()
{

    int a = 10;

    int b = 20;

    cout << "plus결과는"  << plus(a, b) << "입니다." << endl;
}