class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        total = int( (len(nums) +1 ) * (len(nums)) /2)
        for i in nums:
            total -= i
        
        return total