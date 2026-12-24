class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = ""
        
        for i in range(len(s)):
            for left, right in [(i, i), (i, i + 1)]:
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    left -= 1
                    right += 1
                
                cur = s[left + 1:right]
                if len(cur) > len(best):
                    best = cur
        return best