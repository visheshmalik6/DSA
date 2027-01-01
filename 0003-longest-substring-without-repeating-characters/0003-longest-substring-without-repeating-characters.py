class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        sett = set()
        x = len(s)
        longest = 0

        for r in range(x):
            
            while s[r] in sett:
                
                sett.remove(s[l])
                l += 1
                #sett.add(s[r])
            if s[r] not in sett:
                
                sett.add(s[r])
                y = r - l + 1
                longest = max(longest , y)
        return longest 
