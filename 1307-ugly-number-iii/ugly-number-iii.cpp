#include <algorithm>
#include <numeric>

using namespace std;

class Solution {
private:
    long long lcm(long long x, long long y) {
        return (x / std::gcd(x, y)) * y;
    }

    long long countUgly(long long num, long long a, long long b, long long c,
                        long long ab, long long ac, long long bc, long long abc) {
        return (num / a) + (num / b) + (num / c)
               - (num / ab) - (num / ac) - (num / bc)
               + (num / abc);
    }

public:
    int nthUglyNumber(int n, int a, int b, int c) {
        long long la = a, lb = b, lc = c;
        long long ab = lcm(la, lb);
        long long ac = lcm(la, lc);
        long long bc = lcm(lb, lc);
        long long abc = lcm(ab, lc);

        long long left = 1;
        long long right = 2000000000LL;

        while (left < right) {
            long long mid = left + (right - left) / 2;
            if (countUgly(mid, la, lb, lc, ab, ac, bc, abc) >= n) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }

        return static_cast<int>(left);
    }
};