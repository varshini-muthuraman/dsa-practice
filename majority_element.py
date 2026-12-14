class Solution:
    def majorityElement(self, nums: list[int]) -> int:
       element = None
       count = 0
       for num in nums:
         if count == 0:
            element = num
         if num == element:
            count += 1
         else:
            count -=1
       return element

sol = Solution()
print(sol.majorityElement([3,2,3]))
