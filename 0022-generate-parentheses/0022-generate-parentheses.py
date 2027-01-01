class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        maxlen = 2*n
        ans = []

        def gen_paren(string,num_in,num_out):
            if len(string) == maxlen:
                ans.append(string)
                return
            if num_in < n:
                gen_paren(string + "(",num_in+1,num_out)
            if num_out < num_in:
                gen_paren(string + ")",num_in,num_out+1)
        

        gen_paren("(",1,0)
        return ans

        