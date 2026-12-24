class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [1]*n
        #left side
        l = 1
        for i in range(1,n):
            l *= nums[i-1]
            ans[i] *= l
        #r side
        r = 1
        for i in range(n-2,-1,-1):
            r *= nums[i+1]
            ans[i] *= r
        return ans


            

