#include <iostream>
using namespace std;

class Power
{
    int kick;
    int punch;

public:
    Power(int kick = 0, int punch = 0)
    {
        this->kick = kick;
        this->punch = punch;
    }

    void show();
    Power operator+(Power op2);
};

void Power::show()
{
    cout << "kick=" << kick << ", punch=" << punch << endl;
}

Power Power::operator+(Power op2)
{
    Power tmp;
    tmp.kick = this->kick + op2.kick;
    tmp.punch = this->punch + op2.punch;
    return tmp;
}

int main()
{
    Power a(3, 4);
    Power b(5, 6);
    Power c = a + b;

    a.show();
    b.show();
    c.show();

    return 0;
}

/*

	class Power
	{
		int kick;
		int punch;

	public:
		Power(int kick = 0, int punch = 0)
		{
			this->kick = kick;
			this->punch = punch;
		}
		void show();
		Power operator+(Power op2); // + 연산자 함수 선언
	};

	void Power::show()
	{
		cout << "kick=" << kick << ',' << "punch=" << punch << endl;
	}

	Power Power::operator+(Power op2)
	{
		Power tmp;						 // 임시 객체 생성
		tmp.kick = this->kick + op2.kick;	 // kick 더하기
		tmp.punch = this->punch + op2.punch; // punch 더하기
		return tmp;						 // 더한 결과 리턴
	}

	return 0;
*/


