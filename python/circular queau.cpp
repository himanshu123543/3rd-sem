#include<iostream>
using namespace std;
#define size 5
int f=-1, r=-1;
int cq[size];
bool empty()
{   
    if(f==-1)
    {
        cout<<"Queue is empty"<<endl;
        return true;
    }
    else
      return false;
}
bool isfull()
{
    if(f==(r+1)%size)
    {
        cout<<"Queue is full"<<endl;
        return true;
    }
    else
      return false;
}
void enqueue(int x)
{

    if(isfull())
        cout<<"Queue is overflown"<<endl;
    else
    {
        if(f==-1)
         f=0;
         r=(r+1)%size;
        cq[r]=x;
        
    }
}