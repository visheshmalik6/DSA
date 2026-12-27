class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        x = 0

        for i in operations:
            #if i != C,D,+:
                #stack.append(i)
            if i == 'C':
                stack.pop()
            elif i == 'D':
                x = stack[-1] * 2
                stack.append(x)
            elif i == '+':
                x = stack[-1] + stack[-2]
                stack.append(x)
            else:
                stack.append(int(i))
        total_sum = sum(stack)
        return total_sum