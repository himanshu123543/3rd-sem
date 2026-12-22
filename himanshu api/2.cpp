#include <iostream>
using namespace std;

class Student {
    int rollNo;
    string name;

public:
    void input() {
        cout << "Enter Roll No: ";
        cin >> rollNo;

        cout << "Enter Name: ";
        cin >> name;
    }

    void display() {
        cout << "Roll No: " << rollNo
             << ", Name: " << name << endl;
    }
};

int main() {
    int n;

    cout << "Enter number of students: ";
    cin >> n;

    // Dynamic array of objects
    Student* students = new Student[n];

    // Input using pointer to objects
    Student* ptr = students;

    for (int i = 0; i < n; i++) {
        cout << "\nStudent " << i + 1 << endl;
        ptr->input();
        ptr++;
    }

    // Display objects
    ptr = students;

    cout << "\nStudent Details:\n";

    for (int i = 0; i < n; i++) {
        ptr->display();
        ptr++;
    }

    // Free dynamically allocated memory
    delete[] students;

    return 0;
}