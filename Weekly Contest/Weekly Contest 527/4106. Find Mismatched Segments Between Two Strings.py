"""
4106. Find Mismatched Segments Between Two Strings - Medium


You are given two strings s1 and s2 of the same length.

A mismatched segment is a maximal contiguous range of indices where the characters of s1 and s2 differ at every index.

Return a 2D array containing [sub1, sub2] for each mismatched segment, where sub1 and sub2 are the corresponding substrings from s1 and s2, respectively. Return the segments in increasing order of their starting indices. If there are no mismatched segments, return an empty array.

A substring is a contiguous non-empty sequence of characters within a string.



Example 1:

Input: s1 = "earth", s2 = "empty"

Output: [["ar","mp"],["h","y"]]

Explanation:

 - The characters at indices 1 and 2 differ, forming the mismatched segment ["ar","mp"].

 - The characters at index 4 differ, forming the mismatched segment ["h","y"].


Example 2:

Input: s1 = "action", s2 = "nation"

Output: [["ac","na"]]

Explanation:

The characters at indices 0 and 1 differ, forming the mismatched segment ["ac","na"]. All remaining characters are equal in both strings.


Example 3:

Input: s1 = "hot", s2 = "hot"

Output: []

Explanation:

The two strings are identical, so there are no mismatched segments.



Constraints:

1 <= s1.length == s2.length <= 100
s1 and s2 consist of lowercase English letters.
"""


class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        n = len(s1)
        
        ans = []
        j = 0
        for i in range(n):
            if s1[i] == s2[i]:
                if j < i:
                    ans.append([s1[j: i], s2[j: i]])
                j = i + 1
        if j < n:
            ans.append([s1[j:], s2[j:]])
        
        return ans


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.findMismatchedSegments("earth", "empty"))  # [["ar", "mp"], ["h", "y"]]

    # Example 2
    print(sol.findMismatchedSegments("action", "nation"))  # [["ac", "na"]]

    # Example 3
    print(sol.findMismatchedSegments("hot", "hot"))  # []

