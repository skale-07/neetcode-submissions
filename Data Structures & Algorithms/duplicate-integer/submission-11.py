class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        arraySet = set()
        for i in nums:
            if i in arraySet:
                return True
            arraySet.add(i)
        return False