"""
4114. Count Consistent Subarrays II - Hard


You are given an integer array nums.

A subarray is called consistent if the bitwise AND of all its elements is equal to the minimum value of the subarray.

Return the number of consistent subarrays in nums.



Example 1:

Input: nums = [5,3,1,2]

Output: 6

Explanation:

The following subarrays are consistent:

Subarray    Values       Bitwise AND         Minimum Value
nums[0..0]  [5]          5                   5
nums[1..1]  [3]          3                   3
nums[2..2]  [1]          1                   1
nums[3..3]  [2]          2                   2
nums[1..2]  [3, 1]       3 AND 1 = 1         1
nums[0..2]  [5, 3, 1]    5 AND 3 AND 1 = 1   1

Therefore, the number of consistent subarrays is 6.


Example 2:

Input: nums = [1,1,1]

Output: 6

Explanation:

For every subarray, both the bitwise AND and the minimum value are equal to 1. Therefore, the answer is 6.


Example 3:

Input: nums = [0]

Output: 1

Explanation:

The only subarray is [0], whose bitwise AND and minimum value are both 0. Therefore, the answer is 1.



Constraints:

1 <= nums.length <= 2 * 10^5
0 <= nums[i] <= 10^6
"""


class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        n = len(nums)
        
        left = [0] * n
        st = [-1]
        for i, x in enumerate(nums):
            while len(st) > 1 and x == (x & nums[st[-1]]):
                st.pop()
            left[i] = st[-1]
            st.append(i)

        st = [n]
        ans = 0
        for i in range(n - 1, -1, -1):
            x = nums[i]
            while len(st) > 1 and x != nums[st[-1]] and x == (x & nums[st[-1]]):
                st.pop()
            ans += (st[-1] - i) * (i - left[i])
            st.append(i)
        
        return ans


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.countConsistent([5, 3, 1, 2]))  # 6

    # Example 2
    print(sol.countConsistent([1, 1, 1]))  # 6

    # Example 3
    print(sol.countConsistent([0]))  # 1
