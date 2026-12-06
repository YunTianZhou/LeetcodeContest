"""
4131. Decrypt the Message - Medium


You are given a string s representing an encrypted message consisting of one or more tokens.

Each token consists of lowercase English letters, followed by '#' and an integer representing its encryption key. The tokens are separated by single spaces.

To decrypt a token, shift each letter backward by the number of positions specified by its key. The alphabet wraps around, so shifting 'a' backward by one position produces 'z'.

Return the decrypted message, with the keys removed and the decrypted words in their original order, separated by single spaces.



Example 1:

Input: s = "abc#1"

Output: "zab"

Explanation:

 - The token "abc#1" has a key of 1, so each letter is shifted backward by one position.

 - The letter 'a' wraps around to 'z', while 'b' and 'c' become 'a' and 'b', respectively.

 - Thus, the decrypted message is "zab".


Example 2:

Input: s = "az#2 bcd#27"

Output: "yx abc"

Explanation:

 - The token "az#2" has a key of 2, so its letters are shifted backward by two positions, becoming "yx".

 - The token "bcd#27" has a key of 27, which is equivalent to shifting backward by one position. Its letters become "abc".

 - Thus, the decrypted message is "yx abc".



Constraints:

1 <= s.length <= 10^5
s consists of lowercase English letters, '#', digits, and spaces.
Tokens are separated by exactly one space, with no leading or trailing spaces.
Each token contains one or more lowercase English letters, followed by '#' and an integer in the range [1, 10^9] without leading zeros.
"""


from string import ascii_lowercase


class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for token in s.split():
            s, x = token.split("#")
            x = int(x) % 26
            res.append("".join(ascii_lowercase[(ord(c) - ord("a") - x) % 26] for c in s))
        return " ".join(res)


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.decryptMessage("abc#1"))  # "zab"

    # Example 2
    print(sol.decryptMessage("az#2 bcd#27"))  # "yx abc"
