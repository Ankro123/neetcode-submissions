class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s1 = ''.join(c for c in s if c.isalnum())
        j = len(s1)-1
        if len(s1):
            for i in range(int(len(s1)/2)):
                if s1[i] == s1[j]:
                    j -= 1
                    continue
                return False
            return True
        else:
            return True