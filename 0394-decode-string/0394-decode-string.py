class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        num = 0
        string = ""
        for letter in s:
            if letter.isdigit():
                num = num*10 + int(letter)
            elif letter == "[":
                stack.append(num)
                stack.append(string)
                num = 0
                string = ""
            elif letter == "]":
                prev = stack.pop()
                num2 = stack.pop()

                string = prev + num2*string
            else:
                string += letter
        return string 
