"""
4117. Minimum Range After Sum Operations - Medium


You are given three integers a, b, and c.

You may perform the following operation any number of times (including zero):

 - Choose one of the three integers and replace it with the sum of the other two integers. The other two integers remain unchanged.

The range of three integers is defined as the difference between the maximum value and the minimum value.

Return the minimum range that can be obtained after performing the operation any number of times.



Example 1:

Input: a = 9, b = 2, c = 5

Output: 5

Explanation:

One sequence of operations which results in the minimum range is as follows:

 - Set a to b + c = 2 + 5 = 7. The three integers are now a = 7, b = 2, c = 5.

 - The range of the three integers is max(7, 2, 5) - min(7, 2, 5) = 7 - 2 = 5.


Example 2:

Input: a = 5, b = 7, c = 6

Output: 2

Explanation:

Without doing any operations, the range of the three integers is max(5, 7, 6) - min(5, 7, 6) = 7 - 5 = 2.


Example 3:

Input: a = 3, b = 3, c = 3

Output: 0

Explanation:

Without doing any operations, the range of the three integers is max(3, 3, 3) - min(3, 3, 3) = 3 - 3 = 0.



Constraints:

1 <= a, b, c <= 100
"""


class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        x = max(a, b, c)
        y = min(a, b, c)
        return min(x - y, a + b + c - x - y)


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.minRange(9, 2, 5))  # 5

    # Example 2
    print(sol.minRange(5, 7, 6))  # 2

    # Example 3
    print(sol.minRange(3, 3, 3))  # 0
