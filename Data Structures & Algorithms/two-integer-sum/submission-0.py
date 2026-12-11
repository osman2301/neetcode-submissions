class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        seen = {}

        for result, num in enumerate(nums):
            difference = target - num
            if difference in seen:
                return[seen[difference], result]
            seen[num] = result