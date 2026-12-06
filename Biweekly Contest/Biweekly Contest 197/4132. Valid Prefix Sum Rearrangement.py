"""
4132. Valid Prefix Sum Rearrangement - Medium


You are given an integer array nums and an integer k.

A rearrangement of nums is called valid if no prefix sum is equal to k.

Return any valid rearrangement of nums. If no valid rearrangement exists, return an empty array.



Example 1:

Input: nums = [3,1,4,2], k = 5

Output: [1,2,3,4]

Explanation:

 - One of the valid rearrangements of nums is [1, 2, 3, 4].

 - The prefix sums for this arrangement are 1, 3, 6, and 10, none of which are equal to k = 5.


Example 2:

Input: nums = [1,2,3], k = 6

Output: []

Explanation:

 - The sum of all elements of nums is 6, so the prefix sum of the entire array is always 6 regardless of the rearrangement.

 - Therefore, no valid rearrangement exists, so the answer is an empty array.



Constraints:

1 <= nums.length <= 10^5
1 <= nums[i] <= 10^9
1 <= k <= 10^14
"""


class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        if sum(nums) == k:
            return []

        i = nums.index(min(nums))
        nums[0], nums[i] = nums[i], nums[0]
        j = nums.index(max(nums))
        nums[n - 1], nums[j] = nums[j], nums[n - 1]

        sm = 0
        for i, x in enumerate(nums):
            sm += x
            if sm < k:
                continue
            if sm == k:
                if nums[0] == nums[n - 1]:
                    return []
                j = i if x < nums[n - 1] else 0
                nums[j], nums[n - 1] = nums[n - 1], nums[j]
            break

        return nums


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.rearrangeArray([3, 1, 4, 2], 5))  # [1, 2, 3, 4] (or another valid rearrangement)

    # Example 2
    print(sol.rearrangeArray([1, 2, 3], 6))  # []
