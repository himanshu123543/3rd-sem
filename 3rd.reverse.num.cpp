#include <iostream>
using namespace std;

int main() {
    int a=12345;
    int rev=0;
    while(a>0){
      int b=a%10;
      rev=rev*10+b;
      a/=10;
    }
      cout<< rev;
      return 0;
}