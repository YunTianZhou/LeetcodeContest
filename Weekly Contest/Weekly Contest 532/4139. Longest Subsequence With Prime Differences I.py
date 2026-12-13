"""
4139. Longest Subsequence With Prime Differences I - Easy


You are given an integer array nums.

A subsequence of nums is called good if the difference between the indices of every pair of adjacent elements in the subsequence is a prime number.

In other words, if a subsequence is [nums[i1], nums[i2], ..., nums[ik]], where i1 < i2 < ... < ik, then ij - ij-1 must be prime for every 2 <= j <= k.

A subsequence consisting of a single element is always considered good.

Return the length of the longest good subsequence of nums.

Notes:

 - A subsequence is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

 - A prime number is a natural number greater than 1 with only two factors, 1 and itself.



Example 1:

Input: nums = [5,20,11]

Output: 2

Explanation:

 - One of the longest good subsequences of nums is [5, 11].

 - The selected elements are at indices 0 and 2.

 - The difference between their indices is 2 - 0 = 2, which is prime.

 - Thus, the answer is 2.


Example 2:

Input: nums = [12,5,10,13,15,6]

Output: 3

Explanation:

 - One of the longest good subsequences of nums is [12, 13, 6].

 - The selected elements are at indices 0, 3, and 5.

 - The differences between adjacent indices are 3 - 0 = 3 and 5 - 3 = 2, both of which are prime.

 - Thus, the answer is 3.



Constraints:

2 <= nums.length <= 100
1 <= nums[i] <= 100
"""


class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        return (len(nums) + 1) // 2


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.longestGoodSubsequence([5, 20, 11]))  # 2

    # Example 2
    print(sol.longestGoodSubsequence([12, 5, 10, 13, 15, 6]))  # 3
