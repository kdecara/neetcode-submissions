class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #sort both in alphabetical order and see if they match
        s = "".join(sorted(s))
        t = "".join(sorted(t))
        if s == t: return True
        else: return False
        