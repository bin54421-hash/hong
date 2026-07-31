#include <iostream>
#include <string>
#include <map>
using namespace std;

int main()
{
map<string, int> scores;
scores["Kim"] = 90;
scores["Lee"] = 80;
scores["Park"] = 95;

cout << "key 를 입력하세요." << '\n';
cout << "key : ";

string key;
if (!getline(cin, key))
return 0;

auto it = scores.find(key);
if (it != scores.end()) {
cout << "---" << '\n';
cout << it->second << "점 입니다." << '\n';
cout << "---" << '\n';
}

return 0;
}