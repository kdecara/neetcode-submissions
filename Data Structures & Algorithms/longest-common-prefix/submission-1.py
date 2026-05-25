from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # validation to check if empty
        if not strs:
            return ""
        # prefix default can be set to anything
        prefix = strs[0]
        for s in strs:
            prefix = self.calc_prefix(prefix, s)
            if prefix == "":
                return ""
        return prefix

    def calc_prefix(self, prefix, s) -> str:
        l = min(len(prefix), len(s))
        # l = len(prefix) if len(prefix) < len(s) else len(s)
        for i in range(0, l):
            # if they differ at i, return common prefix up to that point
            if prefix[i] != s[i]:
                return prefix[:i]
        # if the prefixes totally match, return the shortest one
        return prefix[:l]


        
