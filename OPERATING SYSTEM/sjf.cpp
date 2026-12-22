#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int n;

    cout << "============================================\n";
    cout << "       SJF CPU SCHEDULING ALGORITHM         \n";
    cout << "============================================\n";
    cout << "Enter number of processes: ";
    cin >> n;

    int pid[10], arrival[10], burst[10];
    int completion[10], turnaround[10], waiting[10];
    bool completed[10] = {false};

    // Input process details
    cout << "\n--- Enter Process Details ---\n";

    for (int i = 0; i < n; i++) {
        pid[i] = i + 1;

        cout << "\nProcess P" << pid[i] << ":\n";

        cout << "  Arrival Time: ";
        cin >> arrival[i];

        cout << "  Burst Time: ";
        cin >> burst[i];
    }

    // SJF Scheduling
    int currentTime = 0;
    int completedCount = 0;

    cout << "\n--- Execution Order ---\n";

    while (completedCount < n) {

        int shortest = -1;
        int minBurst = 999999;

        // Find shortest burst time among arrived processes
        for (int i = 0; i < n; i++) {

            if (!completed[i] && arrival[i] <= currentTime) {

                if (burst[i] < minBurst) {
                    minBurst = burst[i];
                    shortest = i;
                }
            }
        }

        // If no process has arrived, move CPU time forward
        if (shortest == -1) {

            int nextArrival = 999999;

            for (int i = 0; i < n; i++) {
                if (!completed[i] && arrival[i] < nextArrival) {
                    nextArrival = arrival[i];
                }
            }

            currentTime = nextArrival;
            continue;
        }

        // Process execution
        cout << "P" << pid[shortest]
             << " executes from " << currentTime
             << " to " << currentTime + burst[shortest] << endl;

        // Completion Time
        completion[shortest] = currentTime + burst[shortest];

        // Turnaround Time
        turnaround[shortest] =
            completion[shortest] - arrival[shortest];

        // Waiting Time
        waiting[shortest] =
            turnaround[shortest] - burst[shortest];

        // Update current time
        currentTime = completion[shortest];

        completed[shortest] = true;
        completedCount++;
    }

    // Display results
    cout << "\n============================================================\n";
    cout << "                     RESULTS TABLE                          \n";
    cout << "============================================================\n";

    cout << "Process\tArrival\tBurst\tCompletion\tTurnaround\tWaiting\n";

    cout << "------------------------------------------------------------\n";

    float totalTurnaround = 0;
    float totalWaiting = 0;

    for (int i = 0; i < n; i++) {

        cout << "P" << pid[i] << "\t"
             << arrival[i] << "\t"
             << burst[i] << "\t"
             << completion[i] << "\t\t"
             << turnaround[i] << "\t\t"
             << waiting[i] << "\n";

        totalTurnaround += turnaround[i];
        totalWaiting += waiting[i];
    }

    cout << "------------------------------------------------------------\n";

    cout << "Average Turnaround Time: "
         << fixed << setprecision(2)
         << totalTurnaround / n << endl;

    cout << "Average Waiting Time: "
         << fixed << setprecision(2)
         << totalWaiting / n << endl;

    // Gantt Chart
    cout << "\n==================== GANTT CHART ====================\n";

    cout << " ";

    // Top line
    for (int i = 0; i < n; i++) {
        cout << "---------";
    }

    cout << "\n|";

    // Find execution order again for Gantt Chart
    bool done[10] = {false};
    int time = 0;
    int count = 0;

    while (count < n) {

        int shortest = -1;
        int minBurst = 999999;

        for (int i = 0; i < n; i++) {

            if (!done[i] && arrival[i] <= time) {

                if (burst[i] < minBurst) {
                    minBurst = burst[i];
                    shortest = i;
                }
            }
        }

        if (shortest == -1) {

            int nextArrival = 999999;

            for (int i = 0; i < n; i++) {
                if (!done[i] && arrival[i] < nextArrival) {
                    nextArrival = arrival[i];
                }
            }

            time = nextArrival;
            continue;
        }

        cout << "  P" << pid[shortest] << "  |";

        time = completion[shortest];
        done[shortest] = true;
        count++;
    }

    cout << "\n ";

    for (int i = 0; i < n; i++) {
        cout << "---------";
    }

    cout << "\n";

    // Display time points
    time = 0;
    count = 0;

    cout << time;

    bool done2[10] = {false};

    while (count < n) {

        int shortest = -1;
        int minBurst = 999999;

        for (int i = 0; i < n; i++) {

            if (!done2[i] && arrival[i] <= time) {

                if (burst[i] < minBurst) {
                    minBurst = burst[i];
                    shortest = i;
                }
            }
        }

        if (shortest == -1) {

            int nextArrival = 999999;

            for (int i = 0; i < n; i++) {
                if (!done2[i] && arrival[i] < nextArrival) {
                    nextArrival = arrival[i];
                }
            }

            time = nextArrival;
            cout << "\t" << time;
            continue;
        }

        time = completion[shortest];

        cout << "\t" << time;

        done2[shortest] = true;
        count++;
    }

    cout << "\n====================================================\n";

    return 0;
}