"""
4126. Count Valid K-Distance Strings - Medium


You are given two integers n and k.

A string s of length n consisting of lowercase English letters is valid if s[i] and s[i + k] are different for every index 0 <= i < n - k.

Return the number of valid strings of length n, modulo 10^9 + 7.



Example 1:

Input: n = 3, k = 1

Output: 16250

Explanation:

 - At index 0, we can have 26 options, from 'a' to 'z'.

 - At index 1, we can have 25 options, from 'a' to 'z' except the character at index 0.

 - At index 2, we can have 25 options, from 'a' to 'z' except the character at index 1.

 - The total number of valid strings is 26 * 25 * 25 = 16250.


Example 2:

Input: n = 3, k = 2

Output: 16900

Explanation:

 - At index 0, we can have 26 options, from 'a' to 'z'.

 - At index 1, we can have 26 options, from 'a' to 'z'.

 - At index 2, we can have 25 options since it must be different from the character at index 0.

 - The total number of valid strings is 26 * 26 * 25 = 16900.



Constraints:

2 <= n <= 10^5
1 <= k < n
"""


m = 10 ** 5
mod = 10 ** 9 + 7

pow25 = [1] * (m + 1)
pow26 = [1] * (m + 1)
for i in range(m):
    pow25[i + 1] = pow25[i] * 25 % mod
    pow26[i + 1] = pow26[i] * 26 % mod


class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        return pow26[k] * pow25[n - k] % mod


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.countValidStrings(3, 1))  # 16250

    # Example 2
    print(sol.countValidStrings(3, 2))  # 16900
