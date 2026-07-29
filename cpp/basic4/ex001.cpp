#include <iostream>
using namespace std;

int main()
{
    int n =2;
    int &refn = n;
     int *p = &refn;
    n = 5;
    refn++;


    cout << "n :"<< n <<endl;
    cout<<"refn :"<< refn<<endl;
    cout << "*p :"<< *p<<endl;

    return 0;
}