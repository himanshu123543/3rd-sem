#include <iostream>
using namespace std;

class PriorityQueue {
    int arr[100];
    int size;

public:
    PriorityQueue() {
        size = 0;
    }

    // Insert element
    void insert(int value) {
        arr[size] = value;
        size++;
    }

    // Delete highest priority (smallest element)
    int remove() {
        if (size == 0) {
            cout << "Queue is Empty";
            return -1;
        }

        // Find smallest element
        int minIndex = 0;

        for (int i = 1; i < size; i++) {
            if (arr[i] < arr[minIndex]) {
                minIndex = i;
            }
        }

        int value = arr[minIndex];

        // Shift elements
        for (int i = minIndex; i < size - 1; i++) {
            arr[i] = arr[i + 1];
        }

        size--;

        return value;
    }

    // Display
    void display() {
        for (int i = 0; i < size; i++) {
            cout << arr[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    PriorityQueue pq;

    pq.insert(30);
    pq.insert(10);
    pq.insert(20);
    pq.insert(5);

    cout << "Priority Queue: ";
    pq.display();

    cout << "Deleting: " << pq.remove() << endl;
    cout << "Deleting: " << pq.remove() << endl;
    cout << "Deleting: " << pq.remove() << endl;
    cout << "Deleting: " << pq.remove() << endl;

    return 0;
}