#include <iostream>
using namespace std;

class student{
  public:
  void area(int a,int b){
    cout<<"triangle area is : "<<0.5*a*b<<endl;
  }
  void area(int a,int b,int c){
    cout<<"rectangle area is : "<<a*b<<endl;
  }
  void area(int a,int b,int c,int d){
    cout<<"1st triangle area is : "<<0.5*a*b<<endl<<"2nd triangle area is : "<<0.5*c*d;
  }
  
};

int main (){
  student obj;
  obj.area(56,3);
   obj.area(5,2,9);
    obj.area(2,3,9,5);
  return 0;
}