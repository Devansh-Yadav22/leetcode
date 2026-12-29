class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        lst = []
        l = 0

        for j in range(len(s)):
            while s[j] in lst:
                lst.remove(s[i])
                i += 1

            lst.append(s[j])
            l = max(l, len(lst))

        return l