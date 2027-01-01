class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2

            if nums[m] == target:
                return m

            #right side sorted
            if nums[m] <= nums[r]:
                #target is in sorted side
                if nums[m] < target and target <= nums[r]:
                    l = m + 1
                #target is in unsorted side
                else:
                    r = m - 1
            #left side sorted
            else:
                #target is in sorted side
                if nums[m] > target and target >= nums[l]:
                    r = m - 1
                #target is in unsorted side
                else:
                    l = m + 1
        return -1


