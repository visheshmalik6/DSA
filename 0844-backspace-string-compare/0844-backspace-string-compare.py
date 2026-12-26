class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack_a = []
        stack_b = []

        for i in s:
            if i != '#':
                stack_a.append(i)
                #stack_a[i] += 1
            elif stack_a:
                stack_a.pop()
        for ch in t:
            if ch != '#':
                stack_b.append(ch)
                #stack_b[ch] += 1
            elif stack_b:
                stack_b.pop()
        return stack_a == stack_b
            
        