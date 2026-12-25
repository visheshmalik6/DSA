class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        wordcount = {}
        wordmag = {}
        for word in ransomNote:
            wordcount[word] = wordcount.get(word,0)+1
            
        for ch in magazine:
            wordmag[ch] = wordmag.get(ch,0)+1
            
        for word,count in wordcount.items():
            if word not in wordmag or wordmag[word] < count:
                return False

        return True