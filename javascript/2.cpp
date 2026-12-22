#include <iostream>
using namespace std;

class PriorityQueue {
    int arr[100];
    int size;

public:
    PriorityQueue() {
        size = 0;
    }

    // Insert
    void insert(int value) {
        arr[size] = value;
        size++;
    }

    // Delete highest priority (largest element)
    int remove() {
        if (size == 0) {
            cout << "Queue is Empty";
            return -1;
        }

        // Find largest element
        int maxIndex = 0;

        for (int i = 1; i < size; i++) {
            if (arr[i] > arr[maxIndex]) {
                maxIndex = i;
            }
        }

        int value = arr[maxIndex];

        // Shift elements
        for (int i = maxIndex; i < size - 1; i++) {
            arr[i] = arr[i + 1];
        }

        size--;

        return value;
    }
};

int main() {
    PriorityQueue pq;

    pq.insert(10);
    pq.insert(30);
    pq.insert(5);
    pq.insert(20);

    cout << pq.remove() << " ";
    cout << pq.remove() << " ";
    cout << pq.remove() << " ";
    cout << pq.remove() << " ";

    return 0;
}