class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_s = {}
        word_t = {}

        if len(s) != len(t):
            return False
        
        for i in s:
            word_s[i] = word_s.get(i,0)+1
        for j in t:
            word_t[j] = word_t.get(j,0) +1

        return word_s == word_t