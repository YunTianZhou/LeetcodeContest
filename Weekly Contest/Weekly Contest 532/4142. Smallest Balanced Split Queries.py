"""
4142. Smallest Balanced Split Queries - Hard


You are given a string s of length n consisting of lowercase English letters, and an array of strings queries, where queries[j] = "cjdj" is a string of two characters with cj <= dj.

For a query queries[j], only letters that fall in the range from cj to dj inclusive are counted. Every other letter of s is ignored.

An index i, where 0 <= i < n - 1, is a balanced split for that query if the number of distinct letters in s[0..i] equals the number of distinct letters in s[i + 1..n - 1].

Return an integer array ans, where ans[j] is the smallest balanced split for queries[j], or -1 if none exists.

A substring is a contiguous non-empty sequence of characters within a string.



Example 1:

Input: s = "abcba", queries = ["ac","aa","bb","yz"]

Output: [-1,0,1,0]

Explanation:

Ignored letters are shown as _.

Query  i  s[0..i]  Left count  s[i + 1..n - 1]  Right count  Answer
"ac"   0  "a"      1           "bcba"           3            -1
"ac"   1  "ab"     2           "cba"            3            -1
"ac"   2  "abc"    3           "ba"             2            -1
"ac"   3  "abcb"   3           "a"              1            -1
"aa"   0  "a"      1           "___a"           1            0
"bb"   1  "_b"     1           "_b_"            1            1
"yz"   0  "_"      0           "____"           0            0

Thus, ans = [-1, 0, 1, 0].


Example 2:

Input: s = "aabbc", queries = ["ac","ab","cc","dz"]

Output: [2,1,-1,0]

Explanation:

Query  i  s[0..i]  Left count  s[i + 1..n - 1]  Right count  Answer
"ac"   2  "aab"    2           "bc"             2            2
"ab"   1  "aa"     1           "bb_"            1            1
"cc"   0  "_"      0           "___c"           1            -1
"cc"   1  "__"     0           "__c"            1            -1
"cc"   2  "___"    0           "_c"             1            -1
"cc"   3  "____"   0           "c"              1            -1
"dz"   0  "_"      0           "____"           0            0

Thus, ans = [2, 1, -1, 0].


Example 3:

Input: s = "ab", queries = ["ab","aa","yz"]

Output: [0,-1,0]

Explanation:

Query  i  s[0..i]  Left count  s[i + 1..n - 1]  Right count  Answer
"ab"   0  "a"      1           "b"              1            0
"aa"   0  "a"      1           "_"              0            -1
"yz"   0  "_"      0           "_"              0            0

Thus, ans = [0, -1, 0].



Constraints:

2 <= n == s.length <= 10^5
s consists of lowercase English letters.
1 <= queries.length <= 10^5
queries[j].length == 2
queries[j] consists of lowercase English letters.
queries[j][0] <= queries[j][1]
"""


from functools import cache


class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        first = {}
        last = {}
        for i, c in enumerate(s):
            if c not in first:
                first[c] = i
            last[c] = i

        pos = sorted(list(first.values()) + list(last.values()))

        @cache
        def solve(l: str, r: str) -> int:
            p = [i for i in pos if l <= s[i] <= r]
            mid = len(p) // 2
            if mid == 0:
                return 0
            elif p[mid] == p[mid - 1]:
                return -1
            else:
                return p[mid - 1]

        return [solve(l, r) for l, r in queries]


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.balancedSplits("abcba", ["ac", "aa", "bb", "yz"]))  # [-1, 0, 1, 0]

    # Example 2
    print(sol.balancedSplits("aabbc", ["ac", "ab", "cc", "dz"]))  # [2, 1, -1, 0]

    # Example 3
    print(sol.balancedSplits("ab", ["ab", "aa", "yz"]))  # [0, -1, 0]
