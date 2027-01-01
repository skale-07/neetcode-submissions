class Solution:
    #idea
    #[-4, -1, -1, 0, 1, 2]
    # start at -4, use two pointer right of -4 
    # add -1 and 2 to -4 --> -3, since -3 is less than 0, move the left pointer to the right (increment it), increment while l < r, then the next for loop run passes
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue 

            l, r = i + 1, len(nums) - 1

            while l < r:
                currSum = nums[i] + nums[l] + nums[r]

                if currSum == 0:
                    output.append([nums[i], nums[l], nums[r]])
                    leftTemp = nums[l]
                    rightTemp = nums[r]
                    
                    while l < r and leftTemp == nums[l]:
                        l += 1
                    while r > l and rightTemp == nums[r]:
                        r -= 1
                elif currSum < 0:
                    temp = nums[l]
                    while l < r and temp == nums[l]:
                        l += 1
                elif currSum > 0:
                    temp = nums[r]
                    while r > l and temp == nums[r]:
                        r -= 1

        return output

                



            
