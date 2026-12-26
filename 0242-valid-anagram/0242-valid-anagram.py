class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_s = {}
        word_t = {}
        if len(s) != len(t):
            return False

        for word in s:
            word_s[word] = word_s.get(word,0)+1
        for ch in t:
            word_t[ch] = word_t.get(ch,0)+1

        for word ,count in word_s.items():
            if count != word_t.get(word,0):
                return False
        return True