class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Check whether both strings have the same length
        if len(s) != len(t):
            return False

        # Create dictionaries to count each character
        s_count = {}
        t_count = {}

        # Count characters in the first string
        for char in s:
            s_count[char] = s_count.get(char, 0) + 1

        # Count characters in the second string
        for char in t:
            t_count[char] = t_count.get(char, 0) + 1

        # Compare both character counts
        return s_count == t_count
