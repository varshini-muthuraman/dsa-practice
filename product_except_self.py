class Solution:
    def productExceptSelf(self,nums:list[int])->list[int]:
        n = len(nums)
        result = n*[1]
        prefix = 1

        for  i in range(0,n,1):
            result[i] *= prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in reversed(range(n)):
            result[i] *= postfix
            postfix *= nums[i]

        return result

sol = Solution()
print(sol.productExceptSelf([1,2,3,4]))