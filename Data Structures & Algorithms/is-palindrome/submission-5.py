class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered = ""
        for c in s:
            if (
                ord('a') <= ord(c) <= ord('z') or
                ord('A') <= ord(c) <= ord('Z') or
                ord('0') <= ord(c) <= ord('9')
            ):
                filtered += c
        filtered = filtered.lower()
        l, r = 0, len(filtered) - 1

        while l <= r:
            if filtered[l] != filtered[r]:
                return False
            l += 1
            r -= 1
        
        return True 



