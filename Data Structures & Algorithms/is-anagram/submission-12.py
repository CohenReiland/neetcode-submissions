class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_var1 = {}
        seen_var2 = {}

        if len(s) != len(t):
            return False
        
        for letter in s:
            seen_var1[letter] = seen_var1.get(letter, 0) + 1
        for letter in t:
            seen_var2[letter] = seen_var2.get(letter, 0) + 1

        return seen_var1 == seen_var2
        