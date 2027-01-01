class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0
        operation = "+"
        for i,l in enumerate(s):
            if l.isdigit():
                num = num*10 + int(l)
            if l != " " and not l.isdigit() or i == len(s)-1:
                if operation == "+":
                    stack.append(num)
                elif operation == "-":
                    stack.append(-num)
                elif operation == "*":
                    stack.append(stack.pop()*num)
                elif operation == "/":
                    stack.append(int(stack.pop()/num))
                operation = l
                num = 0
        return (sum(stack))