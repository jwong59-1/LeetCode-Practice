class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = set()

        #sort for easier time
        nums.sort()

        for i in range(n-2):
            one = nums[i]
            l = i + 1
            r = n - 1
            while l < r:
                two = nums[l]
                thr = nums[r]
                s = one + two + thr

                if s > 0:
                    r -= 1
                elif s < 0:
                    l += 1
                else:
                    ans.add((one,two,thr))
                    l += 1
                    r -= 1
        return list(ans)


            
