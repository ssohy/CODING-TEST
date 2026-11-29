#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int N;
    long long M;
    cin >> N >> M;

    vector<long long> woods(N);
    long long max_h = 0;

    for (int i = 0; i < N; i++) {
        cin >> woods[i];
        if (woods[i] > max_h) {
            max_h = woods[i];
        }
    }

    long long start = 0;
    long long end = max_h;
    long long result = 0;

    while (start <= end) {
        long long mid = (start + end) / 2;
        long long total = 0;

        for (int i = 0; i < N; i++) {
            if (woods[i] > mid) {
                total += (woods[i] - mid);
            }
        }

        if (total >= M) {
            result = mid;
            start = mid + 1;
        } else {
            end = mid - 1;
        }
    }

    cout << result << '\n';

    return 0;
}