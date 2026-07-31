#include <vector>
#include <iostream>
using namespace std;

int main()
{
    vector<int> v;
    for (int i = 0; i < 10; i++)
    {
        v.push_back(i);
    }

    vector<int>::iterator it;

    for (it = v.begin(); it != v.end(); it++)
    {
        cout << *it << " ";
    }
    cout << endl;

    // 백터의 첫번째 요소값을 10으로 변경
    v[0] = 10;
    cout << v[0] << endl;

    return 0;
}
