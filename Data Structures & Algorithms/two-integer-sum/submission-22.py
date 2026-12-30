class Solution:
    #build hash map with complements of other numbers
    #idea: target - nums[i] = complement. 
    # we need to check if complement is in nums

        


    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hMap = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hMap:
                return sorted([i, hMap[diff]])
            hMap[n] = i