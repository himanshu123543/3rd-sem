#include<iostream>
#include<queue>
using namespace std;
int main(){
    priority_queue<int> pd;
    pd.push(30);
    pd.push(20);
    pd.push(10);
    cout<<"priority queue";
    while(!pd.empty()){
        cout<<pd.top()<<" ";
        pd.pop();
    }
    return 0;
}