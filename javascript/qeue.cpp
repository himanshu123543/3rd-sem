#include <iostream>
using namespace std;

class PriorityQueue {
private:
    int data[100];
    int priority[100];
    int n;

public:

    // Constructor
    PriorityQueue() {
        n = 0;
    }

    // Insert element
    void enqueue(int x, int p) {

        if (n == 100) {
            cout << "Priority Queue Overflow!" << endl;
            return;
        }

        data[n] = x;
        priority[n] = p;
        n++;

        cout << "Element inserted successfully!" << endl;
    }

    // Delete highest priority element
    void dequeue() {

        if (n == 0) {
            cout << "Priority Queue Underflow!" << endl;
            return;
        }

        int pos = 0;

        // Find element having highest priority
        for (int i = 1; i < n; i++) {
            if (priority[i] > priority[pos]) {
                pos = i;
            }
        }

        cout << "Deleted element = " << data[pos]
             << ", Priority = " << priority[pos] << endl;

        // Shift elements after deleting
        for (int i = pos; i < n - 1; i++) {
            data[i] = data[i + 1];
            priority[i] = priority[i + 1];
        }

        n--;
    }

    // Display queue
    void display() {

        if (n == 0) {
            cout << "Priority Queue is empty!" << endl;
            return;
        }

        cout << "\nPriority Queue:\n";

        for (int i = 0; i < n; i++) {
            cout << "Element = " << data[i]
                 << "  Priority = " << priority[i] << endl;
        }
    }
};

int main() {

    PriorityQueue pq;

    pq.enqueue(10, 2);
    pq.enqueue(20, 5);
    pq.enqueue(30, 1);
    pq.enqueue(40, 4);

    pq.display();

    cout << "\nDeleting highest priority element:\n";
    pq.dequeue();

    pq.display();

    cout << "\nDeleting highest priority element:\n";
    pq.dequeue();

    pq.display();

    return 0;
}