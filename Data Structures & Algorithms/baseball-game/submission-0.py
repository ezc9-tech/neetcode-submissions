class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for operation in operations:
            if operation == '+':
                stack.append(int(stack[-1]) + int(stack[-2]))
            elif operation == "D":
                stack.append(int(stack[-1] * 2))
            elif operation == "C":
                stack.pop()
            else:
                stack.append(int(operation))

        total = 0
        for num in stack:
            total += num
        return total
