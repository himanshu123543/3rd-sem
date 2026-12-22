#include <iostream>
using namespace std;

class Number
{
public:
    int n;

    void input()
    {
        cin >> n;
    }

    Number add(Number x)
    {
        Number temp;
        temp.n = n + x.n;
        return temp;
    }
};

int main()
{
    Number a, b, c;

    cout << "Enter first number: ";
    a.input();

    cout << "Enter second number: ";
    b.input();

    c = a.add(b);

    cout << "Sum = " << c.n;

    return 0;
}