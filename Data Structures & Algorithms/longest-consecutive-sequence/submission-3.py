class Solution:
    #whole idea of this problem is to see if a number is a start of a consecutive sequence
    #if a number is, then check for whether theres consec numbers in a hashset
    #if a number isnt, then itll be considered as part of its respective start
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for n in numSet:
            if (n - 1) not in numSet:
                length = 0
                while (n + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest 