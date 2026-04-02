#include <iostream>
using namespace std;

double harmonicSeries(int n) {
    if (n == 1) {
        return 1.0;
    }

    if (n % 2 == 0) {
        return harmonicSeries(n - 1) - (1.0 / n);
    } else {
        return harmonicSeries(n - 1) + (1.0 / n);
    }
}

int main() {
    int n;
    cout << "Enter the value of n:";
    cin >> n;

    double result = harmonicSeries(n);
    cout << "Result: " << result << endl;

    return 0;
}
