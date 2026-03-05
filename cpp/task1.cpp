#include <iostream>
using namespace std;

int main() {
    int num;
    int steps = 0;

    cout << "Enter a positive integer greater than 1: ";
    cin >> num;

    cout << num;

    while (num != 1) {
        if (num % 2 == 0) {
            num = num / 2;
        } else {
            num = num * 3 + 1;
        }

        cout << " -> " << num;
        steps++;
    }

    cout << endl << "Total steps: " << steps << endl;

    return 0;
}