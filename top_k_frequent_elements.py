class Solution:
    def topKFrequent(self,nums : list[int],k : int)->list[int]:
        hashMap = {}
        for num in nums:
            if num not in hashMap:
                hashMap[num] = 0

            hashMap[num] += 1
        
        return [num for num ,freq in sorted(hashMap.items(),key=lambda item:item[1],reverse=True)[:k]]
sol = Solution()
print(sol.topKFrequent([1,1,1,2,2,3],2))