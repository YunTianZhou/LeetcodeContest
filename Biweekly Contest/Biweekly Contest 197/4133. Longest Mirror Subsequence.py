"""
4133. Longest Mirror Subsequence - Hard


You are given an integer array nums.

A non-empty subsequence is called a mirror subsequence if the sum of its first half is equal to the sum of its second half.

For subsequences of odd length, the middle element is ignored when comparing the two halves. In particular, a subsequence of length 1 is always a mirror subsequence.

Return an integer denoting the length of the longest mirror subsequence in nums.



Example 1:

Input: nums = [4,-5,9,2,3,-4]

Output: 5

Explanation:

 - One longest mirror subsequence is [4, -5, 9, 3, -4].

 - Its first half is [4, -5], with sum 4 + (-5) = -1.

 - The middle element 9 is ignored.

 - Its second half is [3, -4], with sum 3 + (-4) = -1.

 - Thus, this subsequence is a mirror subsequence of length 5.


Example 2:

Input: nums = [1,2,1,2]

Output: 4

Explanation:

 - The entire array is a mirror subsequence.

 - Its first half is [1, 2], with sum 1 + 2 = 3.

 - Its second half is [1, 2], with sum 1 + 2 = 3.

 - Since both sums are equal, the answer is 4.


Example 3:

Input: nums = [1,2,3]

Output: 1

Explanation:

There is no mirror subsequence of length 2 or 3, so the answer is 1.



Constraints:

1 <= nums.length <= 50
-20 <= nums[i] <= 20
"""


class Solution:
    def add(self, st: list[int], x: int):
        st.append(0)
        for j in range(len(st) - 2, -1, -1):
            st[j + 1] |= st[j] << x
        st[1] |= 1 << x

    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        n = len(nums)

        mn = min(nums)
        for i in range(n):
            nums[i] -= mn

        left = []
        st = [1]
        for i, x in enumerate(nums):
            self.add(st, x)
            left.append(st.copy())

        st = [1]
        ans = 1
        for i in range(n - 1, 0, -1):
            self.add(st, nums[i])
            for x in range(min(i, n - i), (ans - 1) // 2, -1):
                if x < i and (st[x] & left[i - 2][x]):
                    ans = x * 2 + 1
                    break
                if st[x] & left[i - 1][x]:
                    ans = x * 2
                    break

        return ans


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.longestMirrorSubsequence([4, -5, 9, 2, 3, -4]))  # 5

    # Example 2
    print(sol.longestMirrorSubsequence([1, 2, 1, 2]))  # 4

    # Example 3
    print(sol.longestMirrorSubsequence([1, 2, 3]))  # 1
