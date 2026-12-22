#include <iostream>
#include <string>
using namespace std;

class student {
public:
    void details() {
        string name;
        int age, roll_no;
        int subject_marks[5];
        int total = 0;
        int average;

        cout << "Enter the name of student: ";
        cin >> name;

        cout << "Enter the age of student: ";
        cin >> age;

        cout << "Enter the roll number of student: ";
        cin >> roll_no;

        for (int i = 0; i < 5; i++) {
            cout << "Enter the marks of subject " << i + 1 << ": ";
            cin >> subject_marks[i];
            total += subject_marks[i];
        }

        average = total / 5;
        cout << "Name: " << name << endl;
        cout << "Age: " << age << endl;
        cout << "Roll No.: " << roll_no << endl;

        cout << "Marks: ";
        for (int i = 0; i < 5; i++) {
            cout << subject_marks[i] << " ";
        }

        cout << "\nAverage: " << average << endl;
    }
};

int main() {
    student s1;
    s1.details();

    return 0;
}