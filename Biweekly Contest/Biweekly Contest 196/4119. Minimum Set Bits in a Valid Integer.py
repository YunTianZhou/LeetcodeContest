"""
4119. Minimum Set Bits in a Valid Integer - Hard


You are given an integer array nums of length n and an integer k.

Let x1, x2, ..., xn-k+1 denote the bitwise AND of each subarray of length k in nums, in order from left to right.

A positive integer y is called valid if (y & xi) != 0 for every 1 <= i <= n - k + 1.

Return the minimum number of set bits in any valid integer y. If no valid integer exists, return -1.



Example 1:

Input: nums = [6,7,3], k = 2

Output: 1

Explanation:

 - The two subarrays of length k = 2 are [6, 7] and [7, 3].

 - Their bitwise ANDs are x1 = 6 & 7 = 6 and x2 = 7 & 3 = 3.

 - y = 2 is valid, since 2 & 6 = 2 and 2 & 3 = 2, both non-zero.

 - y = 2 has 1 set bit ("010"), so the answer is 1.


Example 2:

Input: nums = [3,5,12], k = 1

Output: 2

Explanation:

 - Since k = 1, each subarray has one element, so x1 = 3, x2 = 5, and x3 = 12.

 - y = 9 is valid, since 9 & 3 = 1, 9 & 5 = 1, and 9 & 12 = 8, all non-zero.

 - y = 9 has 2 set bits ("1001"), so the answer is 2.


Example 3:

Input: nums = [2,1], k = 2

Output: -1

Explanation:

 - The only subarray of length k = 2 is [2, 1], with bitwise AND x1 = 2 & 1 = 0.

 - Since x1 = 0, no y is valid. Thus, the answer is -1.



Constraints:

1 <= n == nums.length <= 10^5
1 <= k <= n
0 <= nums[i] <= 10^5
"""


class Solution:
    def minSetBits(self, nums: list[int], k: int) -> int:
        n = len(nums)
        m = max(nums).bit_length()
        u = 1 << m

        dp = [False] * u
        for start in range(0, n - k + 1, k):
            suf = [0] * k
            cur = nums[start + k - 1]
            for j in range(k - 1, -1, -1):
                cur &= nums[start + j]
                suf[j] = cur

            pref = -1
            for j in range(min(k, n - k + 1 - start)):
                if j > 0:
                    pref &= nums[start + k + j - 1]
                x = suf[j] & pref
                if x == 0:
                    return -1
                dp[x] = True
        
        for i in range(m):
            mask = b = 1 << i
            while mask < u:
                dp[mask] = dp[mask] or dp[mask ^ b]
                mask = (mask + 1) | b
        
        ans = m
        for mask in range(1, u):
            if not dp[mask]:
                ans = min(ans, m - mask.bit_count())
        
        return ans


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.minSetBits([6, 7, 3], 2))  # 1

    # Example 2
    print(sol.minSetBits([3, 5, 12], 1))  # 2

    # Example 3
    print(sol.minSetBits([2, 1], 2))  # -1
