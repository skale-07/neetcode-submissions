class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #array is in unsorted / sorted portion
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            
            if nums[m] == target:
                return m

            #left half is sorted            
            if nums[l] <= nums[m]: 
                #target is in sorted
                if nums[l] <= target and target < nums[m]:
                    r = m - 1
                #target is not in sorted
                else:
                    l = m + 1
            #right half is sorted
            else:
                #target is in sorted
                if nums[m] < target and target <= nums[r]:
                    l = m + 1
                #target is not in sorted
                else:
                    r = m - 1
        
        return -1


