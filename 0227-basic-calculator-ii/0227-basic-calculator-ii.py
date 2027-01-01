class Solution:
    def calculate(self, s: str) -> int:
        ans = 0
        prev,num = 0,0
        operation = "+"
        for i,l in enumerate(s):
            if l.isdigit():
                num = num*10 + int(l)
            if l != " " and not l.isdigit() or i == len(s)-1:
                if operation == "+":
                    ans += prev
                    prev = num
                elif operation == "-":
                    ans += prev
                    prev = -num
                elif operation == "*":
                    prev = prev * num
                elif operation == "/":
                   prev = int(prev / num)
                operation = l
                num = 0
        return ans + prev